## A. Outcomes

I counted 28 claims in the claims file; the notebook tests 18 and blocks 10.

| Claim | My outcome | Reason |
|---|---|---|
| clustering-four-groups | reproduced (with a deviation) | Raw values give 14/15/18/15 (cell 21), all within tolerance of 14/15/17/16, and 61 of 62 match the dataset's labels. CAS, the fifth input, is missing. Cell 21 bounds its effect at 900, against smallest margins of 3227 and 4198, so it could not move a subject under raw scaling. The z-score reading fails (15 non-obese low), but one reading is enough. |
| fig3a-cas-weight, fig3a-cas-skill | blocked (data_missing) | There is no CAS score in the archive. |
| table2-age-ses-no-difference | blocked (data_missing) | There is no SES. The age half, in whole years, shows no effect (all p ≥ 0.29, cell 26). |
| table2-bmi | blocked (data_missing) | There is no BMI percentile. The BMI half holds: F = 144.93 against 144.88, interaction p = 0.60, all four means within tolerance (cell 26). |
| table2-sex-no-difference | reproduced | p = 0.906 and 0.297. The counts equal Table 2 (cell 24). |
| accuracy-no-differences | reproduced | No effect has p < 0.05 under either scoring. The margin is thin for skill under the primary scoring: p = 0.0525 and 0.056 (cell 29). |
| rt-no-weight-difference | reproduced | Weight p = 0.22 and 0.14, interactions p ≥ 0.87. The variant agrees (cell 31). |
| rt-skill-addition | reproduced | F = 98.05 against 98.02, and the four means are within 0.1 ms (cell 33). The effect is partly built in, as RT is a clustering input. |
| rt-skill-subtraction | reproduced | F = 107.71 against 108.24, and all means are within tolerance. Obese low is 845.9 against 864.0 ms; the other three match closely (cell 35). The same circularity applies. |
| table4-tm-weight, table4-wrat-weight, table4-wrat-skill, table4-other-tests-no-difference | blocked (data_missing) | There are no psychometric scores in the archive. |
| accepted-segments | partially_reproduced | The t-tests hold everywhere (p ≥ 0.55). No reading shown has both means in range: all accepted gives 59.2 (in) and 57.8 (out), correct only gives 42.7 and 40.2 (both out) (cell 37). This rests on the automatic rule; see B1 and B2. |
| erp-components-present | not_reproduced | All six averages have the wrong sign in the main analysis: P150 −1.39/−1.39, P300 −0.83/−0.54, N400 +1.25/+1.01 (cell 39). The same holds with all 62. Only "no rejection" with 62 gives a barely positive P300 (0.02/0.03). |
| erp-addition-no-differences | reproduced | 0 of 72 tests survive FDR in the main analysis, with 58 or 62 subjects; one has uncorrected p < 0.05 (cell 43). Some no-ICA, no-rejection and whole-segment variants give 1 or 2 corrected hits by region, and none over the whole condition. |
| p150-subtraction-no-differences | reproduced | 0 of 12 tests have p < 0.05, even uncorrected, with 58 or 62 subjects (cell 45). Only "no rejection" gives a corrected hit. |
| fig4a-p300-latency | not_reproduced | 225.4 against 225.3 ms, p = 0.95. No reading or variant has weight p < 0.18 (cell 47). |
| fig4b-n400-latency-right-central | not_reproduced | 383.0 against 379.7 ms, p = 0.76. The smallest p in any variant is 0.056 (cell 49). |
| fig4b-n400-latency-central | not_reproduced | 360.0 against 369.0 ms, p = 0.40. The claimed direction reaches p = 0.027 to 0.047 only under W2 without artifact rejection, which departs from the shared ERP method (cell 51). |
| fig5a-n400-amplitude-left-parietal | not_reproduced | Interaction p = 0.60, low-skill difference 0.49 µV (p = 0.61), and the means are positive (cell 54). |
| fig5b-n400-amplitude-centroparietal | not_reproduced | Interaction p = 0.065, low-skill difference 1.98 µV (p = 0.12), and the means are positive. The pattern has the claimed direction but is not significant in any variant (cell 56). |
| source-low-skill-no-differences | reproduced | Under the primary untransformed reading the smallest corrected p is 0.105 over five seeds (cell 62). This is fragile: log-transformed addition P150 gives p = 0.024 at one voxel. |
| source-p300-left-spl | not_reproduced | The extreme t is −2.93 to −4.40, in left lateral orbitofrontal cortex, p ≥ 0.42. The left SPL/BA 5 minimum has p = 1.0 (cell 64). No ICA gives p = 0.028, but in lateral occipital cortex. |
| fig7a-bmi-tm-correlation | blocked (data_missing) | There are no TM scores. |
| fig7b-bmi-n400-correlation | not_reproduced | R = 0.29, p = 0.14 (n = 27); with all 62 subjects, R = 0.22, p = 0.23. R = 0.40, p = 0.036 appears only without rejection, W1, 58 subjects (cell 58). |
| fig7c-tm-n400-correlation | blocked (data_missing) | There are no TM scores. |

**Archive check.** I queried the OpenNeuro API. Snapshot 1.0.0 is the only one and has 442 files. Outside the recordings it holds only the README, CHANGES, dataset description, `.gitattributes`, participants files and stimuli. `participants.tsv` has Age, Gender, BMI, WS and Performance only. The ten blocks are justified. Only the BMI and age halves are directly testable, and the notebook shows both.

## B. Problems

1. **[affects a conclusion: accepted-segments]** `_process`, `interpolate_segments`. The rule that repairs up to nine channels per segment is the author's own.
   - The paper drops any segment with a channel above 100 µV, and its limit of ten interpolated channels is per recording.
   - The helper docstring says the rule was set on the number of segments kept in four subjects. That is the quantity this claim tests, so the counts are not independent evidence.
   - The rule as printed keeps only 22.0/20.2 correct segments.
   - The assumption is disclosed, and the printed rule is run for the ERP claims.

2. **[affects a conclusion: accepted-segments]** Cell 37 omits the "after baseline" variant and the count before keeping correct trials under the printed rule.
   - Cell 6 gives 48.3/45.5 for "after baseline", correct only, all 62 subjects. Addition misses the 48.6 limit by 0.3.
   - For the 58 kept subjects both means could fall in range, which would satisfy the criterion. No t-test is shown for this variant.
   - The paper's text puts baseline correction after rejection, so I do not count this as a main reading. It shows how close the outcome is.

3. **[does not affect a conclusion, as far as the outputs show]** Exclusion of the two-operator cells (helper docstring, cells 0 and 14).
   - The Table 3 RT match supports it strongly for behaviour.
   - The paper also says each child had 120 additions and 120 subtractions. For 40 children that is true only if `Op++` and `Op+-` are included.
   - That reading was not run for the ERPs or segment counts, and the notebook does not say so.

4. **[does not affect a conclusion]** Task version is confounded with group (cells 13 and 14).
   - 9 of 14 obese low-skill children had the one-operator version, against 3 of 16 non-obese high-skill children.
   - The versions differ in accuracy and in trials per condition. The notebook reports this but runs no ERP check by version. It limits what any group result, positive or null, means.

5. **[does not affect a conclusion]** The ERP does not resemble the paper's, and the notebook does not explore why.
   - The frontal maximum is at 222 ms, against the paper's mean P300 latencies of 286 to 315 ms. The frontal minimum is at 138 ms, inside the P150 window (cell 39).
   - A fixed timing offset or different preprocessing in the original is possible. The occipital P1 at 100 to 150 ms supports the notebook's clock.
   - The null results therefore concern the printed windows, not necessarily the same deflections.

6. **[does not affect a conclusion]** Main analysis on 58 subjects. This follows the 40% rule but conflicts with F(1,58). All 62 are run beside it and every outcome is the same. The rejected four depend on the rule in item 1, and three of them are low-skill obese or borderline cases.

7. **[does not affect a conclusion]** `bad_channels` caps the list at nine. Cell 6 shows up to 12 channels over the limit in a recording. The paper included only EEG with fewer than ten interpolated channels, but such a recording is kept with its remaining bad channels.

8. **[does not affect a conclusion]** The zero-variance check in `_process` runs after average referencing and interpolation. A dead channel then carries the negative of the average. In my synthetic test it had non-zero variance, so the check cannot catch it.

9. **[does not affect a conclusion]** ICLabel removes about 24 of 64 components per recording, 18.6 of them neither eye nor heart (cell 6). This is aggressive but disclosed, and the eye-and-heart variant agrees.

10. **[does not affect a conclusion]** The W2 width, half the printed range, is an assumption and is stated as one. No other width was tried.

11. **[does not affect a conclusion]** Source model: 2648 voxels on fsaverage instead of 6239 in LORETA-KEY, with an assumed SNR of 3. This is disclosed, and SNR 1 and 10 were tried for the P300 claim. The low-skill claim was not run with every-frame testing or other SNRs. The claims file makes the window mean primary, so the outcome stands.

12. **[does not affect a conclusion]** BMI percentile could be approximated from BMI, sex and whole-year age with public growth charts. The notebook does not mention this. Rounded age makes it inexact, so the block is still reasonable.

**Code checks that passed, on synthetic data:**
- `anova` equals statsmodels type III and type II.
- `tukey_weight` equals SciPy's t-test and Tukey HSD.
- `measures` recovers known peaks.
- `max_t` equals SciPy's t, with a family-wise error of 0.06 in 200 null runs.
- `sloreta` localizes noiseless sources.

I found no hard-coded results and no train/test leakage; no prediction is made.

**Claims file.** I found no misreading of the paper. Its notes on the reversed central N400 means, the impossible 1.86 and the uncorrected printed p-values are correct. I recomputed the five ERP p-values from their F values and they agree.

## C. What I could not check

- **Event decoding, filtering, ICA and epoching on real data.** I did not download recordings. Example raw epochs and before/after ICA traces for one or two subjects would help.
- **Whether "after baseline" meets the accepted-segments criterion.** Add its means and t-tests for 58 and 62 subjects to cell 37, plus the printed rule's count before keeping correct trials.
- **Whether including two-operator trials changes the ERP results.** Add the component means and the ANOVAs of the positive claims with cells 1+3 and 2+4.
- **Whether a latency offset explains the missing components.** Add component means and group tests with windows centred on the observed peaks, not bounded by the printed ranges.
- **Whether task version drives or hides group effects.** Add the key ANOVAs with version as a covariate, or by version.
- **Four subjects with unconfirmed event timing (sub-37, 39, 41, 49).** Add the main tests without them.
- **The paper's figures.** Only its text was supplied, so I could not compare waveforms or polarity.
