## A. Outcomes

Under rule M0 of the claims file, the outcome is the one all readings give. Where they differ, I adopt the best supported reading and mark the outcome as resting on an assumption. All imaging outcomes use 13 participants, not 14.

| Claim | Outcome | Reason |
|---|---|---|
| fig1a-ratings-matched | blocked (data_missing) | My query of snapshot 00003 (172 files) shows only T1, bold and events files plus top-level metadata, with no ratings. No part can be tested. |
| fig1b-appraisal-time | blocked (data_missing) | Events columns are onset, duration, Run, Trial and image (cell 11; I also read two events files). `duration` is on-screen time (about 5 s), not time to a button press. No part can be tested. |
| neurosynth-eleven-clusters | reproduced | Release 0.6 has exactly 1,000 studies with the term. With 26 neighbours there are 135 clusters, 11 of at least 100 voxels, and all 11 regions are present (cell 21). |
| table1-neurosynth-values | reproduced (assumption: downsampling and reclustering) | "Nearest, ties down, reclustered" matches all 11 sizes exactly, with peaks within 0.015 and z-weighted centres equal to one decimal (cell 23). The other forms pass 8, 5 and 0 of 11. M4 prefers the form closest to Table 1. |
| table2-social-regions | partially_reproduced (assumption: SPM-style normalization) | SPM style finds 5 of 9 regions (partial); FLIRT style finds 4 of 9 (not reproduced) (cell 25). I adopt SPM style: SPM8 is named, and all 10 Table 2 peaks lie on SPM's default grid against 0 on FSL's (cell 23). The result sits on the 5-region boundary. |
| table2-cluster-values | not_reproduced | 2 of 17 values (SPM) and 4 of 17 (FLIRT) are within 10%, and partial needs 9 (cell 28). The three largest clusters are still L OTJ, PCC and R OTJ. |
| fig2-map-overlap | partially_reproduced (assumption: significant clusters, SPM style) | Significant clusters overlap in 6 of 9 regions (SPM) or 4 of 9 (FLIRT); both amygdalae and R temporal pole are missing. At uncorrected p < .005 all 9 overlap. R IFG is 0 throughout (cell 30). The legend favours the cluster reading. |
| fig3-social-higher-all-rois | reproduced | Social is higher in 11 of 11 ROIs under every combination (cell 32). |
| fig3-bf-nine-of-eleven | partially_reproduced | In all 16 judged combinations, 7 of 9 ROIs have BF > 3 and 8 or 9 have BF > 1 (cell 34). R temporal pole (1.19 to 1.84) and R amygdala (0.38 to 2.35) never exceed 3. |
| fig3-no-credible-effect-ifg-ltp | partially_reproduced (assumption: downsampling and normalization) | R IFG is at or below 1 in 16 of 16 combinations. L temporal pole is in only 2 of 16, both FLIRT with linear downsampling, the least supported masks. The adopted value is 1.79 (cells 36, 38). |
| fig3-bayes-factor-values | not_reproduced | At most 2 of 11 values are within 10%, and at most 7 of 11 fall in the paper's band, in any judged combination (cell 38). Partial needs all 11 in band. |
| discussion-tpj-absent | blocked (methods_underspecified) | Neither the paper nor the archive defines a TPJ region or how it differs from OTJ. Significant voxels near it could be listed, but not judged. |

## B. Problems

1. **[affects a conclusion] Missing participant (cell 7).** The images of sub-04 are copies of sub-14's; I confirmed identical checksums in the archive listing. Excluding sub-04 is right. However, n = 13 lowers power, and the region count is at a grade boundary, so a shortfall is not clean evidence against the paper.
2. **[affects a conclusion] Normalization decides two grades (cells 25, 30).** It separates partial from not reproduced for table2-social-regions and for the cluster reading of fig2-map-overlap. The conclusions must say so.
3. **[affects a conclusion] Registration quality is never shown (`anatomy`, `warp_fit`, `affine_fit`, `coreg`).**
   - The code reimplements SPM and FSL rather than running them, and the "FLIRT style" fit uses least squares, not FLIRT's default cost.
   - There is no overlay or fit measure after normalization.
   - The failed regions (amygdala, temporal pole) are the ones most sensitive to misregistration and signal loss.
4. **[affects a conclusion] Poor ROI coverage (cell 32).**
   - In the adopted reading the analysis mask keeps 51/103 voxels in R amygdala, 49/74 in L amygdala, 95/195 in L temporal pole and 141/209 in R temporal pole.
   - The Bayes factors there describe partial ROIs.
   - The 0.2-threshold variant does not rescue the claims (still 7 of 9 above 3), but its voxel counts are not printed.
5. **[affects a conclusion] R fusiform is a weak hit (cell 25, SPM style).** It counts as found only because the R OTJ cluster reaches within 6 mm of the peak (z 3.12). The claims rule allows this, but it is the fifth region, so the partial grade depends on it.
6. **[does not affect a conclusion] The reclustering reading is the notebook's addition (cells 22, 23).** It is not in M4 and was judged on the table it was matched to. It uses 6 neighbours at 3 mm but 26 at 2 mm, and other connectivities were not shown. The exact match on 11 sizes makes chance implausible, and the Figure 3 grades are the same with the other masks, apart from L temporal pole under linear downsampling.
7. **[does not affect a conclusion] The "14 as deposited" variant double-counts one brain (cells 25, 28, 30, 34).** Block order is identical across participants, so sub-04 is nearly a duplicate of sub-14. Its higher counts (for example 6 of 9 regions) must not be used as support.
8. **[does not affect a conclusion] Whose images they are is an inference (cell 8).** Attributing them to sub-14 because it has five runs is reasonable but unproven. With a shared block order, it matters little.
9. **[does not affect a conclusion] Left-right mirroring is an inference (cells 9, 19).** The mirrored image fits better in 13 of 13, but by small margins (about 0.002 to 0.011 NMI). The T1 asymmetry correlations are weak (0.07 to 0.25) but all positive. Table 2's lateral peaks also favour it (mean z 3.78 against 3.18).
10. **[does not affect a conclusion] The adopted eigenvariate reading, "joint", is not argued for in the visible cells (cell 32).** The "separate" reading brings L OTJ closer to the paper (1.7e5 against 8.7e3; paper 5.8e5). Grades are the same under both.
11. **[does not affect a conclusion] Docstring error (`hrf`).** It says the gamma densities peak at 6 and 16 s; those are shape parameters, with peaks at 5 and 15 s. The function matches SPM's default form.

**Checks that passed**
- **Provenance:** results derive from loaded data. The typed-in numbers are the paper's values, used for comparison, for labelling and, under M4, for choosing the downsampling.
- **Bayes factor:** `anova_bf` agreed with my independent Monte Carlo version within 1% on four datasets.
- **Cluster FDR:** `group` gave a significant cluster in 12 of 225 null maps (5.3%), with smoothness estimated at 10.5 mm for a true 10 mm.
- **Preprocessing:** `slice_time`, `Realigner`, `affine_fit` and `ar1` recovered known values. `warp_fit` cut the residual from 3.0 to 1.2 mm.
- **Movement rule:** it drops 1 run of 1 subject, as the paper reports.
- **Leakage:** there is no train/test step.
- **Claims file:** I found no misreading of the paper's text. I did not check values it takes from the figure images.

## C. What I could not check

- **Normalization accuracy per participant.** Needed: T1 and mean functional outlines on the template for all 13, with a fit measure for each reading.
- **Whether amygdala and temporal pole losses come from signal dropout, field of view or misregistration.** Needed: a group coverage map with the ROI outlines, and ROI voxel counts at the 0.2 threshold.
- **Agreement with real SPM, FSL and BayesFactor.** Needed: one participant run through SPM or FSL, and one ROI through `anovaBF`.
- **How specific the Table 1 match is.** Needed: 3 mm reclustering with 18 and 26 neighbours, and for "ties up" and linear.
- **Significant voxels near the TPJ.** Needed: a list of cluster extents near the usual TPJ coordinates, for description only.
- **`docs/protocol.md` and `docs/archives/`.** Neither was in my directory, so I followed the task text and the claims file's account of the protocol.
- **Figure-derived values.** The figures are not in `paper/`, so I took the Figure 3 Bayes factors and Figure 2 label colours from the claims file.
