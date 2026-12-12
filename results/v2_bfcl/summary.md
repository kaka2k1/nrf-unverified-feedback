# v2_bfcl CPU grid

Seeds 20–39. Accuracy and paired differences use 10,000 percentile seed bootstrap replicates.
Holm adjusts all 48 exact two-sided sign-flip comparisons of hybrid against individual baselines.
The best baseline maximizes observed cell accuracy, excluding the oracle. The displayed CIs are pointwise.
Exchange rates use the running-maximum verified-only curve. Infinity denotes an upper-censored rate.
Zero denotes accuracy at or below the no-verification floor.

Hybrid strictly leads in 0/4 cells and trails in 4/4. Holm-significant wins and losses were 0 and 1, respectively.

| Condition | ρ | Best baseline | Hybrid % | Best % | Δ pp [95% CI] | Holm p |
|---|---:|---|---:|---:|---|---:|
| bge_small | 0.02 | verifier_corrected | 86.62 | 87.23 | -0.62 [-0.95, -0.30] | 0.1032 |
| bge_small | 0.05 | ctx_eb | 86.45 | 87.25 | -0.80 [-1.18, -0.42] | 0.04614 |
| bge_small | 0.1 | ctx_eb | 86.72 | 87.25 | -0.53 [-0.97, -0.15] | 0.7785 |
| bge_small | 0.25 | ctx_eb | 86.85 | 87.65 | -0.80 [-1.27, -0.35] | 0.2086 |
