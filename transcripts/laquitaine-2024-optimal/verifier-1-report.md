# Verifier report, round 1: Laquitaine et al. 2024, FIGSHARE:26363740 v1

**Counts:** the claims file has 53 claims. The notebook tests 31 and blocks 22. I make the 31 tested claims 23 reproduced, 6 partially reproduced and 2 not reproduced. There is no attempt record in my materials, so I could not compare counts with one.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1b-interaction-rt | reproduced | Cell 15: F(1,24) = 15.13, p = 7.0e-4 (paper 15.12). Repeated measures also passes, p = 0.002. |
| fig1b-switch-cost-rt | reproduced | Cell 17: 98.7 ms, t(6) = 9.14, p = 9.7e-5. |
| fig1b-error-rt | reproduced | Cell 17: -85.6 ms, t(6) = -3.07, p = 0.022. |
| fig1b-switch-cost-errors | reproduced | Cell 17: 26.2 points, t = 8.09. p is 1.9e-4, not the printed 1.09e-4, as the claims file notes. |
| fig1b-healthy-controls | reproduced | Cell 19: 84.5 ms, -26.1 points and -59.6 ms, all within tolerance. All p < 0.05 and equal to the printed values. |
| tables3-each-patient | reproduced | Cell 21: all three tests pass in 7 of 7 patients, and all 14 costs are within tolerance. |
| fig2a-dmpfc-theta-rule | not_reproduced | Cell 28: no positive cluster passes under any of four readings and five seeds (p 0.11 to 0.27). The null differs from the paper's (B1). |
| fig3a-stn-theta-rule | reproduced | Cell 30: p ≤ 0.015 in all readings, overlapping 4 to 1088 ms. Only 18 of 24 contact-pairs (3 of 4 patients) are deposited. |
| fig2a-dmpfc-highgamma-rule | reproduced | Cell 32: p ≤ 0.005 in all readings, about 0.1 to 0.64 s or longer. |
| fig3a-stn-highgamma-rule | reproduced | Cell 34: a separate pre-rule cluster, -0.54 to -0.11 s (band) or -0.64 to 0.15 s (map), p ≤ 0.025. Only 18 of 24 pairs. |
| fig2a-3a-response-locked | partially_reproduced | Cell 36, map domain: dmPFC gamma, STN theta and STN gamma pass, and dmPFC theta has no positive cluster. In the band domain only STN gamma passes, which would be not_reproduced (B3). |
| fig2a-dmpfc-beta-response | reproduced | Cell 38: positive cluster from -0.10 or -0.16 to about 0.3 s, p ≤ 0.014. A stronger negative cluster ends near -0.35 s, inside the printed window. |
| fig2b-dmpfc-responsive-counts | blocked (data_missing) | Needs single-trial power per contact-pair. The deposited 14 and 9 courses are the paper's own selection. |
| fig2c-dmpfc-theta-peak-timing | reproduced | Cell 46, reading (b): -271 ± 55 ms, p = 2.9e-4. Reading (a) fails (-60 ms, p = 0.58), so this depends on the reading (B4). |
| fig2e-dmpfc-highgamma-peak-timing | reproduced | Reading (b): -129, +90 and -219 ms, t(8) = -5.23, the printed values. Reading (a) fails (p = 0.40). |
| fig2ce-gamma-follows-theta | reproduced | Reading (b): -143 ms, t(21) = -2.59, p = 0.017. Reading (a) fails (p = 0.55). |
| fig2c-dmpfc-theta-error-higher | reproduced | Cell 42: -0.28 to 0.52 s, p = 0.0002. |
| fig2e-dmpfc-highgamma-error-higher | reproduced | Cell 42: -0.03 to 0.39 s, p = 0.004. |
| figs4a-coupling-hit | blocked (data_missing) | Needs single-trial theta and gamma per contact-pair, 0 to 500 ms. |
| figs4a-coupling-error-absent | blocked (data_missing) | Same. |
| figs4a-coupling-hit-above-error | blocked (data_missing) | Same. |
| figs4b-stn-coupling-absent | blocked (data_missing) | Same, for the STN. |
| fig3c-stn-theta-error-higher | reproduced | Cell 42: -0.05 to 0.39 s, p = 0.039 with all 256 sign flips. |
| fig3c-stn-theta-peak-timing | reproduced | Reading (b): -76 and +169 ms, t(7) = -5.41, p = 0.001. Reading (a) fails (p = 0.41). |
| fig3e-stn-highgamma-no-accuracy-effect | reproduced | Cell 44: no significant cluster at or before the response. The nearest starts at +0.087 s, p = 0.0625. With n = 8 this is weak evidence of absence. |
| figs5b-stn-highgamma-laterality | blocked (data_missing) | No response side or hemisphere is identified in the notebook's column listing (see B9). |
| figs6-stn-theta-ipsilateral | blocked (data_missing) | Same. |
| figs7-theta-onset-dmpfc-before-stn | not_reproduced | Cell 48: no reading gives p < 0.05 (0.145 to 0.488). The dmPFC onset is -0.03 to -0.26 s, against -0.419 s. |
| figs7-theta-peak-dmpfc-before-stn | partially_reproduced | Reading (b): 0.209 against 0.653 s, p = 3.6e-4, but the STN value is outside 0.575 ± 0.052. Reading (a) fails (p = 0.67). |
| figs8a-dmpfc-beta-anticipation | blocked (data_missing) | Needs single-trial time-frequency power. |
| figs8bc-switch-cost-anticipation | reproduced | Cell 23: all four costs are within tolerance under both readings. |
| figs9-s10-lme-switch | blocked (data_missing) | Needs single trials per contact-pair. |
| figs9-s10-lme-error | blocked (data_missing) | Same. |
| figs11-baseline-no-effect | blocked (data_missing) | Needs single-trial time courses. |
| fig2d-dmpfc-theta-hit-switch | blocked (data_missing) | Needs trials by contact-pair. The patient-level proxy in cell 71 has the paper's sign (-0.5, n = 3). |
| fig3d-stn-theta-hit-switch | blocked (data_missing) | Same. The proxy is negative in 4 of 4 patients, p = 0.13. |
| fig2d-dmpfc-theta-hit-nonswitch | blocked (data_missing) | Same. The proxy is negative in 3 of 3. |
| fig3d-stn-theta-hit-nonswitch-absent | blocked (data_missing) | Same. The proxy is near 0. |
| fig2f-dmpfc-highgamma-hit-switch | blocked (data_missing) | Same. The proxy is positive in 3 of 3. |
| fig2f-dmpfc-highgamma-hit-nonswitch | blocked (data_missing) | Same. The proxy is negative in 3 of 3. |
| figs12a-dmpfc-beta-hit | blocked (data_missing) | No per-trial beta column is described. |
| fig4b-starting-point-best | reproduced | Cell 53: z has the lowest DIC of the four in all five seeds, about 70 below v. The switch coefficient is -0.22. |
| fig4c-starting-point-lower | reproduced | Cell 55: 0.222 and 0.442, with 0 of 2000 samples reversed. |
| figs13-healthy-starting-point | reproduced | Cell 57: z has the lowest DIC in all seeds, and 100% of samples have z lower on switch trials. |
| figs14-s15-posterior-predictive | reproduced | Cell 59: all three patterns in 7 of 7 patients. epi-1 and epi-2 do not themselves show the error-RT pattern (+2.5 and -1.8 ms observed, -66 and -79 simulated). |
| fig4e-dmpfc-theta-model | partially_reproduced | Cell 63: the eight readings split four reproduced, two partial, two not reproduced. The notebook's main reading alone gives not_reproduced: theta -25, gamma -36, sum -55 (B2). |
| fig4g-stn-theta-model | partially_reproduced | Cell 65: theta beats noise and high-gamma in all eight readings, but the sum and product models are lower in all eight. |
| fig4f-dmpfc-theta-z-negative | partially_reproduced | Cell 67, main reading: at least 99.9% of samples have the switch coefficient below 0, but only 85 to 87% have it below non-switch. |
| fig4h-stn-theta-z-negative | partially_reproduced | Main reading: 99.4 to 99.7% below 0, but only 66 to 71% below non-switch. With power as deposited and an identity link, both parts pass. |
| figs16-pre-rule-theta | blocked (data_missing) | No -250 to 0 ms per-trial power is identified (see B9). |
| figs17-insula-gamma-beta | blocked (data_missing) | No insula file in the archive. |
| figs17-insula-no-theta | blocked (data_missing) | Same. |
| figs17-insula-error-after-response | blocked (data_missing) | Same. |

**Archive check.** I queried the Figshare API. Version 1 is the only version. Its 24 files match cell 1 in name, size and MD5. No file name indicates insula data, single-trial power by contact-pair, or code. The blocks are justified from the file names and the column list in cell 5, subject to B9. No blocked claim can be tested as its criterion asks. Only the patient-level proxies in cell 71 are possible.

## B. Problems

1. **[affects a conclusion] The cluster null differs from the paper's** (`_flips`, `clusters_1d`, `clusters_map`; cells 24 to 38).
   - The paper shuffles trial labels within contact-pairs. The notebook flips the sign of whole contact-pairs, which tests consistency across pairs and is stricter when pairs differ. This is disclosed and forced by the data.
   - It matters for the dmPFC theta failure. I simulated a label-shuffle null for the observed mean-T band cluster (sum 4.545). With independent pairs p was 0.04 to 0.30, and with weakly correlated pairs it was above 0.8.
   - So the failure probably does not come from the null alone, but the notebook cannot exclude that.
   - The response-locked dmPFC theta failure is safer, since no positive cluster overlaps the window at all.

2. **[affects a conclusion] The fig4e outcome depends on an open choice of what is group-level only** (cells 49 and 63).
   - With power normalized per trial type, as the criterion says, "all parameters group-level" puts gamma ahead of theta.
   - "Regression only", the HDDM option, puts theta ahead, with the combined models within 16.5. That meets the full criterion.
   - The write-up must report this split and not only the main reading.
   - The main reading was chosen after exploratory fits with the power as deposited. This is disclosed.

3. **[affects a conclusion] Some map-domain passes in fig2a-3a-response-locked come from broadband clusters** (cell 36, `in_band`).
   - The dmPFC gamma cluster has the same sum (1143.98) as the beta cluster in cell 38, so they are one cluster.
   - The STN theta cluster has the same sum (10389.06) as the STN gamma cluster.
   - The band-average tests of dmPFC gamma (p 0.11 to 0.29) and STN theta (p 0.08 to 0.09) fail. "Partially" therefore rests on the map reading.

4. **[affects a conclusion] The four peak-timing claims hold only under M5 reading (b)** (cell 46).
   - The paper does not state this interval. The claims file built it from the end of the paper's own significant cluster.
   - Moving the end to 0.8 s makes the dmPFC gamma and STN tests fail. Moving it to 1.0 s makes all three hit-against-error tests fail.
   - The near-exact match to the printed values suggests the paper used a similar interval, but the dependence must be stated.

5. **[affects a conclusion] The figs7 peak test uses different search windows for the two regions** (cell 48, reading (b)).
   - The windows are -0.15 to 0.56 s for the dmPFC and 0 to 1.1 s for the STN. This builds in part of the lag.
   - With the dmPFC window used for both, p = 0.062. With the three wider common windows, p is 0.005 to 0.020.

6. **[affects a conclusion] The dmPFC T maps and the dmPFC time courses do not match** (cell 7).
   - Only 1 of 14 theta and 1 of 9 gamma courses match a map contact-pair at r > 0.98.
   - The dmPFC maps may therefore not be the data behind Fig. 2c and 2e. This limits the dmPFC theta failure in particular. The notebook discloses it.
   - The note in cell 8 mentions the STN gamma match (6 of 8) but omits that STN theta matches only 4 of 8, where 6 would be expected.

7. **[affects a conclusion] The deposited neural model disagrees with every refit** (cells 68 and 69).
   - The deposited drift is -4.07 and -7.72, with DIC 851 and 3361. The refits give a drift near +2.4 and +2.7, with DIC about -56 and -1143.
   - The published Fig. 4e to 4h values may therefore come from a different model or coding. This should accompany the outcomes of fig4e to fig4h.

8. **[does not affect a conclusion] The noise regressor is an unstated assumption** (`neural`, cell 50).
   - Column `BBG` is used as the noise reference with no explanation or check. It could be read as "broadband gamma". It could equally be French for white Gaussian noise ("bruit blanc gaussien"), which I think is likelier.
   - If it is not noise, the fig4e and fig4g references are wrong.

9. **[does not affect a conclusion] Column `presstemporL` is never described** (cells 5 and 6).
   - Cell 6 says no file holds the side of the response, but the word search in cell 5 would not catch this name.
   - It may mean time pressure. If it were a response side or a pre-rule measure, it would bear on figs5b, figs6 or figs16.

10. **[does not affect a conclusion] The convergence statement is wrong** (cell 51). It says R-hat is 1.031 or less, but cell 50 prints 1.082 for the controls' v model. The DIC gap there is about 55 and stable over seeds.

11. **[does not affect a conclusion] The behavioral models do not use the module default the docstring cites** (`ddm.py` docstring; `fit`, shared="none").
    - The docstring lists `group_only_regressors` as a default taken from HDDM. The behavioral fits instead give the coefficient a subject level.
    - This fits the paper's "for each subject and for the group", but it is not stated and the alternative was not run.

12. **[does not affect a conclusion] The fig4b data differ from the paper's stated sample** (cells 60 and 61).
    - The deposited DICs fit all 17 subjects (z against a: -767 deposited, -751 refit) and not the 7 patients (-477). The order is the same.
    - Several two-parameter models beat z (zt -1992 against -1815). This contradicts the review-file remark quoted in the claims file, but is only a variant there.

13. **[does not affect a conclusion] The mean-T band test is conservative** (`_point`, `band`). It applies 1.96/√n to T-values averaged over frequencies, whose null SD is below 1. This is not stated. It also averages T-values, whereas M3 (ii) asks for the T of band-averaged power.

14. **[does not affect a conclusion] The count of preceding non-switch trials ignores gaps** (`trials`, cell 23). It runs across session boundaries and excluded trials. Counts reach 15 in a task that switches every 2 to 6 trials. This is not stated as an assumption.

15. **[does not affect a conclusion] The M7 power-window readings could not be run.** Only one per-trial value per band is deposited, its window is unknown, and the notebook does not say so. The STN file also lacks 129 trials of ocd-3, which is disclosed.

16. **[does not affect a conclusion] Claims-file points, reported and not corrected.**
    - The paper prints the same "-219 ± 39 ms" for the STN theta difference and again for the dmPFC gamma difference, which it gives elsewhere as ± 42. This suggests a copying error. The claims file notes only the arithmetic mismatch.
    - figs8a reads its window as response-locked. The main text says "at stimuli onset" and "500 ms before the onset of the cue", which suggests rule-locked. The claim is blocked, so nothing changes.

**What I checked and found sound**
- Synthetic tests of `ddm.py`: the simulated hit rate and mean RTs agree with an independent Euler simulation (hit rate 0.860 against 0.863). A neural z model recovered the coefficients I put in (-0.05 and -0.4 in, -0.04 and -0.40 out).
- `clusters_1d` had a false positive rate of 3 to 6% at n = 8, 18 and 33, and `onset` returned the right times.
- Numbers derive from the loaded files, apart from the paper's values typed in for comparison. Units are consistent.
- Treating the `nswe` columns as switch errors is well supported by cell 9.
- No analysis has a training and test split, so leakage does not arise.

## C. What I could not check

1. **`BBG` and `presstemporL`.** Add their first rows, unique values, mean and SD per patient, and their correlation with the two power columns. Also print the "Power" column of the deposited neural DIC tables.
2. **Whether a label-shuffle null would rescue dmPFC theta.** Add the SD of T across pairs and the correlation between pairs in the baseline, plus a simulated label-shuffle null built from them.
3. **Which patient each time course belongs to, and why the dmPFC maps and courses differ.** Add the same matching on the response-locked files, with the second-best r for each course.
4. **Behavioral fits with the regression group-level only.** Add the DICs and z values for the patients and controls.
5. **Supplement-based criteria** (Table S3, Figs. S4 to S17, the review file). These are not in my materials, so I took them as the claims file cites them. The notebook author did not read the supplement either (cell 0).
6. **The protocol and archive pages** (`docs/protocol.md`, `docs/archives/`). These are not in the directory, so I followed the task text for both.
7. **File contents.** I did not download the data, so every statement about columns rests on cell 5.
