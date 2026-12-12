"""CIFAR-10N, disjoint image blocks with one real submitted label per adaptation item.

Inputs (in --data): images.tgz from https://www.cs.toronto.edu/~kriz/cifar-10-python.tar.gz
workers.csv from https://raw.githubusercontent.com/UCSC-REAL/cifar-10-100n/main/side_info_cifar10N.csv
and labels.pt from https://raw.githubusercontent.com/UCSC-REAL/cifar-10-100n/main/data/CIFAR-10_human.pt
"""
import argparse
import hashlib
import pickle
import tarfile
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression

from nrf import method_weights, observable_view
from nrf.glc import glc_fit
from vms_ctrl4_cpu import GCE, l2rw_gd
from vms_mech_cpu import calstack, mix

OUT = Path("results/v13_human_noise")
BASE = ["verified_only", "Uniform", "source_prior@0.5", "GLC"]
GCE_GRID = [(q, c) for q in (0.3, 0.7, 0.9) for c in (1., 10.)]
RATES = [0.3, 1., 3.]


def read_images(directory):
    images, labels = directory / "images.tgz", directory / "labels.pt"
    with images.open("rb") as f:
        assert hashlib.file_digest(f, "md5").hexdigest() == "c58f30108f718f92721af3b95e74349a"
    with labels.open("rb") as f:
        assert hashlib.file_digest(f, "sha256").hexdigest() == "873e69c39cb9b5e97fb6bae2d60bb59b38a5cbc31d2b868f7903dcb2b9dd2310"
    with zipfile.ZipFile(labels) as f:
        human = pickle.loads(f.read("archive/data.pkl"), encoding="latin1")
    workers = directory / "workers.csv"
    with workers.open("rb") as f:
        assert hashlib.file_digest(f, "sha256").hexdigest() == "50fcbe619a003d0b804a20ece51447dcdb48978c60e1202371d08302b2e14351"
    info = pd.read_csv(workers)
    assert info["Image-batch"].tolist() == [f"{i}--{i+9}" for i in range(0, 50000, 10)]
    human["workers"] = info[[f"Worker{i}-id" for i in (1, 2, 3)]].to_numpy()
    feats = []
    with tarfile.open(images) as f:
        for i in range(5):
            batch = pickle.load(f.extractfile(f"cifar-10-batches-py/data_batch_{i+1}"), encoding="bytes")
            assert np.array_equal(batch[b"labels"], human["clean_label"][i*10000:(i+1)*10000])
            # Fixed 4x4 spatial grid of mean channel intensities (48 features).
            x = batch[b"data"].reshape(-1, 3, 4, 8, 4, 8)
            feats.append(x.mean((3, 5)).reshape(-1, 48) / 127.5 - 1.)
    return np.vstack(feats), human


def candidates(xs, ys, xa, obs, xe):
    fit_x = np.vstack((xs, xa))
    ver = obs.verified.to_numpy()
    labels = np.where(ver, obs.y_ver, obs.y_fb)
    fit_y = np.r_[ys, labels]
    out = {}
    for name in BASE[:-1]:
        if name == "source_prior@0.5":
            _, w, _ = method_weights("source_prior", obs, np.zeros(len(obs)))
            w = np.where(ver, w, 0.5*w)
        else:
            w = ver.astype(float) if name == "verified_only" else np.ones(len(obs))
        weights = np.r_[np.ones(len(xs)), w]
        keep = weights > 0
        model = LogisticRegression(C=10, max_iter=1000).fit(fit_x[keep], fit_y[keep], sample_weight=weights[keep])
        out[name] = np.zeros((len(xe), 10))
        out[name][:, model.classes_] = model.predict_proba(xe)
    out["GLC"] = glc_fit(xs, ys, xa, obs, 10, 10).predict_proba(xe)
    for q, c in GCE_GRID:
        out["gce", q, c] = GCE(10, c, q).fit(fit_x, fit_y).predict_proba(xe)
    for rate in RATES:
        predict, _ = l2rw_gd(xs, ys, xa, obs, 10, 10., lr=rate)
        out["lr", rate] = predict(xe)
    return out


def evaluate(x, human, ids, seed):
    rng = np.random.default_rng(seed)
    sd, ad, te = np.split(ids, [100, 500])
    slot = rng.integers(3, size=len(ad))
    fb = np.column_stack([human[f"random_label{i}"][ad] for i in (1, 2, 3)])[np.arange(len(ad)), slot]
    gold = human["clean_label"]
    obs = observable_view(pd.DataFrame(dict(source=human["workers"][ad // 10, slot], domain="image", verified=rng.random(len(ad)) < 0.1,
                                            y_fb=fb, y_true=gold[ad])))
    vi = np.flatnonzero(obs.verified)
    y = np.r_[gold[sd], obs.y_ver.to_numpy()[vi]]
    folds = rng.permutation(len(y)) % 5
    oof = {}
    for f in range(5):
        hs = folds[:len(sd)] == f
        ha = vi[folds[len(sd):] == f]
        ka = np.setdiff1d(np.arange(len(ad)), ha)
        scores = candidates(x[sd[~hs]], gold[sd[~hs]], x[ad[ka]], obs.iloc[ka], x[np.r_[sd[hs], ad[ha]]])
        for m, p in scores.items():
            oof.setdefault(m, np.zeros((len(y), 10)))[folds == f] = p
    full = candidates(x[sd], gold[sd], x[ad], obs, x[te])
    nll = {m: -np.log(p[np.arange(len(y)), y].clip(1e-12)).mean() for m, p in oof.items()}
    gce = [("gce", q, c) for q, c in GCE_GRID]
    best_gce = min(gce, key=nll.get)
    best_lr = min([("lr", r) for r in RATES], key=nll.get)
    results = {m: full[m] for m in BASE}
    results.update(GCE=full[best_gce], L2RW=full[best_lr])
    for m, library in [("Stack-Cal", BASE), ("Stack-Cal + GCE", BASE + gce)]:
        temps, weights = calstack(oof, y, library)
        results[m] = mix(full, temps, weights)
    return [dict(seed=seed, method=m, correct=int((p.argmax(1) == gold[te]).sum()), n_test=len(te),
                 n_verified=len(vi), n_human_correct=int((fb == gold[ad]).sum()), n_adapt=len(ad),
                 gce_q=best_gce[1], gce_C=best_gce[2], l2rw_lr=best_lr[1]) for m, p in results.items()]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", type=Path, required=True)
    args = ap.parse_args()
    x, human = read_images(args.data)
    blocks = np.random.default_rng(1300).permutation(len(x))[:4000].reshape(5, 800)
    OUT.mkdir(exist_ok=True)
    path = OUT / "raw.csv"
    rows = pd.read_csv(path).to_dict("records") if path.exists() else []
    done = {row["seed"] for row in rows}
    for seed, ids in enumerate(blocks, 1301):
        if seed in done:
            continue
        rows.extend(evaluate(x, human, ids, seed))
        temporary = path.with_suffix(".tmp")
        pd.DataFrame(rows).to_csv(temporary, index=False)
        temporary.replace(path)
