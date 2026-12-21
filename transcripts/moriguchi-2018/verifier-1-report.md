**A. Outcomes** (17 claims in the claims file)

| Claim | Outcome | Reason |
|---|---|---|
| fig1-pp-forefoot-decrease | reproduced | Cell 15: post is below pre on the paired t-test in all 6 data×cycle combinations (P from 3.5e-05 to 0.0032). Both means are within tolerance in every combination, e.g. deposited/complete gives 361.5 → 335.3 against the paper's 357.5 → 336.9. |
| fig1-pp-rearfoot-decrease | reproduced | Cell 17: t-test P ≤ 0.008 everywhere, all means within tolerance, and 17 of 17 subjects decrease. |
| fig1-pp-total-decrease | reproduced | Cell 19: t-test P ≤ 0.00028 everywhere, all means within tolerance. |
| fig2-pti-forefoot-decrease | reproduced | Cell 21: t-test P ≤ 0.021 everywhere, all means within tolerance. |
| fig2-pti-rearfoot-decrease | reproduced | Cell 23: t-test P ≤ 0.0093 everywhere, all means within tolerance (cleaned/middle pre is 29.36 against the paper's 31.0 ± 3.1). |
| fig2-pti-total-decrease | reproduced | Cell 25: t-test P ≤ 0.019 everywhere, all means within tolerance. |
| fig12-midfoot-unchanged | reproduced | Cell 27: no t-test reaches P < 0.05 for PP or PTI under any reading (the lowest is 0.06, for "all" contacts). Means are within tolerance under the "complete" reading but not under cleaned/middle. |
| table1-rom-unchanged | reproduced | Cell 29: t-test P is 0.61 (knee extended) and 0.79 (knee at 90°), and the means match the paper to 0.1°. Only 17 subjects have values (the paper says 20), and the paper's P values (0.49, 0.68) are not reproduced exactly. |
| table2-gait-parameters-unchanged | reproduced | Cell 31: all five t-test P ≥ 0.07, all means within tolerance, and four of the five P values match the paper. Number of steps gives 0.675 against the paper's 0.99. These values are the authors' own per-subject values from the Summary sheet, not computed from the walks. |
| fig3-hsff-up-ff-down | reproduced | Cell 33, "complete" cycles: HS-FF goes up (t P 0.0078 cleaned, 0.029 deposited) and FF goes down (P 0.00016 in both). Under the "middle" reading HS-FF is not significant (P 0.54 and 0.17). |
| fig3-forefoot-contact-decrease | reproduced | Cell 35, "complete": t P 0.00025 (cleaned) and 0.0035 (deposited). Under "middle" the t-test is not significant (0.12, 0.077) and the Wilcoxon test is (0.047, 0.03). |
| fig3-rearfoot-contact-decrease | reproduced (fragile) | Cell 37: on cleaned data t P is 0.047 (middle), 0.014 (complete) and 0.0046 (all). On the deposited data every t-test is non-significant (0.44, 0.21, 0.15), which would make this only partially reproduced. The result therefore depends on the author's data cleaning; see B1. |
| muscle-activation-sequence | blocked (data_missing) | I checked the archive: E files have only Time, TA and GM columns, with no heel-switch channel, and EMG exists for 9 of 20 subjects. The criterion needs TA cessation and reactivation as a percentage of stance, which requires heel strike. The TA/GM ordering part could have been tested on the EMG alone (B4). |
| table3-gm-onset-delayed | blocked (data_missing) | Percentage of stance from heel strike, and the E and P files have no shared time zero (B3). |
| table3-gm-peak-delayed | blocked (data_missing) | Same reason as GM onset. |
| table3-gm-unchanged | blocked (data_missing) | The archive's 234 files are P_, E_ and Summary-sheet.txt/.xlsx, with no maximum isometric contraction recordings, so %IEMG cannot be computed. Active and cessation times need heel strike. |
| table3-ta-unchanged | blocked (data_missing) | Same reasons as GM. |

**B. Problems**

1. [affects a conclusion] Cells 12–13 and `file_problems` use a "cleaned" reading that is the author's own choice and appears nowhere in the claims file. It drops 21 walks and leaves 17 subjects, with 1 to 4 walks per condition. The rules themselves are sound and blind to the outcome:
   - 007 post and 009 pre are byte- or table-identical (cell 5).
   - In flagged files the total-surface PP is below the forefoot PP (cell 7, P_006_post3 has 330.7 against 541.5), which cannot happen.
   - However, fig3-rearfoot-contact-decrease is significant only on cleaned data.
   - A milder cleaning that drops only the 007/009 duplicates was not run.
   - The docstring says the unflagged files have 75–100% PP agreement, but no output shows this.
2. [does not affect a conclusion] Readings that differ from the claims file:
   - The "all contacts" reading is an extra variant beyond O2's two readings.
   - O1 reading (b), both feet, cannot be run because the P files hold one foot. The notebook says so in cell 4.
   - The O5 variant (choose the test by Shapiro-Wilk) is printed but never applied. Applying it changes no outcome: for midfoot under cleaned/all, Shapiro gives 0.023 and the Wilcoxon P is 0.057; for ROM, the Wilcoxon P values are 0.82 and 0.64.
3. [does not affect a conclusion] `stance_lag_scan` / cell 9 does not support the conclusion it is used for:
   - Stance is periodic, so taking the argmax over lags of ±6 s picks an arbitrary period copy.
   - The plateau is broad: on synthetic data with a shared clock, the best lag came out at 0.2 s, so "within 0.1 s of 0" fails even when the clocks agree.
   - Better evidence that the clocks differ is already in the outputs: `gm_ratio_lag0` is ≤ 0.70 in a quarter of walks (minimum 0.04), and E files last 10.2–20.85 s while P contacts end by about 11 s.
   - The blocking rests on the missing heel switch and MVC recordings anyway.
4. [does not affect a conclusion] Cell 38 says all EMG content is blocked. The "GM onset falls during TA activity" part of muscle-activation-sequence needs no heel strike and could have been reported for the 9 subjects. The claim would still be blocked, because its tolerance on cessation and reactivation needs percentage of stance.
5. [does not affect a conclusion] Table 1 and Table 2 use the deposited Summary-sheet values. That suits the claims, but stance time and swing time could also have been checked against the P-file events (`steps().stance`), and they were not.
6. [does not affect a conclusion] Cell 8 hides Summary-sheet.xlsx (14 KB) from its "other files" list because it filters on the "Summary-sheet" prefix. The xlsx is never opened, so any extra sheets in it (for example EMG parameters) are unchecked.

Helper checks I ran:
- On a synthetic P file, `parse_pressure`, `steps` and `pp_match_fraction` gave the expected values: HS-FF, FF, FF-TO and the contact durations were correct, a midfoot contact with no overlap became NaN, and the match fraction was 1.0.
- `select_cycles` indexing was correct.
- Units (kPa, kPa·s, s) match the paper's magnitudes.
- No training/test split is involved, so leakage does not apply.
- No chance level is relevant.
- I found no misreading of the paper in the claims file.

**C. What I could not check**

- Whether Summary-sheet.xlsx contains more than Summary-sheet.txt. Printing its sheet names and shapes would settle this.
- The per-file PP-match fractions for unflagged files. A printed full `frac` table would settle this.
- Whether fig3-rearfoot holds under a cleaning limited to the 007/009 duplicates. A `table("rear_contact")` run on that drop set would settle this.
- The lag-scan conclusion reduced modulo the stride period. Showing the best lag modulo the stride, or the distribution of `gm_ratio_lag0 / gm_ratio_best`, would settle this.
- How often GM onset falls while TA is above threshold, per walk, on the EMG alone (B4).
