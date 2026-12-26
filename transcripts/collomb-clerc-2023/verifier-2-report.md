# Verifier report, round 2: doi:10.1038/s41467-023-42380-6 on FIGSHARE:23659896 v1

I read the notebook outputs, the helper code, the claims file, the attempt record and the paper text. I did not download the data or re-run the notebook. The new helper code (`nuisance`, `joint`, `realign_to_choice`) was checked by reading only, because numpy is not installed here. Cell indices count from 0.

## 1. Outcomes and assumptions

The claims file has 27 claims, and the attempt record has an outcome for each. They are 4 reproduced, 2 partially reproduced, 2 not reproduced and 19 blocked (18 `data_missing`, 1 `other`). **I agree with all 27.**

| Claim | Stated outcome | Agree | Basis |
|---|---|---|---|
| fig1d-slower-punishment | partially reproduced | yes | Cell 18: the test holds (t = -3.06, p = 0.018). Means of 1679 and 2180 ms are outside tolerance under both readings. |
| fig1e-above-chance | reproduced | yes | Cell 21: 0.654 and 0.603, p = 0.0039 and 0.0014. |
| fig1e-accuracy-no-difference | reproduced | yes | Cell 23: p = 0.137. |
| fig1g-last-four-trials | reproduced | yes | Cell 26: both readings pass. |
| fig1h-ql-better-than-random | reproduced | yes | Cell 29: 636.6 against 732.0, p = 0.014, under label reading (a). |
| fig2c-qp-after-cue | partially reproduced, `assumed: true` | yes | Cell 34: a positive cluster overlaps the window, but the mean is 0.054 against 0.39. |
| fig2c-no-qr-after-cue | not reproduced | yes | Cell 37: all four readings have an overlapping cluster with pc < 0.05. Two of them overlap at one time point only. |
| fig2c-qp-above-qr-after-cue | not reproduced | yes | Cell 40: no reading of the paper's test gives a significant cluster with Qp above Qr. |
| figs2-s3-no-nucleus-side, fig2ab-expected-value-lfo, three fig2d claims, fig3ab-opposite-components, three fig3c claims, three fig3d claims, figs5-outcome-against-neutral, figs6-seven-of-eight, fig4-lfo-prediction-errors | blocked, `data_missing` | yes | Cell 8: the choice- and outcome-locked files hold trial 1 only. |
| fig4-other-bands-none, fig4-delta-punishment, bms-lfo-only | blocked, `data_missing` | yes | No delta, beta or gamma power is deposited. |
| figs4-cortex-similar | blocked, `other` | yes | The cortical data are elsewhere. The record explains the difference from my round-1 label, and I accept it. |

**Assumption.** Only fig2c-qp-after-cue has `assumed: true`: losses count as +1.
- It is stated in the record, cell 35, the Summary and the README.
- It is reasonable. The paper speaks of "the magnitude of the outcome", and the claims file prefers this reading.
- It decides the outcome. With signed losses the claim would be not reproduced, and the text says so.
- The other two fig2c outcomes are the same in all four readings, so they need no flag.

**Claims file.** I found no misreading that changes an outcome, and every claim quote is in the paper text. As in round 1, the fig1d criterion narrows "Average ± SEM across patients" to per-patient means. The paper does not state the within-patient summary.

## 2. Sentences against outputs

**Not supported, or stronger than the numbers**

1. **Summary, cell 51:** "With a patient's sites shuffled together, only the association with Qp is significant (pc 0.010 to 0.014), and with the covariates as well none is."
   - This holds only with losses counted as +1. With signed losses and joint shuffles, the Qp-minus-Qr difference is also significant, in the negative direction (cell 40, pc 0.0040 to 0.0055).
   - The combined check (covariates plus joint shuffles) was run in the main reading only.
   - The README states the first part correctly, with "(losses counted as +1)". The Summary needs the same limit.

2. **Cell 35:** "Slow change over the session thus accounts for most of the effect before the cue and part of that after it."
   - Trial number alone lowers the pre-cue estimate from 0.042 to 0.021, which is half (cell 34).
   - The fall to 0.016 also needs previous outcome and session terms, and previous outcome is not slow change.
   - The covariates explain on average 34% of the variance of Qp (cell 32). Cell 31 itself says they can remove a true effect.
   - "The covariates account for" would be supported. The causal reading is not.

3. **Cell 35:** "This is an association, not a response evoked by the cue."
   - The outputs do not show the absence of an evoked response. With covariates, a cluster from 0.52 to 1.06 s remains (cell 34).
   - The attempt record's wording, "this is not shown to be a response to the cue", is right.

4. **README:** "The effects are also there before the cue."
   - This is true for Qp and Qr. It is not true for the Qp-minus-Qr difference in the main reading (0.013, t 0.5 to 1.5, cell 40).

**Omissions**

- **Cells 35 and 38, without patients 1, 3 and 6.** Cell 35 gives the Qp window estimate of 0.073 but not the larger pre-cue estimate of 0.094 (cell 34). Cell 38 does not mention this check. There Qr is 0.055 in the window and 0.060 before the cue, with one whole-epoch cluster (cell 37). The pre-cue effect therefore does not come from the degenerate fits.
- **Cell 45.** It does not report the significant negative cluster in the signed, condition-scope reading with covariates (0.28 to 0.98 s, pc 0.021, cell 44).
- **README.** It reports the covariate result for Qr but not that Qp then exceeds Qr (pc 0.035 to 0.037), which favours the paper. The Summary does report it.

**Small points**

- The README says the notebook takes "about four minutes". The cell timestamps span about two and a half.
- In the README, "the regressions the cluster permutation test" lacks a comma.

**Everything else is supported.** The remaining "**Result:" text, the Summary, the README and the outcome notes match the outputs to rounding. I could not check statements about `questions/collomb-clerc-2023.yaml` or the data statement of Gueguen et al., because neither was supplied.

**My round-1 reasons.** The record gives them faithfully, in condensed form close to my wording. Three points were dropped:
- **fig1d:** the claim would be reproduced if medians were admitted.
- **fig2c-qp:** the scale mismatch alone separates partially reproduced from reproduced. I also gave a patient-level p of 0.23, which appears in the outcome notes but not in my reason.
- **fig1h:** the degenerate fits strengthen the drift concern.

None of these changes my position, but the second should be restored.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, median reaction time | Resolved as far as the criterion allows. The match is shown and put to the authors. |
| B2, effect before the cue | Resolved by the covariate checks and caveats, apart from the wording in items 2 and 3 above. |
| B3, correlated sites | Resolved. Joint shuffles and patient-level tests are reported, apart from item 1 above. |
| B4, scale of the estimates | Resolved. The text says the miss in size is not clear evidence against the paper. |
| B5, degenerate fits | Resolved. Other temperature limits barely change the estimates. The pre-cue result without patients 1, 3 and 6 should be stated. |
| B6, fig2ab partial evidence | Resolved (cells 44 and 45). |
| B7, artifact exclusion | Resolved as far as the files allow. The fragile timing is stated. |
| B8, re-alignment | Resolved. Z-scoring now precedes trial selection, signed readings are shown, and support for Figure 2d is disclaimed. |
| B9, nucleus and side | Resolved. Paired tests, signed readings and five seeds were added, and the claim of agreement was removed. |

**What remains that bears on a conclusion**
- The Summary sentence in item 1 and the two cell 35 sentences in items 2 and 3 should be corrected. No outcome changes.
- The three fig2c conclusions still depend on facts only the authors can give: the sign of losses, the scope of the z-score, and the units of LFO. The record asks for these.
- Drift and a true effect of expected value cannot be fully separated with these covariates. The notebook says so in cell 31.

## 4. Findings rated `critical`

**No finding is rated `critical`.** The record has 11 findings: 5 `major`, 2 `minor` and 4 about the paper with no severity. None gives `versions` or `fixed_in`.

I would not raise any to `critical`:
- **Finding 3 (patient 3, cell 10)** is the closest. The output shows correlations of 0.89 to 0.99 across all six dipoles. It does not show duplicated or misfiled data, and the record says the cause is unknown. `major` is right.
- **Finding 1 (trial 1 only, cell 8)** is shown by the output and evident to any user. `major` is right.

One evidence gap outside the critical ratings: finding 2 (only 4 to 12 Hz power deposited) points to cell 8, whose output shows rows, sites, times and trials but no frequency band or column name. The column name appears only in the text of cell 13. Printing the LFO column names in cell 8 would fix this.
