# Verifier report, round 1: Shao et al. 2024 (ds005529 v1.0.1)

I read the notebook, both helper modules, the claims file, the paper and Supplementary file 1. I also queried the archive's file list and ran helper functions on synthetic data. I did not re-run the notebook or download any images. There are 39 claims, all tested. By my reading, 15 are reproduced, 21 partially reproduced and 3 not reproduced.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1b-gm-kw-decline-after-62 | partially_reproduced | Step A holds in 0 of 21 readings. Step B (knot 62) gives -0.82 [-1.38, -0.26], p = 0.005 (cell 15). See B2. |
| fig1b-gm-kw-no-sex-difference | not_reproduced | A significant sex or age x sex term appears in all 24 readings, and in the adopted one at all 5 seeds (cell 17). A sex effect added to step B has p = 0.033. |
| fig1c-gm-att-longer-in-males | partially_reproduced | Step A 0 of 24. Step B gives 89.9 ms, p = 0.0002 (cell 19). The step A failure is partly built into the test (B1). |
| fig1c-gm-att-rise-after-36 | partially_reproduced | The knot is near 36 in 20 of 24 readings, but no reading meets every condition. Step B gives 5.48 ms per year (cell 21). |
| fig1d-gm-cbf-higher-in-females | partially_reproduced | Step A 0 of 24. Step B gives -9.32, p = 6e-9 (cell 23). See B1. |
| fig1d-gm-cbf-decline-slows-after-22 | partially_reproduced | The knot is near 22 in 24 of 24 readings, but the slopes of both sexes never comply. Step B gives -1.71 and -0.37, both within tolerance (cell 25). |
| fig2a-parietal-kw-age-by-sex | partially_reproduced | Step B only: -0.305, p = 0.006. It is not significant once a sex main effect is added (0 of 8, cell 29). |
| fig2b-temporal-kw-age-by-sex | partially_reproduced | Step B only: -0.195, p = 0.002. With a sex main effect, 3 of 8 hold (cell 31). |
| fig2c-mtl-kw-age-by-sex | partially_reproduced | Step B only: -0.152, p = 0.009. With a sex main effect, 1 of 8 holds (cell 33). |
| fig2d-hippocampus-kw-age-by-sex | partially_reproduced | Step B only: -0.187, p = 0.035. With a sex main effect, 0 of 4 hold (cell 35). |
| fig2e-phg-kw-age-by-sex | partially_reproduced | Step B only: -0.154, p = 0.007. With a sex main effect, 0 of 4 hold (cell 37). |
| fig2f-hippocampus-cbf-age-by-sex | partially_reproduced | Step B gives -0.104, p = 2e-5. Step A holds at one of five seeds, in one reading, which would make it "reproduced" (cell 39). |
| supp1a-other-regions-kw-no-sex-difference | partially_reproduced | The adopted reading agrees in 8, 6, 6, 4 and 3 of 9 regions over the seeds, so two seeds give not_reproduced (cell 43). Low confidence. |
| supp1a-regional-kw-decline-onset-varies | partially_reproduced | At most 1 of 5 regions in step A. All five slopes agree in step B (cell 45). |
| supp1a-frontal-putamen-amygdala-kw-stable | partially_reproduced | 2 of 3 regions; the frontal lobe fails. One of five seeds gives 3 of 3 (cell 47). |
| fig2-cbf-att-rates-similar-between-sexes | not_reproduced | 6 to 10 of 27 models agree, and the best reading at any seed gives 17, below 18 (cell 49). This is a formal result only, weak evidence against the paper (B1). |
| supp1b-regional-cbf-lower-in-males | partially_reproduced | At most 5 of 12 regions in step A, 12 of 12 in step B (cell 51). See B1. |
| supp1c-regional-att-longer-in-males | partially_reproduced | At most 2 of 6 regions in step A, 6 of 6 in step B (cell 53). See B1. |
| fig3a-kw-group-means | reproduced | All six means and SDs match the print with the legend's groups (cell 57). |
| fig3b-cbf-group-means | reproduced | All six means and SDs match (cell 59). |
| fig3c-att-group-means | reproduced | All six means match, and the SDs to within 0.1 (cell 61). |
| fig3-att-longer-males-by-age-group | reproduced, resting on an assumption | The differences match (8.7, 3.7, 4.0%). All three groups are significant only with voxels as the ANOVA unit. With participants, only the youngest is (p = 0.009, 0.31, 0.10; cell 65). |
| fig3-cbf-lower-males-by-age-group | reproduced | Brain mask, legend groups: -15.0, -14.2, -19.6%, with p = 0.004, 0.018, 0.001 (cell 67). The printed p < 0.001 is not reached. |
| fig3-kw-lower-older-males | reproduced | -14.7%, p = 0.011 on participants (cell 69). The printed p < 0.001 is reached only on voxels. |
| fig3-kw-similar-young-middle-aged | reproduced | -0.9% and -1.2% (cell 71). |
| discussion-male-kw-decline-18pct | reproduced | 16.5 to 19.2% in males and a smaller decline in females, in 18 of 18 readings (cell 73). |
| figs3-1ab-older-kw-distribution | reproduced | All three conditions hold with participants' voxels pooled. With average maps, kw is not broader in males (cell 75). |
| figs3-1c-kw-difference-not-from-att | reproduced | Reading (b): kw rises 8.5 to 9.6% and stays above males (cell 77). Whether that is "marginal" is open. |
| fig4a-kw-age-decrease-regions | reproduced | 6 of 6 regions in every mask and connectivity (cell 81). |
| fig4b-cbf-age-decrease-widespread | reproduced | 110 of 110 AAL regions, 98.5% of gray matter (cell 83). |
| fig4c-att-age-increase-widespread | reproduced | 90 to 92% of AAL regions. The gray matter share is 0.49 to 0.52 (cell 85). |
| fig4-kw-decrease-with-cbf-att-change | partially_reproduced | CBF share 0.998 or more, ATT share 0.35 to 0.39 (cell 87). |
| fig5a-kw-age-by-sex-regions | reproduced, resting on an assumption | 3 of 3 regions in the "most" mask, 2 of 3 in the "all" mask (cell 89). See B4. |
| fig5b-cbf-age-by-sex-clusters | reproduced | 3 of 3 regions in both masks (cell 91). The frontal hit depends on the label set (B5). |
| fig5c-att-age-by-sex-clusters | not_reproduced | No positive cluster in any reading. The same regions are significant with the opposite sign (cell 93). |
| supp1f-kw-cbf-negative-8-61 | partially_reproduced | 4 of 5 regions in all 48 readings. Putamen has p = 0.07 (cell 97). See B3. |
| supp1f-kw-cbf-none-62-92 | reproduced, fragile | 0 of 14 regions in the adopted reading, but 18 of 24 sex-only readings find 1 to 3 regions (cell 99). |
| supp1f-kw-att-negative-8-61 | reproduced | 3 of 3 regions with sex only, 2 of 3 with race added (cell 101). |
| supp1f-kw-att-negative-62-92 | reproduced | 11 of 11 regions in all 48 readings (cell 103). The parietal lobe is also significant here (p = 0.034) but not in the paper. |

## B. Problems

1. **[affects a conclusion] The free MARS step cannot separate a constant sex offset from an age x sex term** (`bbb.mars`, `claims.sex_level`, `level` in cell 13; cells 19, 23, 49, 51, 53).
   - The notebook's own recovery test shows this. With data made from the paper's model, which has no interaction, a significant age x sex term appears in 17 to 20 of 40 ATT sets and 27 to 29 of 40 CBF sets.
   - I saw the same on synthetic ages: 15 to 25 of 40.
   - `sex_level` then rejects any model that holds an age x sex term. In my simulation the true sex effect passed in only 11 to 14 of 40 sets. The sex difference averaged over the sample's ages passed in 25 to 38 of 40.
   - The `sex_main=True` readings can never pass this test, yet they are counted in the denominators ("0 of 24").
   - So fig2-cbf-att-rates "not reproduced" is close to what the paper's own model would produce. None of the 27 direct interaction tests in step B is significant. The conclusion must say this.
   - fig1c-gm-att-longer, fig1d-gm-cbf-higher, supp1b and supp1c could move from partial to reproduced if the averaged sex difference were used.

2. **[affects a conclusion] `claims.knee` requires the slopes of both sexes to comply, which the criterion does not say** (cells 15, 21, 25).
   - It is stated only in the docstring, not as an assumption in the notebook.
   - For gray matter kw, the adopted model has a knot at 57 (within tolerance), no earlier slope, and a male slope of -0.99. It fails only because the female slope is 0.
   - For ATT, the slope is within tolerance for females in 10 readings and for males in 4.
   - Step A also has little power. In the recovery test it meets the criterion in 2 to 7 of 40 sets when the paper's model is true. "Step A fails" is therefore weak evidence against the paper.

3. **[affects a conclusion] The age split of the regional regressions ignores what the notebook itself found** (cell 95).
   - Cells 55 to 61 show that the authors' "62 to 92" group is really 64 to 92 (n = 73), because the means and SDs match exactly.
   - Cell 95 splits only at 62 (107 and 79 participants) and never tries 63/64 (113 and 73).
   - Putamen (p = 0.07) and the absence claim, with several p values of 0.06 to 0.08, could change.

4. **[affects a conclusion] The "most" mask is adopted for the voxel-wise claims without a stated reason** (cells 79, 87, 89, 91, 93).
   - The claims file lists "covered in all participants" first and "most" as the second reading. `claims.py` gives no adopted mask.
   - For fig5a the choice decides between reproduced and partial.
   - There is a fair argument for it: 4 of the paper's 15 locations lie outside the "all" mask. It should be stated, together with the fact that it was seen after the fact.
   - In the map, the fig5a clusters lie mostly along the brain edge. Only 33 to 39 voxels are medial temporal.

5. **[affects a conclusion] The "frontal" label set for fig5b is broad and was not varied** (`FRONTAL`, cell 91).
   - It includes the precentral gyrus, Rolandic operculum and paracentral lobule. The overlap is 115 to 451 voxels and is not broken down by label.
   - At the paper's own frontal location T is -1.81, below the threshold.
   - If the overlap is only Rolandic or precentral, a `Frontal_` reading would give partial.

6. **[affects a conclusion] Several MARS outcomes depend on the random seed** (cells 17, 39, 43, 47).
   - Three claims change outcome across the five seeds: fig2f, supp1a-other-regions and supp1a-frontal-putamen-amygdala.
   - Gray matter kw in the adopted reading has a significant age x sex term at all 5 seeds in cell 17, but not at the first seed in cell 43. The data and model are the same.
   - The conclusions should give the spread, not only the first seed.

7. **[affects a conclusion] The ATT group claim is reproduced only through the voxel ANOVA** (cell 65). Voxels are not independent, so its p of 0 is not valid inference. The criterion requires the outcome to be marked as resting on an assumption, and the code does not print that.

8. **[does not affect a conclusion] Repeat scans are treated as independent** (cell 7). Eight people supply 18 of the 186 scans. The one-scan-per-person variants are shown. In them, the middle group of the CBF claim loses significance (p = 0.0595, cell 67), and the gray matter kw absence claim holds in 4 of 20 readings (cell 17).

9. **[does not affect a conclusion] Some normalization quality signals are not followed up** (cell 5). In 5 scans CBF does not correlate positively with gray matter, and the supplied ICV correlates only 0.55 with the estimated brain volume. The ANTs-for-SPM12 substitution is disclosed.

10. **[does not affect a conclusion] Some data oddities have no sensitivity run.** Race code 0 (6 scans) is modelled as its own level. Sub-021 has kw above the cap of 200 that applies to all other scans (cells 9, 10).

11. **[does not affect a conclusion] The simulated rise in kw with longer ATT follows from the model** (cell 77). With a fixed signal ratio, longer ATT raised kw in every scan. The result checks the paper's arithmetic and is not independent evidence. Reading (a) cannot be run.

**Checks that passed**
- `tissue_fraction` matches numerical integration.
- `voxel_glm` matches ordinary least squares, including with missing data.
- `clusters` keeps only clusters above 501 voxels.
- The expected values and tolerances I compared between the code and the claims file agree.
- There is no training/test leakage: cross-validation repeats the whole selection in each fold.
- The paper states no chance level.
- I found no place where the claims file misreads the paper.

**Archive.** The notebook treats no claim as blocked. Version 1.0.1 is the latest. It holds kw, CBF, ATT, M0, T1w, ICV, age/sex and race files for 186 subjects. It has no b = 0 or b = 50 signals and no R1b maps, which confirms that reading (a) of figs3-1c is not testable. My query also finds 176 distinct T1w files.

## C. What I could not check

- **Sex effect in the free models.** Needed: the male-minus-female difference averaged over the sample's ages, with CI, for each reading (cells 19, 23, 51, 53).
- **Slope after the knot, averaged over sexes.** Needed: that slope with its p value for each reading (cells 15, 21, 25).
- **Regional regressions with the authors' actual groups.** Needed: cells 97 to 103 repeated with a 63/64 split.
- **Which frontal labels carry the fig5b overlap.** Needed: overlap voxels per AAL label.
- **Agreement with SAS MARS.** Needed: a comparison with an independent MARS implementation on the same data. I checked the code only by reading and simulation.
- **Registration of the five scans with no CBF-to-gray-matter correlation.** Needed: overlays of those scans and their IDs.
- **That the adopted readings were fixed before any result was seen,** as `claims.py` says. Nothing in my materials can show this.
- **Figure content.** No figure image of the paper was supplied, so the sign of the ATT effect in Figure 5C could not be compared with the map.
