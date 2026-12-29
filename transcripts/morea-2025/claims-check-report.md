I checked the claims file against the paper, corrected what the paper's own numbers show is wrong, and judge it ready for an attempt.

**Checker result:** `claims/morea-2025.yaml: 24 claims, 24 quotes, 40 statistical values, 0 problems` (same before and after my edits).

**Changes, by claim:**
- **Header, post hoc readings:** The paper reports post hoc tests with fractional degrees of freedom: t(51.8), t(37.2) and t(35.9). Only one method gives those values: contrasts from the repeated-measures ANOVA that pool the error terms of the different effects. Those give at most 52, 39 and 36. A mixed model with only an observer random intercept gives whole numbers (65 and 45). The pooled method is now the main reading, and the random-intercept-only model is demoted to a variant.
- **exp1-crowding-160ms:** "Reproduced" now needs p below the paper's printed bounds (0.001, 0.01, 0.01), with p < 0.05 counting as partial, as in the other claims. I added an open point: the Methods do not say whether an unflanked vernier was also run at 160 ms.
- **exp1-uncrowding-160ms and exp1-duration-effect:** The "no difference" parts (Cubes against Rectangles, and Lines at 20 against 160 ms) are now judged on the paper's own test alone, as the protocol requires for a claim of absence. The first also uses the printed p bounds.
- **exp1-no-difference-20ms and exp2-lines-preview-no-effect:** Reading letters updated to match the revised header.
- **exp2-crowding-20ms:** The file said the Bonferroni correction covered two tests. The paper does not say this, so the family is now named as open, with two readings.
- **exp1-model-segmentation:** For Lines, the criterion now also accepts the vernier and the flankers both moving to Layer 1. The paper describes that case (Model simulations, paragraph 3).
- **exp3-preview-up-to-1000ms:** The criterion now uses its expected effect sizes (d for 120 and 1,000 ms), which it previously listed but did not apply.
- **exp4-table1-pairwise:** The thresholds of 19, and 15 to 18, matching pairs out of 21 are now marked as a choice made here, not the paper's.

**Still open:**
- **exp2-preview-comparable-to-160ms:** The paper gives no measure of "comparable". The file's 1.5-fold limit and Welch test are its own choices, so this outcome will rest on an assumption.
- **exp1-model-segmentation:** The 0.5 cut-off for "almost entirely" is not from the paper. The claim can only be tested if the deposited simulations include layer activity.
- **Experiment 3 statistics:** The reported F(7, 64) and t(64) do not fit a full design of 10 observers by 8 conditions, which would give 63. The statistical model behind them is unsettled.
- **The printed p = 0.05:** The paper counts it as significant for the 600 ms gap in Experiment 3 but not for Scrambled Cubes in Experiment 4. Each claim follows its own passage.
- **No PDF:** Figure asterisks and the model figure values could not be read, so the model criteria rest on the text and legends.

**Ready:** yes. All of this is recorded in the `checks` entry at the end of the file. Nothing was committed.
