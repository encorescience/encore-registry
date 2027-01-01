**Verifier report, round 1: mascalchi-2018**

I read the notebook, `sca2.py`, the claims file, the paper and S1 Appendix. I ran the helper functions on synthetic inputs and queried the OpenNeuro API. I did not re-run the pipeline.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| `baseline-bc-diffusivity-medians` | partially_reproduced | All 3 tests hold under every reading and family (corrected p ≤ 0.0001 in the main reading). 0 of 6 values are within tolerance: SCA2 MD 1.34, AD 1.55, RD 1.24 against 1.11, 1.30, 1.03 (cell 21). |
| `baseline-bc-fa-median` | reproduced | 0.192 against 0.141, corrected p < 0.0001, both values in tolerance under every reading (cell 23). |
| `baseline-bc-mo-median` | reproduced | 0.380 against 0.212, both in tolerance. Corrected p is 0.007, 0.002 and 0.017 for families a, b and c, so the paper's p < 0.001 is not met (cell 25). |
| `baseline-bc-diffusivity-peak-locations` | reproduced, dependent on the M5 reading | All 6 values are in tolerance under every reading except possibly rounding-free checks, which also pass. All tests hold under M5 b and c in all families. Under the claims file's main reading (M5 a) it is reproduced only with family b and partial with a (2/3 tests) and c (1/3) (cell 27). See B1. |
| `baseline-bc-fa-peak-location` | reproduced | 0.152 against 0.121, corrected p ≤ 0.0008. The control value is one bin below the printed 0.18, just inside tolerance (cell 29). |
| `baseline-bc-fa-peak-height` | reproduced | 0.143 against 0.185, corrected p < 0.0001, both in tolerance (cell 31). |
| `baseline-bc-diffusivity-mo-peak-heights` | partially_reproduced | All 4 tests hold everywhere, but only the two MO values are in tolerance (2 of 8). MD controls are 0.100 against 0.14 (cell 33). |
| `baseline-bc-mo-peak-location-same` | reproduced | 0.917 in both groups, uncorrected p = 0.29 in the main reading, never significant after correction (cell 35). |
| `baseline-cerebrum-no-difference` | reproduced | 0 of 15 significant under every reading and family; smallest corrected p is 0.161 across all rows. Five of 15 are below 0.05 uncorrected in the main reading (cell 37). |
| `fig3b-mo-negative-values` | reproduced | SCA2 is higher in 12 of 12 bins below 0, at both visits and under every reading (cell 39). |
| `followup-same-pattern` | reproduced | 14 of 14 in the expected direction under every reading (cell 41). |
| `rate-bc-md-median` | partially_reproduced | The test holds under all deciding readings and families (main corrected p 0.001 to 0.003, so not p < 0.001). The SCA2 rate of 0.025 is outside 0.010 ± 0.014 in the main reading; at most 1 of 2 values is in tolerance (cell 43). See B2. |
| `rate-other-metrics-no-difference` | not_reproduced | The RD median is significant under every deciding reading and family, and the AD median under most (cell 45). See B2. |
| `srm-bc-md-median` | reproduced, dependent on the M5 reading | Reading M5 c gives 1.19 (change) and 1.27 (rate), and M5 b gives 1.24. The main reading gives 1.34 and 1.43, which is not reproduced; M4 b (1.312) passes narrowly (cell 47). See B1 and B3. |
| `rate-clinical-no-correlation` | blocked: data_missing | The snapshot has no triplets, disease duration, IACRS or ICARS. |
| `srm-md-between-clinical-scales` | blocked: data_missing | The snapshot has no IACRS or ICARS scores. |

**Archive check for the blocked claims.** 00003 is the only snapshot, with 257 files. `participants.tsv` has only ID, group, age, gender and the interval between visits. There is no phenotype folder, and the README and file list contain no clinical scores.
- No part of the correlation claim can be tested.
- For the second claim, only the MD half can be computed. Comparing it with the paper's printed 1.0 and 1.3 would not meet the criterion. That comparison would give "between" under M5 c (1.19) but not under the main reading (1.34).

## B. Problems

1. **[affects a conclusion] The outcome depends on the M5 reading, and the notebook departs from the claims file's main one (cells 19, 27, 47).** Cell 27 calls M5 c "the adopted reading", but the claims file makes M5 a the main one. The visible notebook gives no rule for the switch or for when it was made.
   - The switch changes two claims: peak locations and SRM.
   - It is defensible. The claims file says Figure 3b has MD and RD empty at 0, while M5 a puts 2.6% of control voxels there. One patient's MD, AD and RD "peak" also sits at 0, which is an artifact of voxels with no value.
   - It must be stated as a post-hoc choice, applied to every claim, with the M5 a outcomes shown beside it.

2. **[affects a conclusion] The segmentation substitute drives the longitudinal results (`Segmenter`, `region_masks`; cells 10, 21, 43, 45).** The paper edited brainstem and cerebellum by hand. The SynthSeg labels are unedited, and cell 10 shows them enclosing the bright fluid between the folia in patients.
   - With the "without CSF" masks, 5 of 6 diffusivity medians fall in tolerance.
   - With those masks the MD rate test fails in all three families, although both rate values are then in tolerance (0.001 and 0.011).
   - With those masks the "no other rate differs" claim is reproduced in families a and c.
   - The assumption is stated and the variant is shown. Even so, the excess AD and RD rates cannot be read as evidence against the paper, and the MD rate result is not robust. The conclusions must say so.

3. **[affects a conclusion] The SRM match is weak evidence (cell 47).** The patients' median MD rate is about 2.5 times the paper's, so a matching ratio does not mean a matching change. Resampling the nine printed changes gives a rough 95% range of 1.0 to 2.4, and leaving out one patient gives 1.22 to 1.55.

4. **[affects a conclusion] The two visits differ technically (cells 8, 16).** At baseline, 0.7 to 0.9% of region voxels have b0 = 0, against none at follow-up. CSF MD falls in 24 of 25 subjects.
   - Under M5 a those voxels count as zero, which lowers the baseline median and inflates the change. This fits the control rate dropping from 0.004 to 0.002, and the SRM from 1.34 to about 1.2, under M5 b and c.
   - Both groups are affected, so it does not by itself explain the group difference.

5. **[does not affect a conclusion] Sensitivity checks cover only some claims (cells 43, 47).** sub-SCA206 has 11 directions at follow-up, and three controls have the region cut at follow-up. The notebook tests their exclusion for the MD rate (uncorrected p only), and SCA206 for the SRM. It does not test exclusion for the AD and RD rates, which decide `rate-other-metrics-no-difference`.

6. **[does not affect a conclusion] Intervals differ from the paper (cell 14).** SCA2 is 3.40 ± 0.56 years against 3.6 ± 0.7, and the control minimum is 1.64 against 1.9. Three patients share exactly 1372 days. This changes rates per year slightly, not the raw change.

7. **[does not affect a conclusion] The SynthSeg port is not validated (`Segmenter`).** It is a re-implementation with its own cropping and simplified postprocessing, and no comparison with the official tool is shown. Volumes, between-visit correlations and the outlines look plausible.

8. **[does not affect a conclusion] p < 0.001 is not reported explicitly.** M6 asks whether it is also met. The corrected p-values are printed, but no cell says so. It fails for the MO median, for the MD rate, and for the diffusivity peak locations in the main reading.

9. **[does not affect a conclusion] The tolerances are generous (claims file).** The full interquartile range is used as a plus-or-minus margin. This follows the claims file's stated rule and is not a misreading.

**Checks that passed**
- All results derive from files loaded from the pinned snapshot. The expected values in the code match the claims file and Table 1.
- Holm correction, exact Mann-Whitney, bin widths and centers, the MD, FA, AD, RD and MO formulas, and units are correct on synthetic inputs.
- RESTORE recovers noiseless tensors exactly and resists a planted outlier better than the linear fit.
- The SRM recomputed from the printed changes matches: 1.34 and 1.42, against 1.343 and 1.430 (rounding).
- There is no train/test step, so leakage does not apply, and the paper states no chance level.
- I found no misreading of the paper's text or Table 1 in the claims file.

## C. What I could not check

- **Figures 1 to 3 of the paper.** They are not in my materials, so I rely on the claims file for "MD and RD are empty at 0", which supports M5 c.
- **When choices were made.** I cannot confirm that the main noise level was "fixed before any group result", or when M5 c was adopted. A dated note would help.
- **How close the "without CSF" rate tests are to significance.** Cells 43 and 45 print only pass or fail for that variant. Printing its raw and corrected p-values for the MD, AD and RD rates would settle it.
- **Whether the AD and RD rate findings survive the exclusions in B5.** Corrected p-values without sub-SCA206 and without controls 03, 07 and 16 would show this.
- **Segmentation and registration quality in all 50 sessions.** Only three baseline sessions are pictured. Outlines for every patient at both visits, and a comparison with official `mri_synthseg` output on a few scans, would allow it.
- **Which patient has its peak at 0, and why.** Per-subject peak values with IDs and the share of no-value voxels would show it.
