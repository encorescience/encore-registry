The attempt on pavlov-2020 is finished: all 28 claims were tested. 20 are reproduced, 7 partially reproduced, 1 not reproduced and none blocked. The entry passes its checks, ran cleanly from a fresh environment, and the handover package is built. I haven't verified it, committed it or pushed it.

## 1. Outcomes

| Claim | Outcome | Main numbers (paper) |
|---|---|---|
| fig1b-accuracy-task-load | reproduced | F 432.1 and 138.0 (431.8 and 138.8) |
| fig1b-task-load-interaction | reproduced* | F 22.7 (22.1) |
| fig1b-pairwise-conditions | reproduced | pattern holds in 8 of 8 readings |
| figs1-evoked-response-early-delay | reproduced* | two peaks, at -6.52 and -6.24 s |
| figs2-s4-roi-topography | reproduced* | all three bands agree |
| fig2-theta-task-performance-interaction | reproduced* | β -2.88, p 0.0048 (-3.07, 0.004); fragile |
| fig2-theta-high-performers | reproduced* | 23.5% against 13.3% |
| fig2-theta-main-effect-task | reproduced* | β -3.28 (-3.41) |
| fig2c-theta-executive-index | partial* | rho 0.200, p 0.013 (0.24, 0.002) |
| figs5-theta-by-task-correlations | partial* | rho 0.167 (0.2) |
| theta-retention-no-correlation | reproduced* | rho -0.003 (-0.01) |
| theta-retention-load5-no-correlation | reproduced* | rho -0.008 (-0.03) |
| fig3-alpha-no-performance-effect | reproduced* | smallest p 0.097 |
| figs3-alpha-task-hemisphere | reproduced* | 2.72 and 4.84 (2.75 and 5.19) |
| fig4-beta-task-performance-interaction | partial* | β 1.47, p 0.0056 (1.51, < 0.001) |
| figs5-beta-by-task-correlations | partial* | rho -0.170 (-0.23) |
| fig4-beta-main-effect-task | partial* | intercept -9.87 (-8.95), Task 1.71 (1.84) |
| figs4-beta-task-load-interaction | **not reproduced*** | β -0.87, p 0.17 (-1.46, 0.002) |
| fig4c-beta-executive-index | reproduced* | rho -0.253 (-0.26) |
| figs5-alpha-executive-index | reproduced* | rho -0.094 (-0.05) |
| theta-beta-indices-uncorrelated | reproduced* | rho -0.087 (-0.12) |
| bayes-two-predictor-model | partial* | same order; Bayes factor 35.5 (135.5) |
| residual-change-theta | partial* | rho 0.197 (0.24) |
| residual-change-beta | reproduced* | rho -0.263 (-0.28) |
| residual-change-alpha | reproduced* | rho -0.092 (-0.06) |
| alpha-load-modulation-no-correlation | reproduced* | rho 0.112 and 0.061 (0.04 and 0.03) |
| tables4-reliability-eeg | reproduced* | all 12 values within 0.01 |
| tables4-reliability-accuracy | reproduced | 4 of 4 within tolerance |

\* The outcome rests on a stated assumption.

**The two weakest beta outcomes depend on three trials.** In `sub-038` (Manipulation, 5 letters) my minimum of 12 trials kept three with artefacts above 500 µV. Without them, `figs4-beta-task-load-interaction` (p 0.0010) and `fig4-beta-task-performance-interaction` (p 0.0014) would both be reproduced. I saw this only after the first results, so I kept the rule I had fixed beforehand and recorded the alternative in the notes. The verifier should look at this first.

## 2. Dataset, assumptions and questions

**Findings about the data**
- **Critical:** `sub-146` and `sub-149` are the same recording under two identifiers, in all three snapshots, so I analysed 155 participants. The paper's printed ANOVA values come out exactly with all 156 rows, so the copy was in the published behavioural analysis too.
- **Major:** the files carry no record of which ICA components or trials the paper removed.
- **Minor:**
  - 947 trials have several button presses, and nothing says which one counts.
  - `sub-060` is one trial short.
  - The `STATUS` events are not described.

**Assumptions**
- **Cleaning:** components correlating with an eye channel at |r| ≥ 0.3 are removed. Trials beyond 100 µV are rejected, but at least 12 per condition are kept.
- **Baseline:** averaged over the trials of a condition. The paper's Tables S1 to S4 fit this and not a per-trial baseline.
- **No response:** counted as incorrect, as in the authors' own accuracy file.

**Questions for the paper's authors** (recorded as findings)
- Which baseline was used?
- Which components and trials were removed?
- What were the pairwise test, the Bayes prior, the residual change score, the Cronbach items, the inputs to the alpha-by-load regression and the model coding, and how were missing responses scored?

The paper also gives two p-values for one alpha effect (0.359 and 0.395). I asked no reader any questions.

## 3. Protocol points

1. **Cleaning done by eye.** Step 1.6 assumes a short list of readings, but here the choices are unlimited. I fixed one rule before computing any claim and showed 10 variants of cleaning and trial selection.
2. **Flaws found after seeing results.** The protocol doesn't say what to do when a pre-set rule turns out to have a flaw. I kept the rule and disclosed the effect.
3. **Duplicate already in the paper.** "Count each recording once" conflicts with matching the paper's n. I used 155 and showed 156.
4. **Using printed results to choose a reading.** The protocol doesn't say whether this is allowed. I did it for the baseline and said so; one of the values used, the beta intercept, is itself tested by a claim.
5. **R-only methods.** There is no guidance on these. I rewrote them in Python. The notebook checks the mixed model against statsmodels, and I compared all of them with R outside the notebook.
6. **Listing every file identifier in the header** (`openneuro.md`) is impractical for 315 files. A notebook cell prints them instead.
7. **`assumed` when only some readings differ.** The protocol is unclear here. I set it on every EEG claim, and on the one behavioural claim whose readings disagree.

## 4. Runtime and failures

The final clean run took 469 s, of which 6.4 min was streaming and reducing the recordings. Nothing failed in it; earlier development runs had small code errors, which I fixed. The evoked-response timing check could not confirm marker timing for 12 of the 156 participants; the notebook names them. Work ended at 13:37 UTC, well before the deadline.
