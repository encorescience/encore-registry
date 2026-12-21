**A. Outcomes** (11 claims in `dent-2021.yaml`; none is blocked)

The main analysis uses the 26 subjects with all 12 trials, so the degrees of freedom are (2,50) and (3,75). The claims file asks for 28 subjects, but the data force this: S19 has no ECR file and S7/WL1 holds only 1.5 s (cells 4 and 9). "28 filled" is the notebook's variant that fills those two cells.

| Claim | My outcome | Reason |
|---|---|---|
| visual-ap-rms | partially_reproduced | The visual effect is significant and translation (W) is above both other conditions under both post hoc readings. But F = 21.15 (reading a) and 11.74 (b) against 42.55 ± 4.26 (cell 17), and the 28-subject variant (25.1 / 14.1) is also outside tolerance. |
| visual-ap-velocity | partially_reproduced | F = 37.48 against 89.26 ± 8.93 (41.12 with 28 subjects). p < 1e-4 and W is above both under every post hoc (cell 19). |
| visual-ml-velocity | partially_reproduced | F = 3.20 against 3.91 ± 0.39, p = 0.049, W highest. W vs EC holds, but W vs WO does not (p_bonf 0.82 / 0.57, cell 21). The significance is marginal. |
| visual-ap-coherence | partially_reproduced | Significant under all four readings with W highest and both post hoc comparisons holding. F = 72–143 against 59.35 ± 5.94, so no reading is within tolerance (cell 23). Reference reading (b) could not be run: the archive's SHA256SUMS lists only the 335 CSVs, README, LICENSE and S19/ECRNOTCOLLECTED.txt, with no stimulus channel. |
| music-ap-rms | partially_reproduced | F = 7.55 / 6.73 against 5.08 ± 0.51. Significant, and 0.1 Hz music (L1) has the highest mean (cell 25). L1 vs no music is not significant under post hoc (a) (0.069 / 0.127). |
| music-ap-velocity | partially_reproduced | F = 8.10 against 5.64 ± 0.56, p = 1e-4, L1 highest (cell 27). |
| music-ml-velocity | partially_reproduced | F = 4.23 against 2.79 ± 0.28, p = 0.008, L1 highest (cell 29). This is fragile: with 28 subjects F = 2.46, p = 0.068, which would make it not reproduced. |
| no-other-ml-or-area-effects | not_reproduced | ML coherence at 0.1 Hz has a significant visual effect under all 4 readings and in both subject sets (F 8.5–20.6, p ≤ 7e-4; cell 31). The other 12 tests are non-significant, apart from one music effect under the defective reading (i, no mean removal). |
| no-matching-enhancement | not_reproduced (borderline) | The decisive interaction for AP velocity is F(6,150) = 2.16, p = 0.0499. Under translation the L1 mean (1.76) is above R (1.50) and L2 (1.32), which the criterion counts as a contradiction (cell 33). The result is fragile: with 28 subjects p = 0.0555, and within translation L1 vs R is not significant (p_bonf 0.26 / 0.21). The RMS interactions are not significant. |
| music-025-no-effect | reproduced | Every L2 vs N and L2 vs R comparison has p_bonf = 1.0 for both RMS readings and velocity, under both post hoc readings, with differences of 0.04 or less (cell 35). The 28-subject variant agrees. |
| music-no-coherence-effect | partially_reproduced | At 0.25 Hz, no reading is significant. At 0.1 Hz the outcome depends on the estimator. Estimator (i) is significant (p = 0.024 with mean removed, 0.001 without) with L1 above R and N, though with mean removed L1 exceeds R by only 0.003. Estimator (ii) is not significant (p = 0.32) (cell 37). The criterion has no rule for readings that disagree, and the notebook's chosen reading is defective (problem 1). |

**B. Problems**

1. [affects a conclusion] `sway.coherence_at` with estimator (i) and no mean removal measures COP offset, not sway coherence. In my synthetic test, the same sinusoid plus noise gave coherence 0.94 at offset 0, 0.74 at offset 1 and 0.08 at offset 5. Real per-trial AP means span −11.6 to 9.6 cm (cell 4), while the 0.1 Hz amplitude is about 0.1–0.5 cm. Cell 36 nonetheless makes this reading decisive for music-no-coherence-effect, citing the Matlab default. It also supplies one of the two contradictions in no-matching-enhancement (cell 33) and the only ML music hit in cell 31. It should not be decisive.
2. [affects a conclusion] Cell 33 judges "0.1 Hz music raising sway above both" from translation cell means only. The within-translation post hoc does not support L1 > R for AP velocity (p_bonf 0.26 / 0.21). Together with p = 0.0499 (0.0555 with 28 subjects), the not_reproduced outcome hangs on how the criterion's wording is read. The notebook should state this.
3. [affects a conclusion] Using 26 subjects rather than the 28 the claims file names is unavoidable, but music-ml-velocity flips between subject sets (p = 0.008 vs 0.068), and the visual-ml-velocity result sits at p ≈ 0.049 in both. Those outcomes are fragile to the subject set. The 28-subject variant also keeps S19/WR, which shows no 0.1 Hz response (amplitude 0.058 against ≥ 0.113 for every other subject; cell 10) and may be mislabelled. Using it to impute S19's missing cell is also questionable.
4. [does not affect a conclusion] For a 60 000-sample trial, estimator (i) reads the bin at 0.122 Hz, not 0.1 Hz (nfft 16384). scipy's Hamming window is periodic, whereas Matlab's `hamming` is symmetric. Both are minor.
5. [does not affect a conclusion] The two `sway_area` readings differ only by a constant factor, so their ANOVAs are identical. This is not a real sensitivity check.
6. [does not affect a conclusion] There are large ML outliers: S10/WOL1 has a sway area of 129 cm² and an ML range of 17.8 cm (cell 4). These look like steps or weight shifts. They are included without comment; they inflate the error terms in the ML and area absence tests.
7. Checked and correct:
   - `rm_anova` matches statsmodels' AnovaRM (cell 13).
   - `posthoc` reading (b) reproduces the hand-computed t with the subject × factor MSE in my synthetic test.
   - `avg_velocity`, `rms_intervals`, the units (m to cm, CoPy = Mx/Fz) and the parsing of the condition labels (S26/ecr.csv, the NOTCOLLECTED file) are correct.
   - The 1.5 s file S7/WL1 is excluded through `ok`.
   - There is no train/test structure, so leakage does not arise.

**C. What I could not check**

- Whether F falls short for the visual effects and runs high for the music effects because of the data, the filter direction or the velocity definition. A run with single-pass filtering and with unfiltered velocity would show this.
- Robustness to outliers and the S19/WR label. An ANOVA table with S10 excluded, and one swapping S19's W/WO labels, would show this.
- The within-translation post hoc table for estimator (i) with mean removed, and a reading-by-reading tally of the outcome for music-no-coherence-effect.
- The paper gives no chance level for coherence, so I could not compare one. The notebook's non-translation medians (about 0.17–0.25) are consistent with the null for 5–8 segments, but the notebook never states a chance level. A null distribution from shuffling the reference phase would have let me check this.
- The "attempt record" that cell 36 refers to was not available to me.
