## A. Outcomes

`docs/` (protocol and archive pages) was not in my directory. I therefore could not read the protocol's rule for readings that disagree. Where the criterion does not say "under one reading" and the readings split, I give `partially_reproduced` and mark it **[split]**.

| Claim | My outcome | Reason |
|---|---|---|
| all-aal-areas-affected | partially_reproduced | 115 of 116 areas in all 8 rows; `Vermis_1_2` is missing (cell 16). Tolerance is 0, and at least 105 gives partial. |
| fig3-gm-atrophy | reproduced | Putamen L/R 2574/1678 voxels. All four lobes are affected, and frontal leads by count and by percentage (31.6%) in every row (cell 18). |
| thalamus-atrophy-with-mt-decrease | reproduced | 58–84 atrophy voxels and about 3220 MT voxels, overlapping in 58–82 (cell 20). The atrophy is only about 1% of 6427 GM voxels. |
| table1-r2s-khalil | reproduced | All four values are within 10% under 6 of 8 combinations, including the 93 youngest with the median (cell 24). The criterion needs one. |
| table1-r2s-peran | partially_reproduced | 8 of 12 within 10% under both readings (cell 26). The red nucleus is about 40% too high. |
| table1-r2s-ordidge | reproduced | 27.39 against 26.70 over all voxels (cell 28). No substantia nigra voxel is in the GM mask, so reading (a) is empty. |
| table1-r2s-lower-than-literature | reproduced | 17 of 17 below the published values (12 of 12 where GM-only leaves gaps). Ratios 0.71–0.97 (cell 30). |
| fig4-r2s-increase-deep-nuclei | reproduced | All four structures, both hemispheres, every row (cell 32). |
| fig4-r2s-increase-cortex | reproduced | All lobes affected. Precentral 11.7% against at most 5.5% in any lobe (cell 34). |
| fig5-r2s-increase-regions | reproduced | All 8 slopes positive, with significant voxels in both hemispheres (cell 36). |
| r2s-increase-rate-range | reproduced | Reading (a): 0.0301–0.2217, 100% inside (cell 38). |
| suppfig1-r2s-peak-t | reproduced | 5.36–11.25 against 5.4–11.2 (cell 40). |
| fig6-r2s-decrease | partially_reproduced **[split]** | Part 1 holds (4706 against 66600 voxels). All five places show a decrease only with Juelich tracts plus the JHU callosum; the other 16 of 24 rows miss the CST or the callosum (cell 42). See B1. |
| r2s-mt-r1-decrease-coincide | reproduced | All three parameters fall in both tracts, and 78% of R2* decrease voxels also have an MT decrease (cell 44). |
| fig7-mt-decrease-white-matter | partially_reproduced **[split]** | Part 1 holds with Juelich tracts. Part 2 fails in every row, because parietal never beats both temporal and occipital (cell 46). The `not_reproduced` rows come from the JHU CST label (B1). |
| mt-decrease-mainly-white-matter | reproduced | WM 81383 voxels (13.4%) against GM 70283 (6.9%) (cell 48). |
| mt-decrease-cortex-thalamus | reproduced | All lobes, and thalamus 1599/1626 voxels. Medial and posterior shares are highest (cell 50). |
| fig8-mt-decrease-regions | reproduced | All 8 slopes negative, with significant voxels everywhere (cell 52). |
| mt-decrease-rate-range | reproduced | Reading (a): 0.00128–0.00309, 100% inside (cell 54). |
| suppfig2-mt-peak-t | reproduced | 5.39–13.98 against 5.7–13.9 (cell 56). |
| mt-genu-faster-than-splenium | partially_reproduced | The difference is significant in every row (p ≤ 0.007). The splenium rate is 0.0008–0.0011, never near 0.0005 (cell 58). |
| genu-not-splenium | partially_reproduced **[split]** | JHU outline: 46 MT and 44 R1 splenium voxels in the cited slices, all at \|x\| ≥ 16 mm. MT-map outline: none (cell 60). The criterion has no clause for this split. See B2. |
| fig9-r1-decrease | reproduced | Both optic radiations and the genu in every row (cell 62). The body has more significant voxels than the genu, so "primarily" is weaker for the genu. |
| r1-decrease-rate-range | reproduced | Reading (a): 0.00075–0.00155, 100% inside (cell 64). |
| suppfig3-r1-grey-matter | reproduced | Reading (a): thalamus 16.9%, next area 5.8%, peaks 5.32–10.91 (cell 66). |
| fig10a-pd-decrease | reproduced | All four structures, every row (cell 68). |
| fig10b-pd-increase | reproduced | Optic radiation and superior WM in every row (cell 70). |
| suppfig4-pd-grey-matter | reproduced | Largest increase 0.72%, largest decrease 95%, peaks 5.29–11.89 (cell 72). |
| pd-decrease-overlaps-r2s-increase | reproduced | All three regions share voxels. Overall, 39% of PD* decrease voxels also have an R2* increase (cell 74). |
| motor-cortex-iron-not-myelin | not_reproduced | 2786 precentral voxels (12.2%) show an MT decrease, lowest t −11.9 (cell 76). |
| demyelination-with-iron-only-red-nucleus | partially_reproduced | 146 voxels in the red nucleus and 2759 elsewhere, 4.1% of R2* increase voxels (cell 78). |
| hippocampus-no-r2s-increase | not_reproduced (marginal) | "Not reproduced when any is": one WM-mask voxel, t 6.18 against 4.98 (cell 80). GM only gives none. See B3. |
| nonlinear-mt-after-60 | reproduced | Steeper after 60 and a negative quadratic term in 4 of 4 regions, every row (cell 82). |
| nonlinear-r2s-putamen | not_reproduced | Quadratic p = 0.82–0.97. The early-age variant also gives p = 0.25 (cell 84). |
| scanner-negligible | reproduced | Largest share 0.058%, and 5 of 5 peak F within 10% (cell 86). |
| scanner-no-effect-maps | partially_reproduced **[split]** | Recorded TIV: one PD* WM voxel, F 28.222 against 28.210. Summed TIV: none (cell 88). |
| head-position-related-to-age | partially_reproduced | Rotation 0.166–0.172° per year matches and y is related to age. z is not (p = 0.36 and 0.72) (cell 90). |
| spinal-cord-area | blocked, data_missing | See below. |
| spinal-cord-area-men-women | blocked, data_missing | See below. |
| spinal-cord-area-no-age-decrease | blocked, data_missing | See below. |
| spinal-cord-r2s-increase | blocked, data_missing | See below. |
| spinal-cord-mt-no-decrease | blocked, data_missing | See below. |

**Blocked claims, checked in the archive.**
- I listed all 2368 files of snapshot 1.0.1 through the API. No file holds cord data.
- All 138 `T1w.nii` files are 1 byte, in 1.0.0 as well. The README says no raw data are provided.
- In the headers I sampled, the per-person maps and the 1.5 mm unmasked group mean start at z = −72 mm, above C2.
- `participants.tsv` has no cord measures.
- No part of the five claims can be tested.

**Counts.** The claims file has 42 claims. The notebook has sections for 37 and lists the other 5 as blocked.

## B. Problems

1. **[affects a conclusion]** Two tract outlines cover only part of the structure, and the notebook does not say so (`load_tracts`, `callosum_from_mt`; cells 4, 42, 46).
   - The JHU "CST" label spans only z = −55 to −22 mm, which is brainstem. The Juelich tract spans −24 to +79. This alone produces the `not_reproduced` rows of fig7 and the JHU CST zero in fig6.
   - The longer JHU variant is reported for R2* (0 voxels) but not for MT in cell 46.
   - The callosum drawn on the MT map is cut at |x| ≤ 5 mm, which produces its zero in fig6.
   - If such partial outlines are not accepted as readings, fig6 becomes reproduced.

2. **[affects a conclusion]** In genu-not-splenium (cell 60), neither outline is neutral.
   - The MT-map outline cannot see beyond 5 mm from the midline.
   - The JHU splenium reaches |x| = 29 mm. In the figure, its significant voxels adjoin the large optic-radiation cluster.
   - No significant voxel lies within 15 mm of the midline in the cited slices. The paper's visual statement may therefore hold even though the JHU count is not zero.

3. **[affects a conclusion]** The hippocampus result (cell 80) depends on a mask choice that the criterion does not list as a reading.
   - The notebook shows GM only and GM plus WM without saying which decides.
   - M3 and M4 test both masks, so I count the WM voxel. It lies 1 mm from the area's edge.
   - The other atlas resampling gives 16 WM voxels and 0 GM voxels. The result is a border effect, but it is not unique to one resampling.

4. **[affects a conclusion]** The red nucleus and substantia nigra come from FSL's Talairach labels, not the WFU toolbox file the paper used (`load_talairach`).
   - The source is disclosed. That the two label sets match in MNI space is assumed and never checked.
   - The red nucleus values (23.8 and 23.5 against 17.4 and 16.4) could reflect a different outline. This bears on table1-r2s-peran and on the red nucleus counts in cell 78.
   - Peran would stay partial unless the pallidum were also read from GM voxels.

5. **[does not affect a conclusion]** Voxels where any person's map is zero are dropped: 42877 WM voxels (7%) and about 24700 GM voxels (2.4%) (`load_maps`).
   - This is stated only in a docstring and a table column.
   - It is reasonable: the headers I checked are int16, for which SPM masks zeros by default.
   - Cells 18, 46, 48 and 66 still divide by the full mask, so their percentages are slightly low.

6. **[does not affect a conclusion]** Khalil age reading (a) gives 44 people, not the roughly 93 the criterion requires (cell 24). Only reading (b) is valid, and it also reproduces.

7. **[does not affect a conclusion]** In scanner-negligible, the statement says R2* differs in WM. Here the WM peak F is 25.00, below the 26.63 threshold, so there are 0 voxels against the paper's 2 (cell 86). The criterion tests only the peak F.

8. **[does not affect a conclusion]** Author choices not taken from the paper:
   - The Hofer and Frahm split of the callosum and the MT level of 1.5. Levels 1.4–1.6 were tried in cell 58 only.
   - The JHU "OR" label is the whole posterior thalamic radiation, not named as such in the notebook.
   - The paracentral lobule is counted as parietal.
   - A break at 35 years in the putamen variant.

9. **[does not affect a conclusion]** Reading (a) of fig5 and fig8 selects significant voxels and then tests their mean, which is circular. The criterion prescribes it, and reading (b) agrees.

10. **[does not affect a conclusion]** Head position assumes the flow-field qform holds the original scanner position (cell 90). The notebook does not show whether any origin was reset before segmentation. A reset would affect y and z but not the rotation slope, which matches the paper.

**Checks that passed**
- `Fit` matches statsmodels for the age and scanner t values.
- On synthetic noise smoothed at 6 mm, `Fit` estimates 6.1 mm. The family-wise error rate was 3.3% over 400 permutations of one data set, slightly conservative.
- Atlas affines, left/right orientation and the JHU and Juelich label indices are correct.
- Results derive from the loaded data; the typed-in constants are the paper's values and criteria.
- There is no train/test split, so no leakage.
- I found no place where the claims file misreads the paper.

## C. What I could not check

1. **The protocol's rule for split readings.** It decides fig6, fig7, genu-not-splenium and scanner-no-effect-maps. The protocol text would settle it.
2. **Whether `Vermis_1_2` is missing because voxels were dropped.** It has only 223 GM and 23 WM mask voxels, and its lowest MT t in GM is −5.05 against −5.36. Useful output: tested and dropped voxels per AAL area, and the count with zeros kept.
3. **Agreement of the Talairach labels with the WFU atlas.** Useful output: the red nucleus and substantia nigra outlines on the mean R2* map, and the Peran values after shifting or eroding them.
4. **Whether fig7 part 1 holds with a full JHU corticospinal tract.** Useful output: MT counts for `CSTlong_L` and `CSTlong_R`.
5. **Genu and splenium at an intermediate width.** Useful output: slopes and significant voxels with the outline cut at |x| ≤ 10, 15 and 20 mm.
6. **The paper's figures.** The images were not supplied, so the location of effects in Figures 6, 7 and 9 could not be compared directly.
