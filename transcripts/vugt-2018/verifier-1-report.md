I've finished my checks; the report follows.

**A. Outcomes (24 claims in the claims file)**

| Claim | My outcome | Reason |
|---|---|---|
| methods-recording-counts | partially_reproduced | Cell 14: V4 37 sites / 23 sessions, dlPFC 28 sites and V1 20 sessions match. V1 has 38 sites against 35 (+8.6%, all three extra in monkey D: 29 vs 26), which is inside the 10% band for partial. |
| figs1-contrast-thresholds | partially_reproduced | Cell 16: the best reading (interp) has 4 of 6 means within tolerance. The range fails under every reading (dlPFC sessions run 0.53–4.48%). The dlPFC means are about half the paper's (ratios 1.94 and 1.78, cell 18), which looks like Michelson vs Weber contrast (see B3). |
| false-alarm-rates | reproduced | Cell 20: 6 of 6 means within tolerance, most within 0.1 points (e.g. V1 B 5.00 vs 5.0, V4 D 3.59 vs 3.6). |
| fig1e-contrast-response | partially_reproduced | Cell 24: the higher-contrast mean is larger in 9 of 9 pairs. Under no reading do all tested pairs reach p<0.001 (best is paired all-pairs, 5 of 9). Paired n is small (V1 int–diff 13, dlPFC int–diff 6). |
| fig2a-hits-exceed-misses-early | partially_reproduced | Cell 27: 8 of 9 cells have p<0.01; V4 easy has p=0.034. |
| fig2-late-hit-miss-sustained | partially_reproduced | Cell 29: 7 of 9 at p<0.05 (V1 difficult p=0.17, V1 easy p=0.066). dlPFC has the largest difference (0.32 vs 0.035 and 0.013). |
| fig2b-miss-fraction-difficult | partially_reproduced | Cell 34: no single O4 reading puts both values in tolerance ((a) V1 41.1 out, V4 14.3 in; (b) V1 45.9 in, V4 28.6 out). One-tailed p=0.017 (>0.01), two-tailed p=0.034 (<0.05). V1 n is 25 vs 27. |
| fig2b-miss-fraction-v1-v4-similar | partially_reproduced | Cell 36: easy shows no difference under either test (p 0.12/0.13). Intermediate p is 0.0595 pooled but 0.045 Welch. Welch is the reading the paper's own t46 for this V1–V4 comparison points to (the notebook's Welch df is 46.5; pooled would be 51). The claim of absence fails under that reading. |
| fig2b-miss-fraction-v4-dlpfc | reproduced | Cell 38: under O4(a), 62.1/33.1/83.5/22.2 against 62/33/83/22. t(50)=3.44, p=0.0012 and t(49)=3.97, p=0.00024, with N exactly 33/19 and 34/17. |
| fig2a-easy-miss-vs-difficult-hit | reproduced | Cell 40: easy miss is above difficult hit in V1 (+0.046) and V4 (+0.046); in dlPFC difficult hit is above easy miss (0.20 vs 0.10). |
| figs4-consistent-across-monkeys | reproduced | Cell 42: 18 of 18 cells have hit > miss. Every dlPFC site has hit > miss (cell 27), so the assumed E/J row split cannot change this. |
| fig2a-false-alarm-activity | reproduced | Cell 44: V4 t(36)=4.77, p=3e-5; dlPFC t(26)=4.21, p=2.7e-4; V1 t=1.71, p=0.095, positive. These are close to the paper's 4.8, 4.5 and 1.8. |
| prestim-false-alarm-activity | partially_reproduced | Prestim cell 12: 3 of 3 areas pass only under (overlap sites, peak scale), with V4 p=0.017 and dlPFC p=0.030. V4 fails under z-scoring (p=0.14). That V4 site set has 48 sites, not the paper's 37, and is not the paper's set (B2). V1 and dlPFC pass under both scales. |
| fig3a-prestim-mua-auroc | reproduced | Prestim cell 16: all ten site × scale × O4 variants are within the (wide) tolerances, e.g. overlap/peak 0.517 / 0.543 / 0.614. Session selection does not match the paper (B4). |
| fig3a-choice-probability | reproduced | Prestim cell 18, overlap sites: 6 of 6 within tolerance under both balancing readings. The one-tailed p for the choice probabilities is ≤1.5e-8, still below 0.01 even after the conservative ×12 Holm bound (the remaining Fig. 3A bars were not computed). The all-channel readings fail (CP 0.56–0.64) but are not the paper's sites. |
| fig3a-joint-measure-j | blocked (stated too_large; I contest it) | See B5 and section C: parts are testable. Real gaps are data_missing for pupil in dlPFC J (0 of 13 sessions) and in 4 of 7 V4 B sessions. |
| fig3c-j-quintiles | blocked (as J) | Depends on J; the stored J values could be used (B5). |
| fig3a-bias-measure-b | blocked (as J) | Same as fig3c-j-quintiles. |
| fig3e-sensitivity-measure-s | blocked (as J) | Same as fig3c-j-quintiles. |
| fig4c-microstim-v4-response | reproduced | Cell 56: every category is above baseline (p≤5e-6), and the slope reading gives p=6.8e-12 (all trials) or 4.1e-7 (hits only). The statement's "time course resembling a visual response" is not tested by the criterion, and is not supported: correlation with the texture trace is −0.02 and the peak is at 27 ms vs 83 ms. |
| fig4d-microstim-hits-exceed-misses | reproduced | Cell 58: p = 9e-15, 4e-14 and 7.5e-11 (n 69/57/83). |
| fig4e-microstim-miss-fraction | reproduced | Cell 60: 1% rule with O4(b) gives 15.5 / 39.8 / 80.8%, all within tolerance. The test reading against 100% has all p<1e-7. Easy miss 0.152 > difficult hit 0.124. Ns (61/56/79) do not match the paper's 47/41/67. |
| microstim-thresholds-and-pairs | partially_reproduced | Cell 52: pairs 58/26 and interp thresholds 18.2 and 37.9 hold; false-alarm rate B 15.9% is just inside, C 15.6% is outside 10±4. That is 5 of 6, but interp leaves out 9 of 30 sessions (7 of 15 in C), and Weibull gives 3 of 6. |
| fig4-model-reproduces-data | blocked (data_missing) | My file listing (553 objects) has no Model_5_Areas.m or sigmoid.m; they are only in the journal supplement. |

**B. Problems**

1. **[affects a conclusion] Two-sample V1–V4 tests (cells 31/36).** The paper's t46 for the difficult V1–V4 comparison matches Welch (notebook df 46.5), not pooled variance (51). For the intermediate absence claim, Welch gives p=0.045, so the absence fails under the reading the paper most likely used. The notebook prints both tests but none of its outputs picks the reading the paper supports.
2. **[affects a conclusion] Site set in the per-trial notebook (`norm_session`, `site_fa_cr`, prestim cells 10/12).**
   - The site key `f"{mk}-{c+1}"` merges channel c of monkey B's 2013 28-channel V4 array with channel c of the 2014–15 96-channel array, so two different arrays are pooled into one "site".
   - The overlap ∧ not-excluded lists give 324 V4 session-channels, while the pooled files hold 171. V4 D sessions keep 16–20 channels where the pooled files hold 6–10.
   - So V4 has 48 "sites" against the paper's 37, and the prestimulus FA > CR result in V4 rests on a set that is not Fig. 2A's.
   - One V1 session (B20141211_1) is dropped because its overlap list conflicts with its non-overlap list.
3. **[affects a conclusion] dlPFC contrast unit (cells 16–18).** The dlPFC thresholds are low by a factor of about 1.8–1.9 in both monkeys, which is what Michelson contrast reported as Weber contrast would give. Converting with W = 2M/(1−M) gives about 7.4% (E) and 3.1% (J), both within tolerance. The notebook prints the ratio but never tests the conversion, and the paper states Weber contrast. The outcome stays partially_reproduced either way, because the session range would still fail.
4. **[affects a conclusion] Session selection for Fig. 3A (prestim cell 14).** The selection gives V1 16, V4 15, dlPFC 17 sessions against the paper's 15, 8 and 14. The dataset readme says "only category2 contrast values ... with at least 18 Seen and 18 Miss trials", i.e. a per-contrast rule. The notebook only sums trials per session, so it never tries the per-contrast reading that might give the paper's counts. The AUROC values in fig3a-prestim-mua-auroc and fig3a-choice-probability rest on a different session set.
5. **[affects a conclusion] Blocked J, B and S claims (prestim cell 20).**
   - The ~1,400 core-hour figure assumes `differential_evolution` (12k objective calls per fit) with `scipy.mannwhitneyu` as the objective, run through full leave-one-out. The 2-fold cross-validation the claims file allows as a variant needs about 200 fits per session.
   - The notebook itself says `DATA_POPULATION_POOLED_prestim_markers.mat` holds precomputed J values. The archive lists it at 730 MB, and the AUROCs and quintile analyses could be computed from it.
   - The LFP files are 10.1 GB, about the same size as the MUA files the notebook already streamed in 2.5 min.
   - Genuinely missing: PUPIL files for dlPFC J (0 of 13 sessions) and for 4 of 7 V4 B sessions.
6. **[does not affect a conclusion] Extra V1 sites (cells 14, 24, 44).** V1 has 38 sites in the stimulus-aligned file and 39 in the saccade-aligned file, against 35. Fig. 1E V1 counts are 36/26 vs 33/23. The extra sites are never identified.
7. **[does not affect a conclusion] Circular monkey labels (cells 7, 52).** The dlPFC E/J split is forced to 15/13, and the RF position with more pairs is labelled B. Both match the paper by construction. Totals are unaffected.
8. **[does not affect a conclusion] `threshold('logistic')`.** The fit has no bounds or lapse rate and diverges on microstimulation sessions with 2–3 currents (values up to 9e15, cell 52). `interp` returns NaN whenever 80% is never crossed and uses contrasts with very few trials. This weakens the microstimulation threshold numbers.
9. **[does not affect a conclusion] fig4c primary measure (cell 56).** The notebook's main measure uses hits and misses together, while the criterion says correct trials. The hits-only reading passes under the slope test but fails the paired intermediate > difficult step (p=0.053).
10. **[does not affect a conclusion] 1% rule for microstimulation (cell 60).** The rule is applied as hit ≥ 0.01 without checking that the microstimulation pooled file is normalized to a texture peak of 1; the across-pair mean texture peak is 0.57 (cell 47). It changes which pairs are kept, and with them the mean-of-ratios value (difficult −7.5% vs 15.6%).
11. **Helper checks:** `auroc`, `holm`, `matlab_smooth` and `threshold` all gave correct results on synthetic inputs (logistic recovered 4.75 against a true 4.69).

**C. What I could not check, and the output that would settle it**

- **prestim-false-alarm-activity on the paper's own sites:** the stimulus-aligned pooled `fa` vs `cr` mean over −300 to 0 ms, per site, with a paired t test. The saccade-aligned difference at −800 to −600 ms is nonzero (cell 10), so the pooled baseline does not appear to remove it.
- **Which V4 channels differ** between the per-trial overlap lists and the pooled files, and the V1 channels behind the 3 extra sites (with their SNR).
- **Session counts under the readme's per-contrast ≥18 (or ≥15) rule** for category 2, compared with 15/8/14.
- **dlPFC thresholds after a Michelson-to-Weber conversion.**
- **Variable names and shapes of `DATA_POPULATION_POOLED_prestim_markers.mat`.** If it holds J, B and S per trial, their AUROCs per session would test the four blocked claims.
- **Microstimulation:** the per-pair texture peak in `DATA_POPULATION_POOLED.mat`, and per-session hit rates per current for the 9 sessions where interp returns NaN.
