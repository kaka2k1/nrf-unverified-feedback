# v2_metatool CPU grid

Seeds 20–39. Accuracy and paired differences use 10,000 percentile seed bootstrap replicates.
Holm adjusts all 144 exact two-sided sign-flip comparisons of hybrid against individual baselines.
The best baseline maximizes observed cell accuracy, excluding the oracle. The displayed CIs are pointwise.
Exchange rates use the running-maximum verified-only curve. Infinity denotes an upper-censored rate.
Zero denotes accuracy at or below the no-verification floor.

Hybrid strictly leads in 0/12 cells and trails in 12/12. Holm-significant wins and losses were 0 and 0, respectively.

| Condition | ρ | Best baseline | Hybrid % | Best % | Δ pp [95% CI] | Holm p |
|---|---:|---|---:|---:|---|---:|
| bge_base | 0.02 | mace | 49.88 | 50.25 | -0.37 [-1.07, +0.27] | 1 |
| bge_base | 0.05 | mace | 50.25 | 50.47 | -0.22 [-0.63, +0.17] | 1 |
| bge_base | 0.1 | source_prior | 50.25 | 50.45 | -0.20 [-0.67, +0.30] | 1 |
| bge_base | 0.25 | mace | 50.32 | 50.87 | -0.55 [-1.02, -0.10] | 1 |
| bge_small | 0.02 | mace | 45.58 | 46.42 | -0.83 [-1.42, -0.22] | 1 |
| bge_small | 0.05 | ctx_eb | 45.78 | 46.33 | -0.55 [-1.27, +0.08] | 1 |
| bge_small | 0.1 | rgpo_style | 45.75 | 46.57 | -0.82 [-1.50, -0.08] | 1 |
| bge_small | 0.25 | source_prior | 45.95 | 46.43 | -0.48 [-1.23, +0.23] | 1 |
| tfidf | 0.02 | coteach | 30.58 | 30.65 | -0.07 [-0.13, +0.00] | 1 |
| tfidf | 0.05 | small_loss | 30.58 | 30.73 | -0.15 [-0.28, -0.03] | 1 |
| tfidf | 0.1 | coteach | 30.65 | 30.68 | -0.03 [-0.08, +0.00] | 1 |
| tfidf | 0.25 | ca_eb | 30.63 | 30.65 | -0.02 [-0.15, +0.10] | 1 |
