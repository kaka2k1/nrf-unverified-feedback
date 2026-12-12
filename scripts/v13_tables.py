"""Build V13 descriptive tables only from complete, matched raw result files."""
import argparse
from pathlib import Path

import pandas as pd

TABLES = Path("paper_q1_v3/tables")


def summarize(part):
    directory = Path("results") / f"v13_{part}"
    rows = []
    if part == "real_gce":
        for name in ["bfcl", "metatool"]:
            d = pd.read_csv(directory / f"{name}.csv").set_index("seed")
            assert sorted(d.index) == list(range(40, 45)) and (d.rho == .1).all()
            for method, key in [("Stack-Cal", "stack_acc"), ("Source prior", "source_acc"), ("Pairwise GCE", "acc")]:
                rows.append((name.upper() if name == "bfcl" else "MetaTool", method,
                             100*d[key].mean(), 100*(d.stack_acc - d[key]).mean()))
        caption = "BGE-small on five matched splits per tool benchmark at ten percent verification."
    elif part == "human_noise":
        d = pd.read_csv(directory / "raw.csv")
        assert (d.n_test == 300).all()
        scores = d.assign(acc=d.correct/d.n_test).pivot(index="seed", columns="method", values="acc")
        assert sorted(scores.index) == list(range(1301, 1306)) and scores.shape[1] == 8 and scores.notna().all().all()
        for method in scores:
            rows.append(("CIFAR-10N", method.replace("_", r"\_"), 100*scores[method].mean(),
                         100*(scores["Stack-Cal"] - scores[method]).mean()))
        caption = "Human annotations on five disjoint CIFAR-10N image blocks. Each test block contains 300 images."
    else:
        for k in (4, 16):
            d = pd.read_csv(directory / f"k{k}.csv")
            keys = ["learner", "noise_type", "noise", "seed", "rho"]
            ref = pd.read_csv(f"results/ctrl4_k{k}/raw.csv").query("method == 'vms_stack_cal'")
            matched = d.merge(ref, on=keys, validate="one_to_one", suffixes=("", "_ref"))
            assert len(matched) == len(d) == len(ref) == 960 and (matched.stack_acc == matched.acc_ref).all()
            rows.append((f"$K={k}$", "Tuned L2RW", 100*d.acc.mean(), 100*(d.stack_acc - d.acc).mean()))
        caption = "Clean-fold-tuned L2RW on all matched confirmation cells, seeds 100--119."
    out = pd.DataFrame(rows, columns=["Testbed", "Method", "Accuracy", "Difference"])
    out.to_csv(directory / "summary.csv", index=False)
    body = out.to_latex(index=False, escape=False, float_format="%.2f")
    tex = (r"\begin{table}[!htbp]\centering\small" + "\n" + r"\caption{" + caption +
           r" Accuracy is in percent. Difference is Stack-Cal minus the listed method in percentage points.}" +
           r"\label{tab:v13_" + part + "}\n" + body + r"\end{table}" + "\n")
    (TABLES / f"v13_{part}.tex").write_text(tex)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("part", choices=["human_noise", "l2rw_tuned", "real_gce"])
    summarize(ap.parse_args().part)
