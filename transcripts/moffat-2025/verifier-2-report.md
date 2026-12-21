# Verifier report, round 2: Moffat & Cross (2025), OSF:wh2m3

The claims file has 16 claims. The attempt record gives 16 outcomes: 14 reproduced and 2 partially reproduced (brain-contrast-performed-unknown and body-competence-moderation). Cell indices below are 0-based and refer to the round-2 notebook.

## 1. Outcomes and assumptions

I agree with all 16 outcomes. Notes on six of them:

- **body-competence-empathy-negative: reproduced, assumed, seed-sensitive.** I agree.
  - The assumption is stated: the priors stored in `beh_m1.rds`.
  - It is reasonable. Cell 14 shows the stored priors, and cell 18 shows the refit matches the deposited posterior to 0.045 posterior SD.
  - The record says plainly that both of the claims file's O1 prior readings give not reproduced (cell 33). Four of five seeds reproduce.
- **recognition-none: reproduced, assumed.** I agree.
  - The assumption is stated: the script's per-condition rate is the paper's predictor.
  - It is reasonable. With the script's priors this predictor gives the paper's value: −2.89 against −2.96 (cell 53).
  - The literal nearest-estimate rule would give not reproduced (cell 52: "said performed", model 2, −3.96 [−6.80, −1.17]). The record states this.
- **brain-aggregated-ipl-trends: reproduced, assumed, seed-sensitive.** I agree. It reproduces under four of five seeds (cell 59; right IPL upper bound −0.0013 to 0.0019).
- **brain-performed-negative: reproduced, assumed, seed-sensitive.** I agree with the label under the rule that the claim's own seed decides, but this is the weakest outcome in the attempt.
  - Only the claim's seed gives all four ROIs, and its left IFG bound prints as −0.000 (cell 62). The other four seeds give partial.
  - The record states all of this.
- **brain-contrast-performed-unknown: partially reproduced, assumed.** I agree. Under the printed formula the right MC contrast includes 0 under all five seeds at 8000 draws: upper bound 0.006 to 0.011 (cell 68).
- **brain-inverted-responses: reproduced.** I agree.
  - Judging the prediction at the largest error by its median is a stated deviation. The left STG HPD reaches 0.17 (cell 71).
  - It rests on the same Analysis.Rmd choices for the open details as the other brain claims, but it is not marked `assumed` and has no run over the alternative readings. This is minor.

## 2. Sentences the outputs do not support

- **Summary, cell 80:** "The variants use fewer draws, so their HPD bounds can differ from the main fit's by a few thousandths."
  - For the brain model this understates the difference, and it hides changes of outcome. The main reading's row in the 4×1000 runs gives:
    - Right IPL aggregated [−0.218, −0.008], not reproduced (cell 58, row 1). The 8000-draw seeds give upper bounds of −0.0013 to 0.0019 (cell 59).
    - Right MC contrast substantial, so the contrast claim is reproduced (cell 68, row 1). The 8000-draw seeds give upper bounds of 0.006 to 0.011.
  - For the trait model the bounds differ by about 0.1 (16.63 in cell 26 against 16.75 in cell 27).
- **Cells 60 and 69 and the record notes:** "Over the 48 combinations … 1 reproduces the claim, 23 partially and 24 not" (brain-contrast-performed-unknown).
  - The number is correct, but the one reproducing combination is the main reading itself at 4×1000 draws (cell 68, row 1). Nothing says so, and it contradicts the 8000-draw decision.
  - The same row gives not reproduced for brain-aggregated-ipl-trends (cell 58), which is also unmentioned.
- **README:** "It takes about 35 minutes". Cell 78 prints "notebook ran in 30.4 min".
- **Cell 37:** the trend-rule results (self-esteem a and c; autistic traits c, 0.099) come from the 2000-draw row of cell 36. The slopes quoted next to them come from the 8000-draw seed fit. Nothing says so; this is minor.

Every other sentence of the Result cells (22–79), the Summary, the README and the record notes matches the printed outputs.

**My round-1 reasons in the record.** They are faithful. They keep my wording, with the relevant B points folded in (B2, B3, B4, B5 and B1). They omit only my remark that the 4×1000 run gave not reproduced for the right IPL. The cell numbers refer to the round-1 notebook.

## 3. Round-1 points

All are resolved:

- **B1 (recognition-none).** Five-seed checks with default priors are run for both the rate and the per-trial response (cell 53). The reading the literal rule picks is printed (cell 52), and the assumption is stated.
- **B2 (priors of the trait model).** Cells 33 and 34 say plainly that the claim fails under both O1 readings.
- **B3 (seed agreement).** It is printed in cells 33, 59 and 62.
- **B4 (brain formula).** The printed formula is now the test (cells 56–72). This changed the contrast outcome.
- **B5 (complexity slope).** Cell 50 says the paper's −35.60 is shrunk by the prior.
- **B6 (missing trials).** Cell 12 shows the 11 participants with missing trials are the same 11 whose rates disagree, and that the rates are counts over 20 trials.
- **B7 (`rds_priors`).** All six deposited models are refit and compared with their deposited draws (cell 18).
- **B8 (unused `kind`).** It is removed (cell 24).
- **Section C.** Analysis.Rmd's calls and prior blocks are printed verbatim (cell 16), and every item listed there is now run.

What remains that bears on a conclusion:

- **brain-performed-negative:** reproduced at one seed in five, on a bound of −0.000.
- **brain-contrast-performed-unknown:** the partial outcome is sensitive to the number of draws (see section 2), but it is not marked `seed_sensitive`.
- **recognition-none:** reproduced only under the stated assumption. The trial-level response is substantially associated with estimation error.
- **The claims file (reported, not corrected).** recognition-none's criterion offers only per-trial predictors. The paper's own brain model uses a "recognition rate" (Results, line 147 of the text), so the claims file's readings omit the per-participant rate that decides this outcome.

## 4. Critical findings

No finding in the record is rated `critical`, and none needs to be:

- Finding 1 is minor; finding 2 is major.
- Findings 3–6 have no `severity`.
- Finding 5 (the enjoyment HPD) names no notebook cell. Its comparison with Analysis.html is not shown in any output.
