No outcome changed after the reader's answers, but seven now depend visibly on one choice the paper leaves open. The entry is locked, its check gives 0 errors, and the notebook ran clean in 355 s. The handover is built, and nothing is committed or pushed.

## The questions and what the answers changed

All three questions made the same point. The claims file said "only" the syntactic predictors were made orthogonal to Word Rate, and the paper does not say "only". The reader agreed and amended the criterion, so word frequency and prosodic breaks now have two readings:
- **(a)** not orthogonal to Word Rate, which the criterion says the paper's wording favours;
- **(b)** both orthogonal to Word Rate.

| Question | What the answer changed | Earlier outcome | Outcome now |
|---|---|---|---|
| `predictor-correlations` | The r of -0.517 (paper -0.54) now counts under (b). The best combination matches 5 of 6 values, up from 4. `cfg.surp` with `3gram.p` stays at 0.384 against 0.45. | partial | partial |
| `table1-roi-timecourse-counts` | (b) is now run with every anatomical rule. Counts are 21, 17, 12, 19, 19, 20 under (b), against 21, 21, 16, 16, 15, 11 under (a). No set of rules gets more than 2 of 6 within tolerance. | partial | partial |
| `fig5-word-rate-localizer` | The choice is now a listed open point. Under (a) no positive cluster survives correction at the main settings. Under (b) five do, all on the left. | not reproduced | not reproduced (assumed) |

## Other claims built on the same predictors

I re-ran the other 21 claims that use these predictors under both readings; only `quiz-scores-above-chance` is unaffected. All 21 keep their earlier outcome under (a). With every other open point at its first reading, (b) would change six of them, plus the Word Rate map:

| Claim | Earlier outcome | Outcome now, (a) | Under (b) |
|---|---|---|---|
| `fig4-mg-node-counts-four-rois` | partial | partial | reproduced |
| `table1-latl-markov` | not reproduced | not reproduced | reproduced |
| `table1-latl-mg` | reproduced | reproduced | not reproduced |
| `table1-lifg-markov` | partial | partial | not reproduced |
| `table1-lptl-cfg` | not reproduced | not reproduced | partial |
| `table1-mg-absent-outside-left-temporal` | reproduced | reproduced | not reproduced |
| `fig5-word-rate-localizer` | not reproduced | not reproduced | reproduced |

These 15 have the same outcome under both readings:
- **Reproduced:** `fig5-pos-bigram-posterior-temporal`, `fig5-pos-bigram-fusiform`, `whole-brain-frequency-lifg`.
- **Partial:** `fig4-cfg-surprisal-all-rois`, `fig4-pos-ngrams-four-rois`, `fig4-cfg-node-counts-latl-lptl`, `table1-latl-cfg`, `table1-lptl-markov`.
- **Not reproduced:** `table1-ratl-pos-bigram-cfg-surprisal`, `table1-lifg-no-hierarchical`, `table1-lptl-mg`, `table1-lipl-lprem-cfg-surprisal-only`, `whole-brain-no-cfg-mg-effects`, `fig5-cfg-surprisal-uncorrected-trends`, `whole-brain-mg-no-clusters-liberal`.

The totals are unchanged: 7 reproduced, 8 partial, 10 not reproduced, none blocked.

## For the verifier to weigh

- **Why I kept (a):** it was the main reading before any outcome was seen, and switching now would be choosing with the results in view. It is recorded as an assumption wherever (b) gives a different outcome.
- **The evidence is split:** the paper's wording favours (a), but its own r of -0.54 favours (b). Merely centring word frequency gives only -0.44. The record puts this question to the paper's authors.
- **The paper's main conclusion stays weakly supported:** the Minimalist Grammar effect in LATL holds in 3.5% of all joint readings, and not under (b) at the main settings.

I also updated the README, the helper `alice.py`, three findings in the record and the notes of every re-run claim.
