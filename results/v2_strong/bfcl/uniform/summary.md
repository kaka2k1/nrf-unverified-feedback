# uniform CPU grid

Seeds 20–39. Accuracy and paired differences use 10,000 percentile seed bootstrap replicates.
Holm adjusts all 48 exact two-sided sign-flip comparisons of hybrid against individual baselines.
The best baseline maximizes observed cell accuracy, excluding the oracle. The displayed CIs are pointwise.
Exchange rates use the running-maximum verified-only curve. Infinity denotes an upper-censored rate.
Zero denotes accuracy at or below the no-verification floor.

Hybrid strictly leads in 0/4 cells and trails in 4/4. Holm-significant wins and losses were 0 and 1, respectively.

| Condition | ρ | Best baseline | Hybrid % | Best % | Δ pp [95% CI] | Holm p |
|---|---:|---|---:|---:|---|---:|
| bge_small | 0.02 | source_prior | 86.63 | 87.25 | -0.62 [-0.98, -0.30] | 0.03983 |
| bge_small | 0.05 | ctx_eb | 86.88 | 87.47 | -0.58 [-1.03, -0.13] | 0.9974 |
| bge_small | 0.1 | ctx_eb | 87.00 | 87.45 | -0.45 [-0.82, -0.13] | 0.7614 |
| bge_small | 0.25 | source_prior | 87.08 | 87.68 | -0.60 [-0.95, -0.28] | 0.1263 |
