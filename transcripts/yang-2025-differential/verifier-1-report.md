# Verification report, round 1: yang-2025-differential (ds005385 v1.0.3)

## A. Outcomes

My outcomes are 15 reproduced, 3 partially reproduced, 20 not reproduced and 0 blocked, over 38 claims. "All readings" means every reading of the open details run in the notebook. z and p values are under the adopted readings unless stated, and post hoc p values are Bonferroni-corrected.

| Claim | Outcome | Reason |
|---|---|---|
| table1-low-alpha-task | not_reproduced | Task z = +8.50, +10.49, +8.14 (cell 19). Power rises after the task in all 24 readings, the opposite of the claim. |
| table1-low-alpha-age | partially_reproduced | Only the middle region is significant (z = -2.49, p = 0.013). Frontal p = 0.063 and occipital p = 0.091. Partial in all 24 readings (cell 21). |
| table1-low-alpha-interaction | not_reproduced | z = -0.75, -1.93, -0.52 (cell 23). No positive interaction in any reading. |
| table1-high-alpha-age | reproduced | z = -6.93, -6.36, -7.04, and in all 24 readings (cell 25). |
| table1-high-alpha-no-task-effect | reproduced | p = 0.50, 0.88, 0.19 under the deciding treatment coding, in all 6 readings (cell 27). Under sum coding, a non-deciding variant, the occipital task effect is significant (p = 0.0087). |
| table1-high-alpha-interaction-occipital | not_reproduced | Occipital z = -0.71. Where a reading gives significance, the sign is negative (cell 29). |
| table1-offset-age | reproduced | z = -11.5, -10.9, -12.6, all readings (cell 31). |
| table1-offset-task-frontal | not_reproduced | Frontal is significant but negative (z = -3.37), all readings (cell 33). |
| table1-offset-no-interaction | reproduced | p = 0.30, 0.089, 0.32, and under both discard readings (cell 35). |
| table1-exponent-age | reproduced | z near -10 in every region, all readings (cell 37). |
| table1-exponent-task | not_reproduced | z = -4.16, -2.32, -1.89. The exponent falls after the task (cell 39). |
| table1-exponent-interaction | not_reproduced | Significant in all regions but negative (z = -2.49, -3.48, -3.18) (cell 41). |
| discussion-exponent-older-steepen-less | reproduced, by the letter of the criterion | The interaction is significant and the older group's mean change is the smaller signed value in all regions (e.g. frontal -0.101 against -0.050, cell 43). Neither group steepens, so the substance is not supported. See B1. |
| fig3a-low-alpha-no-age-difference | not_reproduced | Middle region, post-task, p = 0.014. At least one difference is significant in all 6 readings (cell 45). |
| fig3a-low-alpha-younger-decrease | not_reproduced | All three changes are increases (+0.10 to +0.11), all 24 readings (cell 47). |
| fig3a-low-alpha-older-occipital-decrease | not_reproduced | The occipital change is an increase (+0.092, p = 0.19) (cell 49). |
| fig3b-high-alpha-age | reproduced | All six comparisons are lower in older adults, largest p about 1e-7 (cell 51). |
| fig3b-high-alpha-younger-no-change | reproduced | Corrected p = 1 in all regions, all 6 readings (cell 53). |
| fig3b-high-alpha-older-middle-change | not_reproduced | Middle difference about 0, p = 1, all 24 readings (cell 55). |
| fig3c-offset-age | reproduced | Six of six, all readings (cell 57). |
| fig3c-offset-younger-no-change | reproduced | Smallest p = 0.11 under the deciding test, both readings (cell 59). The paired variant finds a frontal decrease (p = 0.0015). |
| fig3c-offset-older-change | partially_reproduced | Frontal decrease p = 0.0076, middle p = 0.084, occipital not significant (cell 61). The direction is a decrease, as in the text and against Figure 3c. Partial in 7 of 8 readings, reproduced in 1. |
| fig3d-exponent-age | reproduced | Six of six, all readings (cell 63). |
| fig3d-exponent-task | not_reproduced | All six changes are decreases, four of them significant (cell 65). |
| fig4b-low-alpha-wpli-younger-decrease | not_reproduced | 0 pairs lower, 1 higher. No pair is lower in any reading (cell 69). |
| fig4c-low-alpha-wpli-older-mixed | partially_reproduced (rests on assumptions) | 0 pairs lower, 3 higher (cell 71). Not reproduced in 4 of 16 readings (rank-sum with "pieces") and without ICA removal. |
| fig4e-high-alpha-wpli-younger-decrease | not_reproduced | 0 significant pairs under the adopted readings, and none lower in any (cell 73). |
| fig4f-high-alpha-wpli-older-decrease | not_reproduced | 0 significant pairs under the adopted readings. The paired readings are mostly increases (cell 75). |
| fig4g-high-alpha-wpli-age-pre | reproduced | 965 pairs lower in older adults, 0 higher, all readings (cell 77). |
| fig4-high-alpha-wpli-no-age-post | not_reproduced | 1571 pairs lower. At least 236 in every reading (cell 79). |
| table2-low-alpha-efficiency | not_reproduced | 0 of 6 terms have the right sign and significance. Task is positive (cell 82). |
| table2-high-alpha-efficiency | not_reproduced | 2 of 6 terms (the two age terms), below the three needed for partial, all 32 readings (cell 84). |
| fig5a-low-alpha-efficiency-no-age-difference | reproduced | Corrected p = 1 for all four comparisons, all 16 readings (cell 86). |
| fig5a-low-alpha-efficiency-younger-decline | not_reproduced | Both changes are small increases, all 64 readings (cell 88). |
| fig5a-low-alpha-efficiency-older-no-change | reproduced (rests on an assumption) | p = 0.13 and 0.17 with the proportional threshold (cell 90). 6 of 8 absolute-threshold readings show a significant increase. |
| fig5b-high-alpha-efficiency-age-baseline | reproduced | Older lower for Eglob and Eloc, p about 1e-10, all 32 readings (cell 92). |
| fig5b-high-alpha-efficiency-younger-decline | not_reproduced | Changes of +0.001 and +0.004, p = 1 (cell 94). |
| fig5b-high-alpha-efficiency-older-change | not_reproduced | p = 1 for both, all 64 readings (cell 96). |

**Blocked claims:** the notebook treats none as blocked. I queried the archive. Snapshot 1.0.3 has 17,543 files, and 203 and 230 participants in the two age groups. By file identifier, the four snapshots differ only in `README.md`, `CHANGES` and `dataset_description.json`, as cell 0 says.

## B. Problems

1. **[affects a conclusion]** `less_steepening` (cells 16, 43) and the claims file. The criterion asks only for a smaller mean post-minus-pre change in older adults. It is met here because their exponent *falls* more, while the claim is about a smaller *increase*. "Reproduced" therefore needs this caveat beside it. The gap is in the claims file, which did not foresee a negative task effect.

2. **[affects a conclusion]** Cells 14, 71. fig4c is partial only under assumed choices: 6 s segments (when the rank-sum test is used) and automatic ICA removal. It rests on 3 of 2016 pairs, all increases, so "mixed" directions are not seen in any reading. It should be marked as assumed.

3. **[affects a conclusion]** Cells 14, 90. fig5a-older-no-change depends on reading the threshold as a proportion of edges. That choice is defensible. However, the claims file's check notes say the cited thresholding paper supports it less than implied, because it is cited for the metrics. Cell 14 still uses that citation as support. The outcome should be marked as assumed.

4. **[does not affect a conclusion, as far as the outputs show]** Cells 4, 12. `participants.tsv` has a column `late_ses1`, described as "there are late trigger in datasets; datasets are probable not continuous".
   - It is non-zero for 69 of the 433 participants (31 younger, 38 older).
   - The notebook and helper never mention it. They handle only the 14 recordings, from 13 participants, with a `boundary` event.
   - All 13 of those participants are flagged, which leaves 56 flagged participants unexamined.
   - Undetected breaks would affect filtering, Welch windows and wPLI. The large age and low-alpha task effects are unlikely to turn on this. The near-threshold ones could (fig3a middle post p = 0.014, fig4c).

5. **[does not affect a conclusion, as far as the outputs show]** Cell 6. The 60 s clean-data limit is an assumption. It drops 15 participants, leaving 196 and 222 against the paper's 198 and 227. Other limits are shown only as participant counts, never as outcomes. Claims near threshold could move: low-alpha age in the middle region, fig3a middle post, and fig3c older middle (p = 0.084).

6. **[does not affect a conclusion]** `remove_components`. ICLabel is applied to FCz-referenced data filtered at 0.5 to 45 Hz. It was developed for average-referenced data with a wider band (1 to 100 Hz), and the library's warnings are suppressed. The notebook does not state this departure. The ICA is also fitted on every third sample, about 15,000 samples for 64 channels, which is few. Cell 4 shows a median of 0 muscle components removed, so muscle activity may remain. Running without ICA changes only fig4c (problem 2).

7. **[does not affect a conclusion]** `spectral`, cell 15. The helper computes the FOOOF fit quality (`r2`) and silently leaves failed fits as NaN, which `nanmean` then skips. The notebook reports neither the fit quality nor the number of failures.

8. **[does not affect a conclusion]** `beta_glmm`. The final gradient is returned but never printed or checked, so convergence of the models is not shown.

9. **[does not affect a conclusion]** Cell 13, `measures`. Five of the paper's electrodes are not in the files (AFz, Fpz, Iz, P9, P10), which is stated. The wPLI network uses the 64 recorded electrodes and leaves out FCz, although FCz is in the paper's montage and is restored for the spectra. This is said only in code comments, not as an assumption.

10. **[does not affect a conclusion]** Cells 8, 9, 98. The pre/post exchange is useful and properly labelled as not deciding.
    - Exchanging the labels moves the task-term correlation with Table 1 from -0.96 to +0.96, and the same-sign count from 3 to 9 of 12.
    - This suggests a label reversal somewhere, but does not show whose. The electrode-offset drift supports the files' labels and is not proof, as cell 9 says.
    - Exchange does not rescue the connectivity and efficiency claims as a group: only fig4b changes, and on a single pair.

**Claims file against the paper:** I found no misreading in the text I could check. The problem-1 criterion is a gap, not a misreading.

**Checks that passed on synthetic data:**
- Global efficiency and both local versions match bctpy.
- wPLI matches an independent calculation.
- The spectrum matches scipy's Welch to 0.0003 log units.
- The beta GLMM recovers known effects. Its interaction test rejects 3% of 60 null simulations, and Laplace agrees with 15-point quadrature to about 0.02 in z.
- Filter edges, design coding, region sizes and the rank-sum and edge-test signs are correct.

There is no train/test split, so leakage does not apply. The claims state no chance level.

## C. What I could not check

- **The real-data run.** I did not download recordings or re-run the notebook, so the EDF reader, ICA and ICLabel results are checked by reading and by cell 4's ranges only. A before/after trace and component maps for a few recordings would help.
- **Recording continuity.** A table of `late_ses1` against detected breaks, and the outcomes without the 69 flagged participants, would settle problem 4.
- **Sensitivity to the exclusion limit.** The outcome table repeated at 30, 90 and 120 s would settle problem 5.
- **Fit quality and convergence.** R² per region, group and time, the count of failed fits, and the largest GLMM gradient would settle problems 7 and 8.
- **glmmTMB itself.** R was not available to me. One model of each kind fitted in glmmTMB on exported values would confirm the custom fit directly.
- **The paper's figures.** Only the text is supplied, so I could not check the claims file's readings of Figures 1 to 5, including the wPLI range of 0.26 to 0.43 used to support 6 s segments. In cell 67, 6 s low-alpha wPLI is 0.41 to 0.44, at or just above the top of that range. "Pieces" gives 0.21 to 0.33 across both bands, partly below it.
- **The true order of pre and post.** The archive holds only recording years. Acquisition times from the original BrainVision headers would be needed.
