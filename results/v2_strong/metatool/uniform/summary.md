# uniform CPU grid

Seeds 20–39. Accuracy and paired differences use 10,000 percentile seed bootstrap replicates.
Holm adjusts all 144 exact two-sided sign-flip comparisons of hybrid against individual baselines.
The best baseline maximizes observed cell accuracy, excluding the oracle. The displayed CIs are pointwise.
Exchange rates use the running-maximum verified-only curve. Infinity denotes an upper-censored rate.
Zero denotes accuracy at or below the no-verification floor.

Hybrid strictly leads in 0/12 cells and trails in 11/12. Holm-significant wins and losses were 0 and 0, respectively.

| Condition | ρ | Best baseline | Hybrid % | Best % | Δ pp [95% CI] | Holm p |
|---|---:|---|---:|---:|---|---:|
| bge_base | 0.02 | ctx_eb | 50.28 | 50.45 | -0.17 [-0.68, +0.33] | 1 |
| bge_base | 0.05 | mace | 50.55 | 50.62 | -0.07 [-0.43, +0.33] | 1 |
| bge_base | 0.1 | rgpo_style | 50.30 | 50.58 | -0.28 [-0.63, +0.05] | 1 |
| bge_base | 0.25 | mace | 50.37 | 51.00 | -0.63 [-1.17, -0.17] | 1 |
| bge_small | 0.02 | mace | 46.05 | 46.22 | -0.17 [-0.87, +0.43] | 1 |
| bge_small | 0.05 | source_prior | 45.90 | 46.40 | -0.50 [-1.13, +0.07] | 1 |
| bge_small | 0.1 | rgpo_style | 45.82 | 46.52 | -0.70 [-1.35, -0.05] | 1 |
| bge_small | 0.25 | rgpo_style | 46.30 | 46.70 | -0.40 [-1.27, +0.48] | 1 |
| tfidf | 0.02 | small_loss | 30.60 | 30.70 | -0.10 [-0.20, -0.02] | 1 |
| tfidf | 0.05 | coteach | 30.58 | 30.68 | -0.10 [-0.25, +0.03] | 1 |
| tfidf | 0.1 | ca_eb | 30.70 | 30.70 | -0.00 [-0.10, +0.12] | 1 |
| tfidf | 0.25 | source_prior | 30.65 | 30.68 | -0.03 [-0.18, +0.10] | 1 |
