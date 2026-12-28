# Verifier report, round 1: Perrenoud et al. 2022 (Dryad 37pvmcvp1, version 184668)

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| histo-gad-fraction-hilus | reproduced | Readings a, b and c give 40.28, 40.14 and 38.59% (claim 40 ± 4). The result also holds with the slices as deposited (cell 17). |
| histo-neun-even-gad-subgranular | reproduced | The edge-to-centre ratio is 3.07 for GFP and 1.02 for NeuN, inside 0.8 to 1.25. All variants agree (cell 19). |
| histo-pv-fraction | partially_reproduced | No listed reading gives both fractions: GCL is 35.1 to 36.2% (claim 43 ± 4.3) and hilus 14.6 to 16.9% (claim 22 ± 2.2). As deposited, a and b pass for GCL only. The border concentration holds, 173 against 30 cells/mm² (cell 21). |
| histo-som-deep-hilus | reproduced | All three values are in tolerance under a, b and c with either bin numbering. Pooled values are 81.2, 25.7 and 7.9% (cell 23). |
| histo-nos1-npy-fraction | reproduced | All four fractions are in tolerance under every reading. Profile correlations with GFP are 0.96 and 0.90 (cell 25). |
| histo-rostrocaudal | partially_reproduced | The CR half fails and is reversed: rostral 111, median 252, caudal 294 cells/mm². The NOS1 half holds: caudal 76, against 113 rostral and 143 median (cell 27). |
| histo-vip-rare | reproduced | a is 2.63% and b is 3.35%, both under 4%; c is 4.37%. One reading suffices, but this rests on 22 VIP cells in 3 mice (cell 30). |
| hilus-sample-composition | reproduced | Reading (a) gives 96 cells, CR 60.42%, CCK 56.25%, and 2 of 147 with VIP. Taken literally ("VGluT1 = 1"), the count is 119 (cell 33). |
| hilus-51-gabaergic | reproduced | 51 rows have GAD = 1 (cell 35). |
| fig2abc-three-clusters | reproduced | k = 3, one cell reassigned, mean silhouette 0.2936, no negative values (minimum 0.0039) (cell 37). |
| fig2d-pca | reproduced | PC1 + PC2 explain 36.65%. Separations are 4.97 and 4.26 for cluster 1, against 2.87 for clusters 2 to 3 (cell 39). |
| fig2e-scrambling | partially_reproduced | Ten electrophysiological parameters are significant with every seed, and they match Script2's set. The exact marker set appears with 2 of 5 seeds, including the claim's own; two seeds add CCK, and one adds CCK and loses VGluT1 (cell 41). On the claim's own seed alone it would be "reproduced". |
| fig2f-parameter-subsets | reproduced | Reassignments are 0, 14, 12, 15 and 5. Silhouettes are 0.234 and 0.104 under reading (a) at the Thorndike count (cell 43). |
| fig3a-cluster1-mossy-like | partially_reproduced | The 7 cells and all three detection rates match. In the cluster's own cells, RMP is −53.0 mV and D1 is 1.155 ms, both out of tolerance. RMP is lower than cluster 2 (−43.7 mV, p = 0.0099), the reverse of the claim. D1 above cluster 2 holds (p = 0.040) (cell 45). |
| figs6-cluster1-with-glutamatergic | reproduced | 6 of 7 cluster 1 cells, and none of clusters 2 or 3, fall in the glutamatergic branch (cell 48). |
| fig3a-cluster2-som-npy | partially_reproduced | The 14 cells and 100% NPY and SOM match. All five electrophysiological means are out of tolerance in the cluster's own cells. Asat is lower than cluster 3 (25.2 against 38.9 Hz, p = 0.045), the reverse of the claim (cell 50). |
| fig3a-cluster3-heterogeneous | reproduced | 30 cells; CCK 53.3, NPY 33.3, PV 30.0 and NOS1 30.0% (cell 52). |
| s1table-no-marker-association | reproduced | 0 of 30 directed pairs are below 0.05 (minimum 0.091). I compared the output with the S1 Table worksheet and it matches, including the SOM row once computed as Matlab does (cell 54). |
| fig3e-correlational-structure | reproduced | Reading (a) gives p = 0.064, <0.001 and 0.346 for clusters 1, 2 and 3. Cluster 1 is borderline (0.0525 to 0.064 across seeds, n = 7) (cell 56). |
| cortex-sample-268 | reproduced | 300 − 32 = 268 (cell 58). |
| fig4ab-cortex-four-clusters | partially_reproduced | All 16 values match at 4 clusters. The Thorndike count is 2, not 4 (cell 60). |
| figs8-rmp-csat-bias | reproduced | RMP and Csat have p ≤ 2.3e-6 and rank 1 and 2 in all four sets, so readings a, b and c all hold (cell 62). |
| figs8-twelve-differences | reproduced | 12 of 21 parameters have p < 0.05 (cell 64). |
| fig4c-projection | partially_reproduced | Hilar cluster 2 is 14 of 14 in cortical 1 or 2. Cluster 3 shares are 17, 37 and 20% in cortical 2, 3 and 4. The "no marker separates" condition fails: PV on PC1, p = 0.0465 under P(a). Under P(b), PV and NOS1 both fail (cell 66). |
| fig4d-pc1-misaligned | reproduced | The cosine is 0.176 with p = 0.0001 (0 to 0.0002 across seeds) under P(a). P(b) agrees (cell 68). |
| pc1-variance-explained | reproduced | Hilar 23.37% and cortical 22.09% under P(a) with cortical scaling (cell 70). |
| fig5-mahalanobis | reproduced | Under P(a) the distances are 2.57, 3.05, 4.77, 4.00 and 3.90. All six observed distances exceed the null maximum (cell 72). |
| fig5bc-centroid-axis | reproduced | All five markers have p ≤ 1.0e-5 under P(a), and P(b) agrees. The AUCs also exceed the random-split 95th percentile (cell 74). |

**Counts:** 28 claims: 22 reproduced, 6 partially reproduced, none not reproduced, none blocked.

The criteria for histo-pv-fraction, histo-rostrocaudal, both fig3a cluster claims and fig4c-projection define no "partial" level. I used it where separate parts of the claim clearly hold and others clearly fail. A strict reading of those criteria gives not_reproduced.

**Blocked claims:** the notebook treats none as blocked. Dryad's API lists four files for this version, and their SHA-256 digests equal those in the notebook.

## B. Problems

1. **[affects a conclusion]** *Cell 41, fig2e-scrambling.* The marker set depends on the seed. For the claim's own seed, the margins are −0.0008 (VGluT1) and +0.0003 (CCK). Any outcome must state that only 2 of 5 seeds give the exact set.

2. **[affects a conclusion]** *Cells 45, 46 and 50, the two fig3a cluster claims.* The paper's printed electrophysiological values match only Script2's indexing.
   - I confirmed in Script2 that `db2Data(in1CluKM == iClu, iPar)` applies a 51-cell mask to the 147-row matrix.
   - Only 10 of those first 51 rows are GAD cells. Of the rows averaged, 2 of 7 (cluster 1) and 3 of 14 (cluster 2) have GAD.
   - The variant gives RMP −51.14 ± 1.53 (p = 0.035), D1 1.298 ± 0.078 (p = 0.040) and all five cluster 2 means.
   - This is an error in the paper's code, not in the notebook. It must not be used to call the claims reproduced.

3. **[affects a conclusion]** *Cell 66, fig4c-projection.* The failing condition is one uncorrected p of 0.0465 among eight tests, and SOM is tested on a single cell. The criterion sets this rule, so the notebook is right to apply it, but the failure is weak evidence against the paper.

4. **[does not affect a conclusion]** *`COPIES`, `SWAPPED`, cells 5 to 9.* Dropping four repeated slices and exchanging the PV br7_r columns are the author's own corrections, not in the paper or the claims file.
   - They are stated, well evidenced and shown beside the deposited data. After the swap, bin areas agree to 2e-6.
   - No histology outcome changes either way.
   - The paper's PV values (43 and 22) appear only as 42.69 and 22.03, using the deposited, swapped table and the workbook's position average (reading d). Reading d is not an allowed reading and is correctly labelled a variant.

5. **[does not affect a conclusion, as far as the outputs show]** *Cells 3 and 21, `used`.* Six further PV tables, present in both sheets, are listed but left out because they are not in the workbook's sums. Their PV fractions are never shown. PV also has 8 mice where the legend says 7; from the per-mouse values, dropping any one mouse cannot bring the hilar mean above about 15.3%.

6. **[does not affect a conclusion]** *Cell 7.* The count and density sheets disagree in 33 of 141 slices, and two NeuN slices contain a reversed column. This is disclosed. It weakens reading c and the density-based claims.

7. **[does not affect a conclusion]** *Cell 27, CR.* GFP-positive CR cells are densest rostrally (25.5, 17.4 and 15.5 cells/mm² for rostral, median, caudal), unlike all CR cells. The criterion fixes all CR cells, so the outcome stands, but the contrast is worth reporting. Cell 28's bin areas argue against swapped position labels in the CR sheet.

8. **[does not affect a conclusion]** *Cell 56, fig3e.* Two variants contradict the claimed absence: cluster 1 on six classical markers (p ≈ 0.012) and cluster 3 on all 24 parameters (p < 0.0001). The criterion judges on reading (a) alone. With n = 7, cluster 1's non-significance is weak evidence of absence.

9. **[does not affect a conclusion]** *Cells 11 and 48.* CL512 and CL522 share 12 of 16 electrophysiological values. Removing either moves the figs6 result from 6 to 7 of 7, so the exact match is fragile. Cell 12 also finds 25 hilar cells with VGluT1 as their only marker, despite the paper's two-marker rule.

10. **[does not affect a conclusion]** *`mahalanobis_test`, `pc1_angle_test`.* Both follow the paper's code, but the procedure is anti-conservative. In 80 synthetic same-population draws (8 parameters, 300 resamples), 21% and 25% had p < 0.05. The observed Mahalanobis distances lie far beyond the null, and the cosine is far below its median. The notebook does not mention this.

11. **[does not affect a conclusion]** *Cell 74.* The rank-sum test is circular, because the axis is fitted to the group difference. The notebook says so and adds a random-split comparison, which the results pass.

12. **[does not affect a conclusion]** *Claims file header.* The author list (Lambolez, Cauly) is wrong. The Zenodo record gives Perrenoud, Leclerc, Geoffroy, Vitalis, Richetin, Rampon and Gallopin, as the notebook does.

13. **[does not affect a conclusion]** *Cell 15.* The notebook blames the README for swapping the msat and Csat descriptions. The paper's Methods has the same swap (msat as "Maximal steady state frequency", Fmax as "Late adaptation").

**Code checks that passed**
- I read `hilus.py` against Script1, 2, 3, 4 and 6 and the utilities. The Thorndike count, size ordering, batch k-means, scrambling rule, subset mapping, association test, PCA permutation test, angle test, Mahalanobis test and centroid projection all match.
- On synthetic data, `silhouette`, `thorndike`, `ward_labels` and `association` agreed with independent calculations. `scramble` flagged three signal columns and not the noise column. `pca_perm_test` had 3% false positives in 60 null runs.
- I found no hard-coded results. There is no train/test split, so leakage does not arise.

## C. What I could not check

- **Workbook parsing in `load_histology`** (region order, column mapping, which tables count as `used`). I did not open the data. A printout of one raw table per marker beside its parsed rows, and the workbook's own summary cells beside reading d, would settle it.
- **The six unused PV tables.** PV fractions with them added or substituted would show whether they matter.
- **How often fig2e gives the exact marker set.** VGluT1 and CCK margins over many more seeds, or with 10,000 or more permutations, would replace the 2-of-5 estimate.
- **Matlab's own output.** Nobody ran the original scripts. Agreement is by code reading and matching printed values.
- **Figure-only content** (S1 to S9 images, Fig 4D cosine). The text gives no numbers for these, so I could not compare them.
