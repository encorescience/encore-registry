**Verifier report, round 1: Aminoff & Tarr 2015, ds000149 v1.0.0**

I count 30 claims in the claims file: 22 tested in the notebook and 8 blocked. No attempt record was in my materials. `docs/protocol.md` and `docs/archives/` were not there either, so I followed the instructions in the brief.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| behav-association-learning | blocked (data_missing) | The archive has no learning-test scores. `participants.tsv` holds only id, sex and age. |
| fig2a-overlap-scene-regions | not_reproduced | The SPID>NA map has 0 significant voxels under both FDR readings and all five seeds, so 0 of 5 regions overlap (cells 52, 54). Overlap in 5/5 appears only with 6 or 8 mm smoothing or p<.001 uncorrected, which are not the paper's method. |
| fig2a-overlap-other-regions | not_reproduced | 0 of 4 regions, for the same reason (cell 56). The off-method variants reach 2 of 4. |
| scenes-more-extensive | reproduced | Scenes against SPID is 7747 to 0 voxels (voxel FDR) and 91 to 0 (peak FDR) (cell 58). The SPID map is empty, so the ratio is undefined and "far more" is met only trivially. |
| spid-unique-regions | not_reproduced | 0 of 5 regions under either reading of "uniquely" (cell 60). |
| fig2b-association-main-effect | reproduced | LH PPA p=.030, RH RSC .0035, LH OPA .0036, RH OPA .0007 (cell 18). It also holds under O1a, O2b, O4b and all seeds. LH PPA is fragile: p=.086 without sub-01. |
| fig2b-sp-above-na | partially_reproduced | Significant in 5 of 6 ROIs; LH PPA p=.080 (cell 20). Only the peak-cluster reading gives 6 of 6. |
| fig2b-spid-above-na | reproduced | All five required ROIs have p≤.022 and LH RSC has p=.12 (cell 22). It is partial under O2b, where LH RSC has p=.049. |
| fig2b-id-not-above-na | not_reproduced | Under the criterion's own rule (FWE .01), RH PPA p=.007 and RH OPA p=.021 (cell 24). The main rule gives four significant ROIs. |
| fig2b-no-roi-prefers-na | reproduced | None of the 18 differences is negative under any rule or seed (cell 26). |
| rsc-learning-correlation | blocked (data_missing) | Needs learning scores. |
| opa-learning-negative-correlation | blocked (data_missing) | Needs learning scores. |
| rh-ppa-learning-one-participant | blocked (data_missing) | Needs learning scores. |
| group-effect-rsc-opa | blocked (data_missing) | The groups cannot be formed without scores. |
| fig2b-above-chance-group | blocked (data_missing) | The groups cannot be formed without scores. |
| pattern-association-scene-correlation | reproduced | Five of five required ROIs have p<.05, and all six means are within tolerance (cell 28). RH PPA is borderline: p=.043, and .052 under O1a, which gives partial. |
| pattern-scenes-over-objects | partially_reproduced | Significant in LH PPA (.023), RH RSC (.002) and RH OPA (.016), but not RH PPA (.39) (cell 30). |
| lh-ppa-average-gradient | not_reproduced | Interaction p=.52 and linear p=.85. No variant that could be computed is significant (cell 34). |
| rh-ppa-average-no-gradient | reproduced | Interaction p=.22 (cell 36). This is weak evidence: the same test also misses the LH effect, and the criterion's FWE .01 main analysis has no participants. |
| fig3a-lh-pattern-gradient | partially_reproduced | The linear trend has p=.016 in the right direction; the interaction has p=.17 (cell 38). The same holds for all five seeds. Across readings it runs from reproduced (one threshold per side) to not reproduced (O8a, FreeSurfer). |
| s1fig-rh-pattern-no-interaction | reproduced | Trend p=.16, and non-significant in every computable variant (cell 40). The FWE .01 caveat above applies here too. |
| s1fig-rh-spatial-gradient | partially_reproduced | The posterior section is highest (.131 against .020) and the slope is positive, but the rise is not monotonic. The trend has p=.22 (cell 42). |
| fig3b-cumulative-extent | reproduced | The ends are +.126 and −.108, and the whole PPA is .016 (cell 44). This holds for all five seeds, but only partially under one threshold per side and O8a, and not with FreeSurfer labels. |
| fig3a-gradient-within-halves | partially_reproduced | The first seed meets the criterion. The five seeds give reproduced ×3, partial ×1 and not ×1, and O8a, one threshold per side and 5 voxels all give partial (cell 46). I do not accept "reproduced" on the first seed alone. |
| gradient-individual-participants | reproduced | 13/15 (p=.004) and 12/15 (p=.018) show the gradient (cell 48). It is fragile: seed +4000 (11/15), O8a and one threshold per side all fail. |
| ppa-subregion-voxel-counts | not_reproduced | Means are 39.5 and 34.5 (59 and 52 on a 2 mm grid) against 127 and 141. The middle sections are smaller than the ends, the reverse of the paper (cell 50). |
| tables2-missed-trials-runs-1-2 | partially_reproduced | Means are .667 and .867 under reading b (.667 and .800 under a), with a maximum of 3 (cell 62). Runs 3 to 6 are absent, so the criterion caps this at partial. |
| tables3-movement-runs | partially_reproduced | All four run 1 and 2 values are within tolerance under reading a: .613, .569, .984, .888 (cell 64). Run 6 is absent. |
| figs2-adaptation-decrease | blocked (data_missing) | Needs runs 5 and 6. |
| figs2-adaptation-lh-opa | blocked (data_missing) | Needs runs 5 and 6. |

**Archive check for the blocked claims.** I queried the OpenNeuro API for snapshot 1.0.0.
- It lists 114 files. Each of the 15 participants has a T1, experimental runs 1 and 2, one localizer run, and three events files.
- There is no README, phenotype file, derivative, run 3 to 6 or learning score. The only other snapshot is the 2018 one.
- No criterion of the eight blocked claims can be tested, even in part.

## B. Problems

1. **[affects a conclusion]** `subregions()`, `ladder()`, cells 15 and 31: the main subregion rule is the author's own.
   - It loosens the threshold separately for each section, down to "none", which is the whole labelled section with no functional mask. The paper masks each section with significant voxels.
   - It is stated as an assumption, but the ends and middle of one PPA can then be defined by different thresholds.
   - The notebook never prints how often each threshold, or "none", was used. The resulting ROIs hold about 30% of the paper's voxels in the LH and 25% in the RH.
   - All nine subregion claims depend on this rule. fig3a, fig3b, within-halves and individual-participants change outcome under other rules.
2. **[affects a conclusion]** Cell 46: within-halves depends on the registration seed. The printed "main rule: reproduced" overstates it.
3. **[affects a conclusion]** Cell 48: the individual-participants result fails for one of five seeds and for two readings of open details. It should be reported as fragile.
4. **[affects a conclusion]** Cells 36 and 40: the criteria say the main result uses FWE p<.01, which leaves no participants. The verdicts therefore come from a substitute rule, and this should be stated beside each one. The absence in RH average activity is uninformative, because the LH effect is not detected either.
5. **[affects a conclusion]** Cell 18: sub-01 run 1 is truncated to 132 volumes, with one whole block per condition for certain, yet `process()` gives it equal weight with run 2. sub-01 also has the largest differences (up to +2.3). Without this participant, the LH PPA main effect is lost and the claim becomes partial.
6. **[does not affect a conclusion]** Cells 15 and 31: O7(a), the labelling procedure of references 49 and 50, was not run. Harvard-Oxford posterior parahippocampal labels warped to each participant stand in for individual labelling. The claims file allows this as O7(b), but FreeSurfer labels weaken or remove the LH gradient.
7. **[does not affect a conclusion]** `ROI_VARIANTS`, `SUB_VARIANTS`: readings are mostly varied one at a time from the main rule. O6(b) keeps only 1 LH and 3 RH participants, so it is effectively untested. Its p<.05 cut-off for scenes above baseline is given only in the docstring.
8. **[does not affect a conclusion]** Cells 52 to 60: two readings were not run, namely naming regions by the group localizer map and applying k=10 to overlap clusters. Both are moot, because the SPID map is empty.
9. **[does not affect a conclusion]** `Registration`: ANTs SyN replaces SPM8 normalization, and contrast images are warped and smoothed after the GLM. This is disclosed. The empty SPID map is sensitive to smoothness (0 voxels at 4 mm, 1252 at 6 mm), so the group-map failures should be worded as "under 4 mm and FDR as stated".
10. **[does not affect a conclusion]** REGIONS: the RSC label covers the whole precuneus and posterior cingulate, and the OPA label the whole superior lateral occipital cortex. Both are broader than the paper's regions, but they are stated as assumptions and masked by the localizer.
11. **[does not affect a conclusion]** Cells 27 and 29: O4 (beta scale) is listed as a reading for t-value correlations, where it cannot matter. Those rows are identical to the main rule and add no evidence of robustness.
12. **[does not affect a conclusion]** Cell 7 gives the T1 to template r as 0.81 to 0.91; the table in cell 5 shows a minimum of 0.82.
13. **[does not affect a conclusion]** Cells 12 and 62: the event files code the colour change as `green`, while the paper says green turns to red. The notebook infers the swap from the presses (1057 of 1080 `green` trials against 18 of 3240 `red`). This is sound, and it gives exactly 36 changes per run.
14. **[does not affect a conclusion]** Claims file: I found no misreading of the paper in the tested claims. There is one internal tension. The header says the degrees of freedom favour O1(b), yet three absence claims fix FWE p<.01 as the main result. fig2b-id-not-above-na fails under both.

**Checks that passed.** I ran the helper functions on synthetic data.
- `_params`/`_rigid` round-trip, and `Aligner` recovers a known shift to within 0.01 mm and 0.0001 rad.
- `rm_anova` with two conditions equals the squared paired t.
- `fit_glm` with rWLS recovers a beta of 1.00 and an AR coefficient of .295 (true .30). Its false-positive rate is 5.8% at p<.05, against 12% for ordinary least squares on the same noise.
- `resels` gives a FWHM of 3.10 voxels (true 3.0).
- `group_threshold` finds nothing in null data, and voxel FDR recovers a planted 343-voxel cluster exactly.
- By reading the code, contrast weights, atlas label numbers, two-sided tests and uncorrected degrees of freedom match the claims file. The localizer is independent of the experimental runs, so ROI selection is not circular. I found no hard-coded results.

## C. What I could not check

1. **Threshold used per section.** Printing each participant's threshold and voxel count for all five sections, with a count of "none", would show how many are functionally defined. A variant that excludes "none" sections would test the gradient claims properly.
2. **When the main subregion rule was chosen.** Cell 14 says region choices were made before looking at experimental contrasts. The outputs cannot confirm this.
3. **ROI placement and registration quality.** Only a whole-image correlation is given. Overlays of the labels and ROIs on each mean EPI, and peak MNI coordinates per ROI, would allow a check.
4. **Why the SPID map is empty.** Unthresholded t-maps, or peak coordinates with cluster sizes, would show whether sub-threshold effects sit where the paper reports them.
5. **Motion estimates against SPM8.** I checked the aligner only on synthetic volumes. Plots of the parameters per participant would help.
6. **sub-01 weighting.** A variant using only sub-01's run 2, or weighting runs by their number of blocks, would show whether the LH PPA main effect depends on the truncated run.
7. **Figures 1 to 3, S1 Fig and S1 Table.** The images were not supplied, so claims from them were checked against the text and legends only.
