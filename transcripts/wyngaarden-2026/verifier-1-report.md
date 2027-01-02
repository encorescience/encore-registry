## A. Outcomes

The claims file has 26 claims. The notebook tests all of them and treats none as blocked. My outcomes are 14 reproduced, 2 partially reproduced and 10 not reproduced. S, R, Q, F, V and P are the shared methods in the claims file.

| Claim | Outcome | Reason |
|---|---|---|
| rt-condition-effect | reproduced | F(4,180) = 5.022, p = 0.0007 (cell 18), equal to the paper. p < 0.005 in all 12 readings. |
| rt-large-gain-faster | reproduced (rests on an assumption) | LG-N p = 0.0048 and LG-SL p = 0.0484 (cell 20). LG-SL is above 0.05 in S2 with the 0.01 s floor (0.079) and in S2/R2 (0.094, 0.138). The main reading is supported by exact agreement with the published medians. |
| rt-large-loss-faster | reproduced | N minus LL = 0.0206 s, p = 0.0061 (cell 22). p < 0.05 in every reading. |
| rt-other-pairs-null | reproduced (rests on an assumption) | All seven p ≥ 0.058 in the main reading (cell 24). SL-LL falls below 0.05 in S1/R1 (0.041) and S1b/R1 (0.033) with the 0.001 s floor. |
| teps-subscales-correlated | partially_reproduced | With the scale's 8 items, r = 0.472 (n = 46) and 0.438 (n = 56), both p < 0.001 and both below 0.495 (cell 27). Only the lab's 9-item total, which counts item 6 twice, gives 0.553. |
| fig2c-motivation-not-correlated-with-traits | reproduced | TEPSa r = 0.120, p = 0.43; RS r = 0.052, p = 0.73 (cell 30). Null in all readings. |
| fig2c-lg-n-correlates-with-rs | not_reproduced | r = 0.017, p = 0.91, 95% CI -0.28 to 0.31 (cell 32). About zero in all readings. |
| fig2d-rs-by-tepsa-predicts-motivation | reproduced | t = 2.831, p = 0.007 (cell 34). With the lab's TEPSc it is exactly 2.799. p ≤ 0.0103 everywhere. |
| fig2d-simple-slopes | reproduced | Slope -0.0054 (p = 0.006) at the low end and +0.0017 (p = 0.025) at the high end; not significant from 41.5 to 53.5 (cell 36). Holds in all readings. |
| consummatory-pleasure-main-effect | not_reproduced (rests on an assumption) | TEPSc t = 1.891, p = 0.066 in the main reading (cell 38). S2/R2 gives p = 0.041 and 0.036. The printed 2.100 comes only from the 9-item total. |
| consummatory-pleasure-no-moderation | reproduced | p = 0.137, 0.135 and 0.506 in models (a), (b) and (c) (cell 40). None below 0.05 in any reading. |
| motivation-not-correlated-with-average-rt | reproduced (borderline, rests on an assumption) | r = -0.283, p = 0.057 (cell 42). With the 0.01 s floor for both measures, p = 0.044, which would fail. The sign is opposite to the heatmap's +0.22. |
| fig3-vs-condition-effect | reproduced | F = 24.19, p = 5e-16; F is 23.4 to 28.8 over all readings (cell 46). |
| fig3-vs-large-gain-highest | partially_reproduced | LG-N p < 0.0001 and LG-SL p = 0.044, but LG-LL p = 0.24 (cell 48). LG-LL passes only in S1 F1 `lab_thr5` and S1b F1 `lab` and `lab_thr5`. |
| fig3-vs-neutral-lowest | reproduced | Differences 0.976, -0.780 and -0.874, all p < 0.0001 in every reading (cell 50). |
| fig3-vs-other-incentives-similar | reproduced | p = 0.53, 0.93 and 0.95 (cell 52). Never below 0.29 in any reading. |
| vs-activation-no-rs-by-tepsa | reproduced | t = 0.18, 0.69 and -0.52. Smallest p over all readings is 0.431 (cell 54). |
| vs-activation-aberrant-rs | not_reproduced | Negative as stated, but t = -1.54, p = 0.132 (a) and t = -1.72, p = 0.093 (b). Smallest p is 0.062 (cell 56). p < 0.05 only without the covariates. |
| fig4-dmn-vs-hsls-interaction | not_reproduced | P1 t = -0.15, P2 t = -0.07, template weights t = -0.22. 0 of 84 readings pass for each (cell 61). |
| suppfig1-dmn-vs-lgn-interaction | not_reproduced | t = 0.25, p = 0.80. Smallest p is 0.67 (cell 63). |
| suppfig2-dmn-vs-lln-interaction | not_reproduced | t = -0.38, p = 0.71. Small Gain taken as LL gives t = 0.10 (cell 65). |
| fig4-dmn-vs-hsls-slopes | not_reproduced | Neither end is significant: p = 0.98 and 0.69 (cell 67). |
| suppfig1-dmn-vs-lgn-slopes | not_reproduced | p = 0.72 and 0.25 at the two ends (cell 69). |
| suppfig2-dmn-vs-lln-slopes | not_reproduced | The slope at high motivation is +0.06, p = 0.77 (cell 71). The null at the other end is not enough for partial. |
| dmn-vs-interactions-hold-with-tepsa | not_reproduced | t = 0.17, 0.63 and -0.18 (cell 73). None passes. |
| dmn-vs-no-tepsa-interactions | reproduced | The six main p values are 0.18 to 0.97 (cell 75). The lowest in the claim's own contrasts is 0.047 (LG>N, RS by TEPSa), above 0.0167. |

**Why the connectivity interactions and the LG>N correlation fail.** I checked the notebook's explanation in cell 96 against the public `total_df_n46.xlsx`.
- The table as it stands gives the paper's three interactions exactly (t = -2.570, -2.825, 2.767). It also gives the RT ANOVA (5.022) and F = 30.84 for the striatum.
- In 29 of 46 rows, `V_beta_new` equals the `V_beta` of a different row, to rounding. It never equals the row's own. The new RT columns are therefore out of order relative to the participant column, without using any OpenNeuro data.
- Re-pairing RS in those 29 rows removes the LG>N interaction (t = -0.64).
- That the z-stat columns follow the RT order rests on the notebook's correlations (0.65 to 0.82 re-paired, near zero otherwise). I did not recompute these.

## B. Problems

I found no error that changes an outcome. Items 1 to 3 are choices that decide one.

1. [affects a conclusion] **Response floor, cells 13, 28 and 42.** Using 0.01 s for HS>LS and 0.001 s elsewhere is inferred from the published table, not stated in the paper. It is well supported, because V_beta matches in 46 of 46. It decides rt-large-gain-faster and motivation-not-correlated-with-average-rt, so both should be labelled as resting on it.
2. [affects a conclusion] **TEPSc scoring, `scores`, cells 27 and 38.** The 8-item score follows the scale and the claims file, and is reasonable. It decides teps-subscales-correlated and, under R1, consummatory-pleasure-main-effect. The published values come from the 9-item total, and both are shown.
3. [affects a conclusion] **Sample and run readings, cell 13.** S2 rather than S1 decides rt-other-pairs-null. R1 rather than R2 decides consummatory-pleasure-main-effect. Both choices match the published table.
4. [does not affect a conclusion] **Covariates in `aberrant`, cell 56.** The criterion asks for tSNR and FD from MRIQC. The notebook uses its own values, although the MRIQC values are loaded. They correlate at 0.99.
5. [does not affect a conclusion] **TEPSc in `aberrant`, cell 56.** The mean of TEPSa and TEPSc uses the 8-item score only. The 9-item variant shown elsewhere is missing here.
6. [does not affect a conclusion] **Text that does not match the outputs, cell 11.**
   - It says 68 of 73 runs peak within 1 s; cell 9 gives 69.
   - It names 1003 run 1 as unresolved; cell 9 does not list it.
   - It gives seed ranges up to 0.13 and 0.32; cell 10 shows at most 0.117 and 0.245.
   - It gives F = 24.1; cell 46 gives 24.19.
   - The text appears to come from an earlier run.
7. [does not affect a conclusion] **Registration does not repeat under a fixed seed, cells 10 and 11.** The seed's effect on group results was not measured. LG-SL (p = 0.044) could cross 0.05, but the claim would stay partial.
8. [does not affect a conclusion] **Substitute preprocessing, `mid_fmri.py`.** ANTs and numpy steps replace fMRIPrep and FSL, which the notebook states. Support is good: FD and tSNR correlate at 0.99 with MRIQC, and the overlays in cell 8 look aligned. The re-paired z-stats correlate at 0.65 to 0.82 with the published ones, so a modest loss of sensitivity in the connectivity nulls is possible.
9. [does not affect a conclusion] **Hit and miss timing, `events_from_log`.** The outcome is placed 1 s after target onset for 1 s, "as in the events files". Cell 3 compares only the cue events.
10. [does not affect a conclusion] **Missing `abs` in the RS check, cell 96.** It would count large negative differences as equal. Cell 3 does the same check correctly and gets 46 of 46.
11. [does not affect a conclusion] **Origin of S2, cell 13.** S2 is taken from the group table, not built from `gen_zstats.sh` as the claims file says. That script lists 47 participants. The extra one is 1255, who has no complete TEPS, so the two routes agree.

**Claims file.** I found no misreading of the paper. One point it calls open can be settled: the participant dropped between 47 and 46 is 1255.

**Helper and code checks that passed.**
- `rm_anova` matches statsmodels, and `tukey` returns Supplementary Table 1 from the published medians.
- `motion` recovers a known movement to about 0.01 mm.
- `film` gives null z-values with SD 1.08, slightly liberal.
- The HRFs, contrast weights, contrast order and PPI centring match the paper's FSL templates.
- The `lab` mask is centred at y = 11.8 and overlaps the structural atlas region (Dice 0.80). Label 1 is the ventral striatum in the atlas file.
- No training and test data are mixed. The timing check in cell 9 leaves out the tested participant.

**Archive.** Version 1.1.3 has 3513 files, as the notebook says, and no derivatives folder, so preprocessing from raw images was necessary. No claim is blocked.

## C. What I could not check

1. **Hit and miss onsets against the events files.** Needs the largest onset and duration difference for `ConHit` and `ConMiss`, beside the cue check in cell 3.
2. **The direction of distortion correction.** Needs `epi_t1_mi` with the field map applied, omitted and reversed.
3. **Whether the seed changes group results.** Needs the group tables from at least one more complete run.
4. **Aberrant RS with the exact covariates.** Needs cell 56 rerun with the MRIQC values and the 9-item TEPSc.
5. **Row order of the column behind the published aberrant RS result (`Act_LG_minus_SG`).** Needs its correlation with the notebook's LG minus SG estimate, by the row's participant and by the re-paired one.
6. **Sensitivity of the connectivity nulls.** Needs confidence intervals for the interaction coefficients beside the published values.
7. **The matching of all 46 rows to log medians.** I confirmed 29 from the table alone. The full row-to-participant list would let a reader check the rest.
