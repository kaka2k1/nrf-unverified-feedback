"""Summarise DPO v3 (results/v3_dpo/<rho>/seed<s>/results.jsonl): mean acc per method, paired sign-flip vs verified_only
with Holm within each rho. Writes results/v3_dpo/summary.md and summary.csv."""
import itertools, json, os, sys
import numpy as np, pandas as pd
root = sys.argv[1] if len(sys.argv) > 1 else "results/v3_dpo"
rows = []
for d, _, fs in os.walk(root):
    if "results.jsonl" in fs:
        for l in open(os.path.join(d, "results.jsonl")):
            r = json.loads(l); r.pop("losses", None); rows.append(r)
df = pd.DataFrame(rows)
def sf(d):
    d = d[d != 0]; n = len(d)
    if n == 0: return 1.0
    S = np.array(list(itertools.product([-1, 1], repeat=n)))
    return float((np.abs((S * d).mean(1)) >= abs(d.mean()) - 1e-12).mean())
def holm(p):
    p = np.asarray(p); o = np.argsort(p); adj = np.empty_like(p); run = 0
    for k, i in enumerate(o): run = max(run, min(1, (len(p) - k) * p[i])); adj[i] = run
    return adj
piv = df.pivot_table(index=["rho", "seed"], columns="method", values="acc")
out = []
for rho, g in piv.groupby(level=0):
    for m in g.columns:
        sub = df[(df.rho == rho) & (df.method == m)]
        d = ((g[m] - g["verified_only"]) * 100).dropna().to_numpy()
        out.append(dict(rho=rho, method=m, n=len(sub), acc=sub.acc.mean() * 100, sd=sub.acc.std() * 100,
                        n_pairs=sub.n_pairs.mean(), n_verified_pairs=sub.n_verified_pairs.mean(),
                        delta_vs_vo=d.mean(), p=sf(d) if m != "verified_only" else np.nan))
out = pd.DataFrame(out)
out["p_holm"] = np.nan
for rho, idx in out[out.method != "verified_only"].groupby("rho").groups.items():
    out.loc[idx, "p_holm"] = holm(out.loc[idx, "p"].to_numpy())
out.to_csv(f"{root}/summary.csv", index=False)
open(f"{root}/summary.md", "w").write(f"# DPO v3 summary ({root}; protocol all_items_hardneg_rpo_v3, lr 5e-5, Qwen3-0.6B)\n\n"
                                      + out.round(3).to_markdown(index=False))
print(out.round(3).to_string())
