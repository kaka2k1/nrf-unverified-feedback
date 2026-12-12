"""Resume and verify NRF V2 GPU jobs one seed per process."""
from argparse import ArgumentParser
import csv
import fcntl
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path("results")
SFT = ("verified_only", "source_prior", "ctx_eb", "ca_eb")
DPO = ("verified_only", "naive", "source_prior", "ctx_eb", "small_loss", "ctx_eb_smallloss")
RHOS = (".02", ".05", ".1", ".25")
MODELS = ("Qwen3-0.6B", "Qwen3-1.7B")
BIG = {
    "wp2b": ("unsloth/Qwen3-8B-bnb-4bit", "1deaf68f694c40dbce295da300851729d759b21a"),
    "wp3b": ("unsloth/Qwen3-4B-bnb-4bit", "cad0bedfdd862093a12af478cb974ab2addd0e0a"),
}
FLOOR = 15 * 1024**3


def read_rows(path):
    if not path.is_file():
        return []
    rows = []
    with path.open() as f:
        for line in f:
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                if line.endswith("\n"):
                    raise
    return rows


def complete(path, seed, methods, metadata, require_local_gpu=False):
    candidates = {}
    for row in read_rows(path):
        if row.get("seed") != seed or row.get("method") not in methods or "error" in row:
            continue
        if any(row.get(key) != val for key, val in metadata.items()):
            continue
        if require_local_gpu and "RTX 3050" not in (row.get("gpu") or ""):
            continue
        if any(not math.isfinite(loss) for loss in row.get("losses", [])):
            continue
        if math.isfinite(row.get("acc", math.nan)) and 0 <= row["acc"] <= 1:
            candidates[row["method"]] = row
    return [candidates[m] for m in methods] if set(candidates) == set(methods) else []


def legacy(model, noise, rho):
    if model == "Qwen3-0.6B" and rho in (".02", ".05"):
        return ROOT / "q1_gpu" / noise / rho
    tag = {("Qwen3-0.6B", ".1"): "main2", ("Qwen3-0.6B", ".25"): "main3",
           ("Qwen3-1.7B", ".25"): "big1"}.get((model, rho))
    return ROOT / "kaggle" / tag / "out" / f"job{int(noise == 'source')}" if tag else None


def historical(model, noise, rho, seed):
    path = legacy(model, noise, rho)
    if path is None or not (path / "env.json").is_file():
        return path, []
    env = json.loads((path / "env.json").read_text())
    args = env["args"]
    required = {"model": f"Qwen/{model}", "noise_type": noise, "verify_rate": float(rho),
                "max_steps": 150, "seed_steps": 60, "n_test_seen": 300, "n_test_held": 200,
                "rank": 8, "lr": .0002, "targets": ["q_proj", "v_proj"], "no_4bit": False,
                "tau": .5, "gamma": 2., "batch": 2 if rho in (".02", ".05") else 8}
    if any(args.get(k) != v for k, v in required.items()) or env.get("amp_dtype") != "torch.float16":
        raise ValueError(f"Historical training protocol differs at {path}")
    return path, complete(path / "results.jsonl", seed, SFT, {
        "noise": .4, "noise_type": noise, "verify_rate": float(rho), "model": f"Qwen/{model}", "steps": 150})


def grid(job):
    if job == "wp3a":
        return [(model, noise, rho, 10, SFT) for model in MODELS
                for noise in ("context", "source") for rho in RHOS]
    if job == "wp3b":
        return [("Qwen3-4B", "context", rho, 5, SFT) for rho in (".05", ".25")]
    return [("Qwen3-0.6B", "context", rho, 5, DPO) for rho in (".05", ".25")]


def collect(job, model, noise, rho, seed, methods):
    if job == "wp3a":
        path, rows = historical(model, noise, rho, seed)
        if rows:
            return rows, path / "results.jsonl", True
    result = ROOT / f"v2_{job}" / model / noise / rho / f"seed{seed}" / "results.jsonl"
    if job == "wp3c":
        metadata = {"rho": float(rho), "noise_type": noise, "smoke": False,
                    "pair_label_protocol": "method_labels_v1"}
    else:
        env = result.with_name("env.json")
        gpus = json.loads(env.read_text()).get("gpus", []) if env.is_file() else []
        if not any("RTX 3050" in g.get("name", "") for g in gpus):
            return [], result, False
        metadata = {"verify_rate": float(rho), "noise_type": noise, "noise": .4, "steps": 150}
    return complete(result, seed, methods, metadata, require_local_gpu=job == "wp3c"), result, False


def summarize(job):
    root = ROOT / f"v2_{job}"
    root.mkdir(parents=True, exist_ok=True)
    rows, missing = [], []
    lines = [f"# {job.upper()} GPU coverage", "",
             "Coverage requires every planned method to finish on a seed. Archived rows retain their provenance.",
             "| Model | Noise | ρ | Complete / Planned | Archived |",
             "|---|---|---:|---:|---:|"]
    if job == "wp3a":
        lines[3:3] = ["Historical .1/.25 T4 cohorts use batch 8 and no gradient checkpointing. Local low-budget cohorts",
                      "use batch 2 with checkpointing. Each archived seed is reused as a whole paired block."]
    lines.insert(lines.index("| Model | Noise | ρ | Complete / Planned | Archived |"), "")
    for model, noise, rho, n, methods in grid(job):
        reused, count = 0, 0
        for seed in range(n):
            measured, path, archived = collect(job, model, noise, rho, seed, methods)
            if not measured:
                missing.append((model, noise, rho, seed, methods, path.parent))
                continue
            count += 1
            reused += int(archived)
            for row in measured:
                rows.append(dict(model=model, noise=noise, rho=rho, seed=seed, method=row["method"],
                                 acc=row["acc"], source=str(path), archived=archived))
        lines.append(f"| {model} | {noise} | {rho} | {count}/{n} | {reused} |")
    with (root / "coverage.csv").open("w") as f:
        writer = csv.DictWriter(f, fieldnames=["model", "noise", "rho", "seed", "method", "acc", "source", "archived"])
        writer.writeheader()
        writer.writerows(rows)
    state = "GPU pending" if missing else "Complete"
    lines[2:2] = [f"**{state}.** {len(missing)} seed-condition blocks remain.", ""]
    (root / "summary.md").write_text("\n".join(lines) + "\n")
    if rows:
        subprocess.run([sys.executable, "-m", "scripts.q1_v2_gpu_stats", str(root)], check=True)
    return missing


def hf_snapshot(job, log_dir):
    from huggingface_hub import HfApi, snapshot_download

    repo, revision = BIG[job]
    cache = Path(".cache/nrf_v2_models").resolve()
    cache.mkdir(parents=True, exist_ok=True)
    free = shutil.disk_usage(cache).free
    if free < FLOOR:
        raise RuntimeError(f"Disk guard: {free / 2**30:.2f} GiB free; reserve 15 GiB before any download")
    info = HfApi().model_info(repo, revision=revision, files_metadata=True, token=False)
    if info.private or info.gated:
        raise ValueError(f"Checkpoint is gated: {repo}")
    keep = [f for f in info.siblings if f.rfilename.endswith((".safetensors", ".json", ".jinja"))
            or f.rfilename in ("LICENSE", "README.md", "merges.txt", "vocab.txt")]
    current = cache / f"models--{repo.replace('/', '--')}" / "snapshots" / info.sha
    additional = 0
    for f in keep:
        if not (current / f.rfilename).is_file() and not (f.lfs and (
                current.parents[1] / "blobs" / f.lfs.sha256).is_file()):
            additional += f.size
    free = shutil.disk_usage(cache).free
    if free < FLOOR + additional:
        raise RuntimeError(f"Disk guard: free {free / 2**30:.2f} GiB, checkpoint still needs "
                           f"{additional / 2**30:.2f} GiB, reserve 15 GiB")
    snapshot = snapshot_download(repo, revision=info.sha, allow_patterns=[f.rfilename for f in keep],
                                 max_workers=1, cache_dir=cache, token=False)
    (log_dir / "checkpoint.json").write_text(json.dumps({"repo": repo, "revision": info.sha, "path": snapshot}, indent=2))
    return snapshot


def run_gpu(program, args, out):
    out.mkdir(parents=True, exist_ok=True)
    cmd = ["/usr/bin/time", "-f", "Peak host RSS %M KiB; elapsed %e s", "nice", "-n", "10",
           sys.executable, "-m", "scripts.q1_pread", program, *map(str, args), "--out", str(out)]
    env = dict(os.environ, HF_HUB_OFFLINE="1")
    with (out / "run.log").open("a") as log:
        print("Command:", " ".join(cmd), file=log, flush=True)
        rc = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT, env=env).returncode
    print(f"{out / 'run.log'}: exit {rc}", flush=True)
    if rc:
        raise RuntimeError(f"GPU child failed with exit code {rc}: {out / 'run.log'}")


def run_sft_dpo(job):
    todo = summarize(job)
    if not todo:
        return
    pretrained = hf_snapshot(job, ROOT / f"v2_{job}") if job == "wp3b" else None
    for model, noise, rho, seed, methods, out in todo:
        print(f"{job}, {model}, {noise}, rho={rho}, seed={seed}", flush=True)
        # Preserve partial and unversioned runs when recovering a seed.
        path = out / "results.jsonl"
        if path.exists():
            path.rename(out / f"partial_{path.stat().st_mtime_ns}.jsonl")
        if job == "wp3c":
            run_gpu("v2_dpo", ["--rho", rho, "--seed", seed], out)
        else:
            small_batch = rho in (".02", ".05") or job == "wp3b"
            batch, eval_bs = (2, 4) if small_batch else (8, 16)
            if job == "wp3b":
                batch, eval_bs = 1, 2
            flags = ["--grad-ckpt"] if small_batch else []
            run_gpu("kaggle_qlora", ["--model", pretrained or f"Qwen/{model}", "--methods", *methods,
                    "--noise-type", noise, "--noise", .4, "--verify-rate", rho, "--seeds", seed,
                    "--batch", batch, "--eval-bs", eval_bs, "--amp", "fp16", "--skip-frozen",
                    "--n-gen", 0, *flags], out)
        if not collect(job, model, noise, rho, seed, methods)[0]:
            raise RuntimeError(f"Incomplete GPU method rows: {out}")
    if summarize(job):
        raise RuntimeError(f"{job} still has incomplete cells")


def annotation_path(task):
    return ROOT / "v2_strong" / "annotations" / task / "annot_Qwen3-8B.jsonl"


def verify_annotations(task):
    path = annotation_path(task)
    env = path.with_name("env_annot.json")
    gpu = (json.loads(env.read_text()).get("gpu") or "") if env.is_file() else ""
    if not any(name in gpu for name in ("RTX 3050", "RTX 3060")):
        raise ValueError(f"Expected RTX 3050/3060 annotation provenance (recorded in env_annot.json): {env}")
    items = {r["id"]: r for r in read_rows(Path("data") / f"{task}_items.jsonl")}
    rows = read_rows(path)
    if len(rows) != len(items) or {r["id"] for r in rows} != set(items):
        raise ValueError(f"Incomplete annotation coverage: {annotation_path(task)}")
    correct = 0
    for row in rows:
        item = items[row["id"]]
        scores = row["probs"]
        if (len(scores) != len(item["candidates"]) or any(not math.isfinite(p) or p < 0 for p in scores)
                or not math.isclose(sum(scores), 1.0, abs_tol=1e-6)
                or row["pred"] != max(range(len(scores)), key=scores.__getitem__)):
            raise ValueError(f"Invalid {task} probabilities for {row['id']}")
        correct += int(row["pred"] == item["gold"])
    return len(rows), correct / len(rows)


def run_annotation():
    root = ROOT / "v2_strong"
    root.mkdir(parents=True, exist_ok=True)
    checkpoint = hf_snapshot("wp2b", root) if not all(annotation_path(t).is_file() for t in ("bfcl", "metatool")) else None
    measurements = []
    for task in ("bfcl", "metatool"):
        out = annotation_path(task).parent
        if not annotation_path(task).is_file():
            run_gpu("annotate_bfcl", ["--items", f"data/{task}_items.jsonl", "--models", checkpoint,
                                     "--output-name", "Qwen3-8B", "--bs", 1], out)
        n, acc = verify_annotations(task)
        measurements.append(dict(task=task, n=n, accuracy=acc))
        originals = Path("data/bfcl_annot") if task == "bfcl" else ROOT / "q1_e1" / "annotations"
        for path in originals.glob("annot_*.jsonl"):
            link = out / path.name
            if not link.exists():
                link.symlink_to(path.resolve())
    (root / "annotation_metrics.json").write_text(json.dumps(measurements, indent=2) + "\n")
    lines = ["# Strong-source annotations", "", "The 8-source CPU grids are pending.", ""]
    lines.extend(f"- {r['task']}: {r['n']} complete annotations, accuracy {r['accuracy']:.2%}."
                 for r in measurements)
    (root / "summary.md").write_text("\n".join(lines) + "\n")


def guard():
    cgroup = Path("/sys/fs/cgroup")
    scope = cgroup / Path(next(l.split(":", 2)[2] for l in Path("/proc/self/cgroup").read_text().splitlines()
                              if l.startswith("0::"))).relative_to("/")
    limits = []
    for node in [scope, *scope.parents]:
        if node == cgroup.parent:
            break
        path = node / "memory.max"
        if path.is_file() and (value := path.read_text().strip()).isdigit():
            limits.append(int(value))
    cap = 2_900_000_000
    if not limits or min(limits) > cap:
        raise SystemExit(f"GPU queue requires an existing cgroup limited to at most {cap:,} bytes")
    cores = sorted(os.sched_getaffinity(0))[:3]
    os.sched_setaffinity(0, cores)
    query = subprocess.check_output(["nvidia-smi", "--query-gpu=name,memory.total,memory.free",
                                     "--format=csv,noheader,nounits"], text=True)
    cards = [line.split(",") for line in query.strip().splitlines()]
    if len(cards) != 1 or not re.search(r"RTX 3050", cards[0][0]) or int(cards[0][1]) < 7600:
        raise SystemExit(f"Expected one local RTX 3050 8 GB, got {query.strip()}")
    if int(cards[0][2]) < int(cards[0][1]) - 2000:  # desktop allocations share the physical card
        raise SystemExit(f"RTX 3050 has insufficient free VRAM: {query.strip()}")
    print(f"memory.max={min(limits)}; CPU affinity={cores}; GPU={query.strip()}", flush=True)


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("job", choices=["wp3a", "wp2b", "wp3c", "wp3b"])
    p.add_argument("--plan", action="store_true")
    args = p.parse_args()
    if args.plan:
        if args.job != "wp2b":
            for model, noise, rho, n, methods in grid(args.job):
                remaining = [seed for seed in range(n) if not collect(args.job, model, noise, rho, seed, methods)[0]]
                print(model, noise, rho, list(methods), "remaining seeds", remaining)
            summarize(args.job)
        else:
            for task in ("bfcl", "metatool"):
                print(f"{BIG[args.job][0]}: data/{task}_items.jsonl → {annotation_path(task)}")
        return
    with (ROOT / ".v2_gpu.lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise SystemExit("Another NRF V2 GPU job is running")
        guard()
        if args.job == "wp2b":
            run_annotation()
        else:
            try:
                run_sft_dpo(args.job)
            finally:
                summarize(args.job)


if __name__ == "__main__":
    main()
