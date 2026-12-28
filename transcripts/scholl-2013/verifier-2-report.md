**Verifier report, round 2: scholl-2013-01 (Scholl et al. 2013, CRCNS lgn-1)**

The claims file has 26 claims, and the attempt record has 26 outcomes: 9 tested and 17 blocked (15 data_missing, 3 metadata_insufficient). Cell numbers below are 0-based indices in the re-executed notebook.

### 1. Outcomes

| Claim | Agree? | Notes |
|---|---|---|
| lgn-osi-population, reproduced | Yes | Cell 18, rows 9, 13 and 15, and cell 59: mean, SD and median hold with and without the ANOVA. The count (52, tolerance 0) is judged only under reading (a). Under reading (b) the claims file does not judge it, so "reproduced" follows the criterion. No assumption is needed. |
| lgn-sine-square-same / -paired, blocked | Yes | Cells 5 and 22. The README has no waveform field, and no field or group of fields splits the cells 48/24. |
| lgn-tuned-fraction, reproduced, assumed | Yes | Cell 25, rows 16–23, and cell 59: the count fails with any ANOVA (22 of 53, 24 of 60). The assumption that all 72 cells were analysed is stated, and it is reasonable: the paper's "42% of all" is 30/72, and its median is given with n = 72. |
| lgn-horizontal-overrepresentation, reproduced, assumed | Yes (changed from my round-1 "partial") | The claims file's criterion explicitly lets the outcome rest on a stated convention when the data do not settle it. Convention (a) is stated, and the descriptor, the README and Figure 2's axis all say "orientation". The assumption is reasonable but weakly supported, since the 0–330 range fits a drift direction equally well (cell 28). |
| lgn-tuning-width, reproduced | Yes, by the criterion's "one reading" rule | It is fragile. Cell 31, row 18 is 1 of 24 readings, and the leading reading fails (row 8, SD 16.39). With the ANOVA, 2 of 24 match. |
| lgn-direction-selectivity, not_reproduced | Yes | Cell 35: the SD is never within tolerance. Cell 37: reading (iii) calls 1.000 of tuned cells significant under the null. |
| fig2 / fig3-example-cells, blocked | Yes | Cell 40. |
| lgn-rf-orientation-match and the 13 V1/cat claims, blocked | Yes | Cells 61–62. |
| muscimol-lgn-osi, partially_reproduced | Yes | Cell 43: values hold in 7 of 8 rows and the test is not significant. The count is 20 or 18, never 19. |
| peak-rate-not-related-to-osi, partially_reproduced, assumed | Yes | Cell 47. The assumption is stated, but the label does not depend on it: with the ANOVA the LGN part holds, but V1 is blocked, so the outcome is still "partial". |
| osi-ci-larger-for-selective, partially_reproduced | Yes, on the label | The label is right because the V1 part is blocked. The stated reason is partly unsupported; see item 2a. |

Claims-file misreading, still standing from round 1: the claims file reads lgn-osi-population's "n = 53" as the cells without muscimol (72 − 19). The claims file's own ANOVA keeps exactly 53 cells, and those 53 match all three values (cell 18, row 5). The attempt reports this and refers it to a reader without changing the claim, which is correct.

### 2. Sentences the numbers do not support

**a. The osi-ci conclusion.**
- Cell 54: "a slope of the paper's size holds only where impossible OSI values drive it".
- Cell 64 (Summary): "a slope of the paper's size only where OSI falls outside 0 to 1".
- Attempt-record deviation: "OSI values outside 0 to 1 drive it and it is unstable across seeds".

These are not supported, for two reasons:
- Cell 51, row 14 is a match with every OSI inside 0 to 1: reading (c), ANOVA on, S=pre, N=clip, slope 1.912. It is at the edge of the tolerance and falls to 1.875 at one seed (cell 52).
- The stable match (ANOVA on, S=pre, N=keep, 5.40–6.04 over five seeds, SD about 2.5–3.0, cell 52) is not unstable. No cell shows that neuron 11 drives it, because no slope with neuron 11 left out is printed.

**b. Neuron 11.** Cell 20 and the lgn-osi-population notes say: "its blank rate, 3.918 spk/s, is above its responses". Cell 11 shows its largest spontaneous-subtracted response is +2.812, so the blank rate is above most of its responses, not all of them.

**c. Muscimol summary.** Cell 64 says: "muscimol-lgn-osi | … values and test match". Under the leading reading the mean is 0.1976, which fails (cell 43, row 1; cell 59). The values match in 3 of the 4 readings without the ANOVA.

**d. Duplicate check.** The README and Summary say "no two files share spike trains". Cell 7 compares only the 135 pairs of files with the same array shape, out of 2556 pairs. A neuron deposited twice with different trial counts would not be detected.

All other sentences in the "**Result:" cells (20, 23, 26, 29, 33, 38, 41, 45, 49, 57, 60), the Summary, the README and the outcome notes match the printed outputs. That includes the 38–60 ANOVA pass range, the 14-of-24 and 1-of-24 tuning-width counts, the DSI ranges, the seed ranges, the Spearman ranges, and the 15 data_missing claims out of 26.

The attempt record states my round-1 reasons faithfully. Problems 1–8 and the section-C items are each attached to the right claim.

### 3. Round-1 points

**Resolved:**
- 1, selection consistency: cells 58–60, and the conflict is stated.
- 4, ANOVA variants: cell 14 runs ten readings, keeping 38 to 60 cells.
- 6, reading (iii) bias: cell 37 null check, and the outcome changed.
- 7, undefined resamples: cell 53.
- 8, weak slope test: now stated in the conclusion.
- 10, stimulus parameters: now finding 4.
- Section C: the README is printed and the cross-table is shown (cell 5); the ANOVA counts and the one-selection table were added.

**Addressed but still bearing on a conclusion:**
- 2, the meaning of n = 53: referred to a reader. It decides the count in lgn-osi-population and muscimol-lgn-osi.
- 3, 20 versus 19 muscimol cells: cannot be resolved from the files. It decides the muscimol count.
- 5, choosing among readings: a leading reading is now named. lgn-tuning-width still rests on 1 of 24 non-leading readings, and the osi-ci reasoning needs the correction in item 2a.

### 4. Critical findings

No finding in the attempt record is rated `critical`. The muscimol-count discrepancy (finding 3, minor) is visible only against the paper and cannot be shown to be a mislabel, so minor is acceptable.
