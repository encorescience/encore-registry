I've worked through every point in the round-1 report and recorded the round under `verifications`. The entry check and the clean run both pass: 0 errors, notebook 495 s, no failed cells, and the conclusions match the new numbers. Nothing is committed.

**Outcome changes** (now 11 reproduced, 5 partially reproduced, 10 not reproduced, 35 blocked):

| Claim | Before | Now | Why |
|---|---|---|---|
| fig2c | reproduced | partially reproduced, assumed | The paper's 21 group-housed male cells are exactly the 2022 recordings, so those cells are now the main reading; all 37 are a variant. On the 2022 cells the interaction holds, but isolated cells fire more at only 14 and 13 of 26 steps, and no Sidak test is significant with either post hoc method. |
| supt1-male | reproduced | partially reproduced, assumed | On the same 2022 cells, input resistance is higher but p = 0.0502. |
| ed2e | partially reproduced | not reproduced | The criterion needs a significant interaction under both spike readings, and it fails at -20 mV (p = 0.88). fig5d, which also fails one of two required readings, was already graded not reproduced. |
| fig3f | reproduced | not reproduced, assumed | The cluster that makes the difference holds only cohort 9 neurons, whose traces are non-negative although the Methods describe signed traces. With cohort 10 alone, p = 0.15 to 0.61. |

fig2e stays partially reproduced and is now marked as resting on the same 2022-cell assumption.

**Added or corrected:**
- **Prism-style post hoc tests:** Sidak tests with the pooled within-cell error (`patel.pooled_step_tests`) are shown next to the per-step t-tests.
- **Voltage-less female patch files:** every data series in the 13 files is now listed. Each holds only the one flat series; the 62 MB files hold a second histology image, not a second recording. The fig2d, three-way ANOVA and supt1-female blocks stand.
- **Curation:** the segmentation table of every session holds only `pixel_mask`, with no accepted or rejected column, so the paper's curation cannot be applied.
- **Ranks of imaged mice:** the subject descriptions of all 53 sessions are now printed. They name only cage and mouse, which confirms the ed6cd block.
- **Clocks:** every trace starts at 0 s. The one used session with 65,535 frames (Cohort13b-M1-2, isolation sucrose) shows no response at the true bout onsets, so its clock is not established. It is a new minor finding, and fig6n and ed8n are also shown without it.
- **Stimulation code:** code-4 ("with opto") trials show no difference in cue response from code-3 trials. They also appear in cohort 16, the BLA cohort the paper does not stimulate. This is a new minor finding.
- **Cohort 10 variants** for every nonspecific BLA claim. Only fig3f changes.
- **Decoding:** eligible-bout counts under three readings of the bout rule give the same 1 and 2 qualifying mice, so the block stands. The decoder is now run on those mice for information only.
- **Random bout matching:** a mean over 200 draws is added for fig5b, fig5d and fig6c. None pass, and fig6c is now stable across seeds (one-sided p = 0.16 to 0.19).
- **Other variants:** fig3k without the 50-lick rule (8 mice, r = -0.594).
- **Header and README:** the header now says 7 of the 10 patch-clamp claims are tested, and the README table is updated.
- **New findings:**
  - the two above;
  - a question to the paper's authors about cohort 9's non-negative traces.

  Existing findings now include the new evidence.
- **Question for a reader:** in `questions/patel-2026.yaml`, on fig3f's cut rule, which read literally picks one cluster.

**Disagreements kept and recorded:**
- **ed5d:** kept as partially reproduced; the verifier says not reproduced. "Modest" holds and "transient" does not, which fits "holds only in part".
- **ed9c:** kept as blocked, not_runnable; the verifier says co-registration could be run. The criterion names CellReg, which is MATLAB software, and any substitute method would change the fraction measured.
- **ed9e to ed9q:** the reason stays data_missing; the verifier gives "other". Both say blocked.

**Not done:** Supplementary Table 1 is not in `paper/` (the supplement file is the reporting summary), so no input-resistance values were checked against it.
