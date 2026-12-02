**A. Outcomes** (33 claims in the claims file)

| Claim | Outcome | Reason |
|---|---|---|
| code-outputs-link | not_reproduced | All 25 sessions are present with the session-table genotypes. Only 4 of 25 sessions match index for index, and those are the empty ones (cell 21). Per-genotype counts (Ctl 547, Npy 489, Esr1 375 against 482, 406, 311) are off by more than 10%, so even "partially" fails. The comparison is also hit by an indexing bug (problem 1). |
| fig1l-six-types | blocked (data_missing) | Patch-clamp data are not in DANDI:000473. |
| fig2d-markers | partially_reproduced | Tested on BioStudies (cell 61). Esr1 is top in Burst, Npy in LS-N, Pvalb in FA-Bk and Gal in LS-W. Esr1 is not among the two highest in RS-N (mean TPM 1.0, below RS-W's 2.2) under either numbering of the types. This rests on an assumed numbering of the types whose counts don't match the legend (45/38/31/9 against 42/35/35/11). |
| fig2fh-topography, fig3f-esr1-rtpa, fig3f-telc-necessary, fig3i-aversive-behaviors, fig3jkl-npy-rearing, fig3mn-persistent-cpa, ed10-female-mild-aversive, fig5f-stress-index-female, fig5g-firing-shift, fig5kl-burst-female-intrinsic | blocked (data_missing) | Anatomy, freely moving behaviour and patch-clamp data are not in the dandiset. The archive holds only the mPFC Neuropixels files. |
| ed1j-optotagged-tonic | blocked (data_missing) | No electrode is labelled LHA or hypothalamus in any file (cell 11). The archive's 50 assets are the 25 mPFC sessions, each as a processed and a raw file. |
| fig4f-pupil-persistent | blocked (data_missing) | Per the archive file list, only `sub-128514` (an Npy mouse) has a behavior file. There is no Esr1 or Vglut2 pupil data. |
| fig4f-pupil-ctl-unchanged | blocked (data_missing) | Same: there is no Ctl pupil data. |
| ed7g-eye-closing-airpuff | blocked (data_missing) | Eye data exist for only 1 Npy mouse, and the criterion needs every group. One mouse could be described but not judged. |
| ed7a-unit-counts | reproduced | 4159 units (Ctl 1149, Vglut2 1415, Npy 984, Esr1 611) against 4152 (1147, 1413, 981, 611). All are within tolerance (cell 23). |
| fig4e-opto-modulation-genotypes | partially_reproduced | Vglut2 and Esr1 are far above Ctl (Fisher p 1.5e-48 and 7e-12). Sound 1 and air puff are above the 0.11% chance level in all four groups. The "not Npy" part is unstable across seeds: Npy Fisher p is 0.063 at the main seed but 0.033 and 0.010 at seed offsets 1000 and 4000 (cell 63), so the verdict fails in 2 of 5 runs. |
| ed7bd-latency-similar | reproduced | Tone latencies are within 20 ms in 4 of 4 subregions. Air puff is within 20 ms in 3 of 4 under both 3 s.d. and 2 s.d., using the 0.2–0.7 s baseline just before the puff. With a 1 s pre-trial baseline it fails (2 and 0 of 4; cell 29). |
| fig4g-glm-units | not_reproduced | Coded rule: 2195 total, Ctl 547, Npy 489, Esr1 375, all outside tolerance; only Vglut2 (784) is inside. The 0.2 Hz reading is far off (3964). |
| fig4g-opto-tuning-score | not_reproduced | Esr1 against Ctl is not significant under any reading: corrected p is 0.648 for all fitted units and 0.958 for tuned units only, and 0.16–0.80 with the "all light trains" regressor. The Vglut2 mean (2.735) is outside 3.337 ± 0.409. Only 7 of the 10 Esr1 mice have units. |
| fig4g-tuned-unit-counts | partially_reproduced | Only 2 of 8 counts are within tolerance (seeds: 2–5 of 8, never 6 or more). The ordering holds: units tuned to the light, both signs, are Vglut2 357 and Esr1 101, above Ctl 53 and Npy 63. |
| ed8h-waveform-classes | reproduced | FS flags give 606 units (expected 564 ± 56) and RS flags 3484 (expected 3418 ± 342). Both classes contain light-tuned units in Vglut2 and Esr1 (cell 39). |
| ed8o-conditioned-units | reproduced | Under reading (a), conditioned-unit fractions are Vglut2 14.6% and Esr1 13.6% against Ctl 1.8%, and this holds with the first 50 trials too. Reading (b) fails (Vglut2 has 0 units). |
| ed8r-comodulated-units | reproduced | Primary tuning by absolute maximum: Vglut2 has 62 comodulated units against 22.3 expected by chance (p 1e-12), Esr1 20 against 10.7 (p 0.006). This holds at all 5 seeds and with the code's signed-maximum variant. |
| ed9a-pca-divergent-block2 | reproduced | The rule is met in 20 of 20 draws, at all 5 seeds. In block 2 the distances from Ctl are Esr1 6.56 and Vglut2 8.26, against Npy 1.04. |
| fig4h-opto-clusters | partially_reproduced | Of 5 opto clusters, only one (cluster 12: 83 units, 100% Vglut2/Esr1) meets the 90% rule. 2189 units were clustered, against an expected 1770 ± 177. |
| ed9bg-state-clusters | reproduced | 11 of 15 clusters meet the criterion (signed-rank and rank-sum tests both give 11), against at least 5 required. |
| fig4i-activity-modes | partially_reproduced | Part (i) holds in every reading (for example Esr1 25.9 and Vglut2 163 against Ctl 4.3 and Npy 3.7). Part (ii) fails in every reading: the state-mode ranges of blocks 1/2 and 3/4 overlap. |
| fig4jl-pl-esr1 | reproduced (tentative) | PL ranks first in Esr1 for 2 of 3 measures (state shift and decoding); the light-tuned fraction ranks ILA first. In Vglut2, 4 of 4 subregions are above the Ctl maximum, at all seeds. Both PL wins may come from PL having the most units (problem 3). |
| fig4k-decoding-pl | reproduced | PL accuracy at 150 units: Esr1 0.964 and Vglut2 0.938 against Ctl 0.849 and Npy 0.846. Both margins are far larger than the s.d. (0.03 or less) under both readings and at all 5 seeds. |
| ed9no-decoding-other-regions | not_reproduced | In all 11 of 11 subregion and block-pair sets, some genotype exceeds another by more than the s.d. (48 such comparisons under reading a, 40 under b, 46–48 across seeds). Esr1 is highest almost everywhere. |

**B. Problems**

1. [affects a conclusion] Cell 21, link check: the code's `tmu` indices are 0-based, but the notebook subtracts 1. I fetched the `Mean_FR` and `tmu` files of 3 sessions from the paper's code (Esr1_NPX_code, commit 85187f3); `Mean_FR` is in the same unit order as the NWB file, as the notebook's own ratio check shows.
   - Taking `tmu` as is, 92–99% of the listed units have the code's rate above 2 Hz (lowest 1.4–1.9 Hz).
   - Taking `tmu − 1`, as the notebook does, only 46–67% do, and some are as low as 0.02 Hz.

   So the index matches, the Jaccard overlaps (0.2–0.6) and the near-zero tuning-score correlations with the code's outputs (median r 0.03–0.04) all compare mismatched units. They say nothing about whether the GLM agrees with the paper's, and that outside check of every tuning claim is effectively missing. The link outcome stays not_reproduced only because the per-genotype counts fail on their own.
2. [affects a conclusion] `duration_s` (helper module) uses the LFP length as the recording duration, which is a stated choice. The code's `Mean_FR` is consistently about 0.96 of the rate computed here (cell 21), so the code used a longer duration or a different spike set, and the notebook did not follow this up. A rate scaled by 0.96 would drop roughly 10 units per session at the 2 Hz cut. That could bring Ctl and Esr1 in fig4g-glm-units within tolerance, and it would change the fitted set behind fig4e, the tuning claims, ed8r and fig4h. The paper leaves this open, but no second reading was run.
3. [affects a conclusion] `fig4jl_tables`, cell 59:
   - Measure 3 compares Esr1 minus Ctl at a different unit number in each subregion (ACAd 120, ILA 55, ORBm 80, PL 150), so the ranking partly reflects unit number.
   - Measure 2 sums the projection over units, so it grows with the subregion's unit count (Esr1 has 324 PL units against 57 in ILA; Vglut2 ORBm, the largest Vglut2 set, ranks first).

   Both measures give PL its wins. A comparison at a common unit number, or a per-unit normalisation, is an open detail that could change the verdict and was not run.
4. [affects a conclusion] Cells 26 and 63: the Npy part of fig4e flips with the shift seed. A likely cause is that one shared circular shift per iteration plus a 0.01th-percentile threshold (essentially the minimum of 1000 shifts) makes the negative-tuning calls of a whole session move together. The notebook shows this in its seed table but the verdict uses the main seed alone.
5. [does not affect a conclusion] Cell 28, ed7bd: the 0.2–0.7 s air-puff baseline is the notebook's own reading. It is stated, and it is a reasonable reading of "pre-event", but the verdict depends on it.
6. [does not affect a conclusion] Cell 44 / `peri_event`: ed9a averages every other block-2 trial (50), where the claims file says all trials of the block. This is stated, and the margins are large.
7. [does not affect a conclusion] Cell 41: `resp[-10]` is missing a colon and is followed by `or True`. This is dead logic; the p-value is always computed.
8. [does not affect a conclusion] Cell 55: the decoders z-score over all data before cross-validation, and split time bins at random within trials. This follows the paper's code, but the accuracies probably include slow drift (1 vs 3 and 1 vs 4 decode better than 1 vs 2).
9. Places where the claims file may misread the paper (reported, not corrected):
   - fig4i part (ii) asks that the block ranges over the whole −2.1 to 3 s window do not overlap. That is stricter than the paper's "complete separation across time", which may mean separation at each time point.
   - ed8o reading (a) never tests any change over trials.
   - ed9no's "larger s.d. over splits" bound (often 0.01–0.04) makes a claim of absence almost impossible to reproduce.
   - ed9bg's rule is weak: 11 of 15 clusters pass.
10. I checked the GLM helper on synthetic spikes. The FFT circular cross-correlation equals the explicit roll (261 = 261). A unit driven by the light gives β = 1.54 against a true 1.61 (lower because a bin counts if it overlaps the window at all) and is called positively tuned; a flat unit is not. No defect found.

**C. What I could not check**

- Whether the notebook's tuning scores agree with the code's `GLM_fitted` once the indices are fixed. Needed: cell 21 rerun without the `− 1`, printing per-session index matches and per-regressor correlations.
- Whether using the code's `Mean_FR`, or duration × 0.96, as the rate brings the fig4g-glm-units counts and the link counts within tolerance. Needed: fitted-unit counts per group under that reading.
- fig4jl at a common unit number (for example 55 units in every subregion) and with the state shift per unit. Needed: the subregion ranking under those readings.
- Seed stability of fig4e under the "all light trains" regressor. Needed: the seed table for that reading.
- Whether the paper's clustering features are PCA scores or normalised loadings. The MATLAB code was not available to me, and this choice weights the components differently in Ward clustering for fig4h.
- The fig2d numbering of the types. Needed: any deposit field or legend that maps `Ephys_Category` numbers to type names.
