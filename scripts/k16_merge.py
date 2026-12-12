"""Check / merge the split glob_k16 run (ubuntu-ts share + wisdom1 tfidf share).
usage: k16_merge.py check   -> prints 'UBUNTU_SHARE_DONE' if ubuntu raw has every combo of its share
       k16_merge.py merge   -> writes results/glob_k16/raw.csv (backup raw_ubuntu.csv), asserts 240 combos"""
import sys, shutil
import pandas as pd
K = ["learner", "noise_type", "noise", "seed"]
CONDS = [("context", 0.4), ("source", 0.4), ("uniform", 0.2), ("context", 0.2)]
ALL = {(l, nt, nz, s) for l in ["bge_small", "bge_base", "tfidf"] for nt, nz in CONDS for s in range(80, 100)}
W1 = {("tfidf", nt, nz, s) for nt, nz in [("uniform", 0.2), ("context", 0.2)] for s in range(80, 100)} | \
     {("tfidf", "source", 0.4, s) for s in range(90, 100)}
UB = ALL - W1
def combos(d):  # a combo is complete only if all 4 rhos are present
    g = d.groupby(K).rho.nunique()
    return {k for k, v in g.items() if v == 4}
u = pd.read_csv("results/glob_k16/raw.csv")
if sys.argv[1] == "check":
    miss = UB - combos(u)
    print("UBUNTU_SHARE_DONE" if not miss else f"missing {len(miss)}")
else:
    w = pd.concat([pd.read_csv(f) for f in ["/tmp/glob_k16_w1a.csv", "/tmp/glob_k16_w1b.csv"]])
    assert W1 <= combos(w), W1 - combos(w)
    shutil.copy("results/glob_k16/raw.csv", "results/glob_k16/raw_ubuntu.csv")
    uu = u[[tuple(r) in UB for r in u[K].itertuples(index=False)]]
    ww = w[[tuple(r) in W1 for r in w[K].itertuples(index=False)]]
    m = pd.concat([uu, ww], ignore_index=True)
    assert combos(m) == ALL, len(ALL - combos(m))
    m.to_csv("results/glob_k16/raw.csv", index=False)
    print("MERGED", len(m), "rows", len(combos(m)), "combos")
