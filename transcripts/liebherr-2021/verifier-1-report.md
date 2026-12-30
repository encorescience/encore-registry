## A. Outcomes

I count 25 claims in the claims file. The notebook tests all 25 and blocks none, so step 4 does not apply. Outcomes are judged on the deposited labels and data, which is what the criteria describe. My count is 24 reproduced and 1 partially reproduced.

| Claim id | Outcome | Reason |
|---|---|---|
| fig2-environment-affects-count | reproduced | χ²(2) = 12.08, p = 0.0024 with the ratio rule (39 participants, 16 outliers, as in the paper). The difference rule gives 14.77, p = 0.0006 (cell 33). |
| fig2-campus-count-reduced | reproduced | Campus − Lab −0.74 (p = 0.0044) and Campus − Field −0.65 (p = 0.014). Both also hold under the difference rule (cell 35). |
| fig2-lab-field-count-same | reproduced | Field − Lab −0.08 (95% CI −0.54 to 0.37), p = 0.930. The difference rule gives p = 0.870 (cell 37). |
| fig3-lab-mmn-and-p3 | reproduced | At Fz and Cz in both tasks, the 100–250 ms mean is −0.84 to −1.26 µV and the 250–375 ms mean is +1.90 to +2.87 µV (cell 41). |
| fig3-lab-count-centroparietal | reproduced | For set (a), MMN is −1.10 in Count against −0.85 in Ignore, and P3 is 0.96 against 0.51. Set (b) agrees, and the P3 maximum in Count is at Cz (cell 43). |
| fig3-walking-erps-similar-but-reduced | reproduced | At Cz the signs, the reduction from Lab and the Campus < Field P3 order hold in each task and in their mean. Peaks fall at 292–316 ms, within 300 ± 30 (cell 45). |
| fig3-walking-task-differences | partially_reproduced | The P3 part holds in every reading. The MMN accentuation in Ignore holds over the frontal set but fails at Cz, where Count is more negative (Field −0.81 against −0.77, Campus −0.72 against −0.66), so the "Fz and Cz" reading fails (cell 47). |
| table1-mmn-three-way-interaction | reproduced | χ²(2) = 7.67, p = 0.0216, n = 4,400,681 (cells 49, 53). |
| fig4-mmn-present-in-every-cell | reproduced | All six differences are negative (−0.28 to −0.69 µV), p < 0.001 under both Tukey readings (cell 55). |
| fig4-mmn-largest-in-lab | reproduced | χ²(2) = 799.64. Ignore: 0.665 (Lab), 0.363 (Field), 0.281 (Campus). Count: 0.694, 0.317, 0.306 (cell 57). |
| fig4-mmn-reduction-from-standards | reproduced | The four contrasts for standards run from −0.36 to −0.48, all p < 1e-5. Each exceeds the matching change for deviants, at most 0.16 in size (cell 59). |
| mmn-counting-effect-differs-from-field | reproduced | Lab − Field 0.074 (Šidák p = 0.028) and Campus − Field 0.071 (p = 0.038), equal to the paper (cell 61). It is fragile; see B1. |
| table1-p3-three-way-interaction | reproduced | χ²(2) = 33.40, p < 0.001 (cells 49, 63). |
| fig4-p3-present-in-five-cells | reproduced | All five are positive with 12-cell Tukey p ≤ 0.038. The largest are Campus/Count 0.0376 and Field/Ignore 0.023 (cell 65). |
| fig4-p3-absent-campus-ignore | reproduced | 0.132 µV (95% CI 0.012 to 0.252), Tukey p = 0.588. The absence rests on the correction, as uncorrected p = 0.032 (cell 67). |
| fig4-p3-decreases-lab-field-campus | reproduced | All four decreases are 0.083 to 0.379 µV, p ≤ 1.2e-6 under both Šidák readings (cell 69). |
| fig4-p3-counting-amplifies | reproduced | 0.205, 0.134 and 0.074 µV in Lab, Field and Campus, p ≤ 1.3e-5 (cell 71). |
| fig4-p3-counted-deviants-stronger-lab-field | reproduced | Deviants: +0.292 (Lab) and +0.148 (Field), p < 1e-15. Standards: 0.087 and 0.014 (cell 73). |
| fig4-p3-counted-deviants-same-campus | reproduced | −0.014 µV (95% CI −0.043 to 0.014), Tukey p = 0.998 (cell 75). It reverses once labels are corrected; see B1. |
| p3-standards-less-negative-walking | reproduced | Ignore: −0.573 (Lab), −0.278 (Field), −0.178 (Campus). Count: −0.486, −0.264, −0.266 (cell 77). |
| tables1-midline-topography | reproduced | The difference is largest at Cz and smallest at Oz in both windows. The Cz and Oz coefficients and t values equal Table S1, which I read in the supplement (cell 79). |
| table3-step-time-faster-campus | reproduced | −18.0 ms, χ² = 16.38. All eight readings lie between −17.7 and −21.1 ms, inside 18 ± 4.44 (cell 84). |
| table3-step-time-variability-higher-campus | reproduced | +0.301 log variance, χ² = 7.25, p = 0.007. All readings have p < 0.01 (cell 86). |
| table3-no-task-effect-on-gait | reproduced | p = 0.570 (mean) and 0.475 (variability) with the raw MAD, which the authors' script uses. The scaled-MAD, all-intervals reading would give only partial; see B2 (cell 88). |
| table3-no-task-by-environment-on-gait | reproduced | p = 0.205 and 0.673. No deposited reading falls below 0.05 (cell 90). |

## B. Problems

1. **[affects a conclusion] Mislabelled and late data in the deposit (cells 8, 14, 16, 18, 29, 61, 75, 88).** The evidence is convincing: movement differs by more than tenfold between seated and walking, and the logs match. The problems are in the paper's own inputs, not errors by the analyst. They do not change the outcomes under the criteria as written, but these results must accompany them:
   - *fig4-p3-counted-deviants-same-campus* reverses: +0.134 µV, p = 4e-16 (corrected) and +0.097, p = 7e-7 (unaffected).
   - *mmn-counting-effect-differs-from-field* loses its Lab–Field half: p = 0.80 and 0.26. Leaving out only the four late participants removes both halves (p = 0.14 and 0.16).
   - *table3-no-task-effect-on-gait* becomes partial in the corrected set's first reading: mean step time p = 0.0275. In the unaffected set it is 0.090.

2. **[affects a conclusion] Readings disagree for table3-no-task-effect-on-gait (cell 88).** With MAD × 1.4826 and all intervals kept, task affects variability (p = 0.021 with 39 participants, 0.016 with 41). "Reproduced" is justified only because `code/eeg_gait.m` uses `mad(prom,1)`, the raw MAD. I confirmed this in the script. The conclusion should say so.

3. **[affects a conclusion] The "Fz and Cz" reading fails for fig3-walking-task-differences (cell 47).** The notebook prints the negative Cz row under "claim: above 0 everywhere" without comment. A plain "reproduced" would be wrong.

4. **[does not affect a conclusion] Field and Campus assignment in the corrected set is inferred (cells 8, 10; `true_labels`).**
   - It assumes cyclic orders, while the paper says only that order was randomized. participants.tsv supports the assumption: I found only sub-44's Count order outside the three cycles. The notebook states this but does not print it.
   - The accelerometer check contradicts sub-25 and sub-41 in Count (−0.12, −0.66), yet both are kept. The "both tasks" exclusion rule is the author's own.
   - The leave-one-participant-out test has no leakage.

5. **[does not affect a conclusion] Paper values are not shown beside the results (cell 49).** Two criteria ask for Tables 1 and 2 beside the paper's. `paper1` is defined but never used, and random-effect variances are not printed. I compared the tables by hand: they agree to rounding, with the largest gap 36.38 against 36.39.

6. **[does not affect a conclusion] Very small p-values rest on trial-level variation (cells 55–75).** The MMN model has no by-participant stimulus slope, so its stimulus contrasts are anticonservative. This is the paper's model. The per-participant counts are a useful counterweight, for example 19 of 36 for the P3 counting effect in Field and in Campus.

7. **[does not affect a conclusion] Degrees of freedom differ from the paper's software.** The notebook uses normal p-values for coefficients and residual df for count contrasts, where the paper uses Satterthwaite and emmeans defaults. This probably explains 0.0044 against the printed 0.005.

**Checks that passed**
- **Authors' scripts:** the ratio outlier rule, exclusion of sub-40 and sub-41, model formulas, 12-cell Tukey family, two-contrast Šidák family for the MMN, gait participants and gait steps all match what the notebook says.
- **Synthetic tests:**
  - The summed-data mixed model equals the row-level fit (differences below 1e-6). It is close to statsmodels, whose optimizer gave a convergence warning (standard errors within 0.0012).
  - Tukey, Šidák, trial weighting, relabelling, log alignment and the 4 Hz filter behave correctly.
  - Step-time mean is recovered (558.8 ms). Variance came out at 433 against a true 398 in noisy data.
- **Archive:** 36 window files and 36 average files. Versions 1.1.0 and 1.1.1 differ only in `CHANGES` and `dataset_description.json`.
- **Claims file:** I found no misreading of the paper. Its frontal and centro-parietal sets and numerical rules for Figure 3 are declared as the registry's own.

## C. What I could not check

- **docs/protocol.md and docs/archives/** are not in the directory, so I worked from your instructions and the claims file. I do not know the protocol's rule for readings that disagree, which matters for fig3-walking-task-differences.
- **Scope of access:** besides the file list, I opened `participants.tsv`, `README`, `CHANGES` and six small text files under `code/`, to check cited passages. I opened no EEG, log or derivative files.
- **Upstream preprocessing** (ASR, ICA, epoch rejection) was not recomputed. The notebook starts from the deposited derivatives, as the claims file allows. Window means were checked against epochs for sub-43 only; the same check for all 36 would close this.
- **Cause of the late responses in sub-01 to sub-04.** The notebook shows the lag but not its source. Marker-to-audio timing, or their results with the −200 ms shift removed, would help.
- **Optimizer convergence.** `start_gap` is computed in `LMM` but never printed. Agreement with the published tables covers the deposited fits, but not the corrected and unaffected ones. Printing it for every model would settle this.
- **Figure 3 topographies.** The notebook draws no scalp maps, so I judged those claims from electrode-set means and the largest electrodes only. Printing the 31-channel window means per condition would allow a fuller check.
