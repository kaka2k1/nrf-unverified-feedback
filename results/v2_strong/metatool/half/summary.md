# half CPU grid

Seeds 20–39. Accuracy and paired differences use 10,000 percentile seed bootstrap replicates.
Holm adjusts all 144 exact two-sided sign-flip comparisons of hybrid against individual baselines.
The best baseline maximizes observed cell accuracy, excluding the oracle. The displayed CIs are pointwise.
Exchange rates use the running-maximum verified-only curve. Infinity denotes an upper-censored rate.
Zero denotes accuracy at or below the no-verification floor.

Hybrid strictly leads in 0/12 cells and trails in 12/12. Holm-significant wins and losses were 0 and 0, respectively.

| Condition | ρ | Best baseline | Hybrid % | Best % | Δ pp [95% CI] | Holm p |
|---|---:|---|---:|---:|---|---:|
| bge_base | 0.02 | verifier_corrected | 50.43 | 51.02 | -0.58 [-1.03, -0.15] | 1 |
| bge_base | 0.05 | verifier_corrected | 50.33 | 51.10 | -0.77 [-1.15, -0.35] | 0.4192 |
| bge_base | 0.1 | source_prior | 50.47 | 51.22 | -0.75 [-1.15, -0.40] | 0.1524 |
| bge_base | 0.25 | ctx_eb | 50.32 | 51.13 | -0.82 [-1.23, -0.42] | 0.251 |
| bge_small | 0.02 | rgpo_style | 45.75 | 46.43 | -0.68 [-1.32, -0.12] | 1 |
| bge_small | 0.05 | mace | 45.60 | 46.43 | -0.83 [-1.35, -0.32] | 0.924 |
| bge_small | 0.1 | rgpo_style | 45.97 | 46.77 | -0.80 [-1.57, -0.03] | 1 |
| bge_small | 0.25 | verifier_corrected | 46.22 | 46.72 | -0.50 [-1.27, +0.22] | 1 |
| tfidf | 0.02 | coteach | 30.52 | 30.73 | -0.22 [-0.33, -0.12] | 0.2715 |
| tfidf | 0.05 | small_loss | 30.58 | 30.72 | -0.13 [-0.28, +0.02] | 1 |
| tfidf | 0.1 | coteach | 30.63 | 30.75 | -0.12 [-0.27, +0.03] | 1 |
| tfidf | 0.25 | ctx_eb | 30.58 | 30.63 | -0.05 [-0.13, +0.03] | 1 |
