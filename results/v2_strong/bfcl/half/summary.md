# half CPU grid

Seeds 20–39. Accuracy and paired differences use 10,000 percentile seed bootstrap replicates.
Holm adjusts all 48 exact two-sided sign-flip comparisons of hybrid against individual baselines.
The best baseline maximizes observed cell accuracy, excluding the oracle. The displayed CIs are pointwise.
Exchange rates use the running-maximum verified-only curve. Infinity denotes an upper-censored rate.
Zero denotes accuracy at or below the no-verification floor.

Hybrid strictly leads in 0/4 cells and trails in 4/4. Holm-significant wins and losses were 0 and 0, respectively.

| Condition | ρ | Best baseline | Hybrid % | Best % | Δ pp [95% CI] | Holm p |
|---|---:|---|---:|---:|---|---:|
| bge_small | 0.02 | ctx_eb | 86.80 | 87.32 | -0.52 [-0.88, -0.15] | 0.8264 |
| bge_small | 0.05 | source_prior | 86.97 | 87.45 | -0.48 [-0.87, -0.13] | 0.8781 |
| bge_small | 0.1 | ctx_eb | 86.95 | 87.47 | -0.52 [-0.98, -0.13] | 0.909 |
| bge_small | 0.25 | ctx_eb | 87.22 | 87.57 | -0.35 [-0.67, -0.07] | 1 |
