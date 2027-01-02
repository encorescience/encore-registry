# Verifier report, round 1: Song et al. (2023), ds004562 v1.0.4

My outcomes for the 30 claims are 26 reproduced, 3 partially reproduced, 1 not reproduced and 0 blocked. Numbers in brackets are notebook cell indices. Where the claims file names a best-supported reading (Harvard-Oxford atlas, at least one significant voxel), I judged on that one.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig4a-speed-by-context | reproduced | Day 2 gives 1.721 and 2.439 dots/s. Both values are within tolerance under all three readings [15]. |
| fig4a-day2-improvement | reproduced | Day 2 exceeds day 1 in every context (+0.017, +0.246, +0.146) and in the mean (+0.136). None of these is significant (p ≥ 0.095), and the test is not judged [17]. |
| fig4a-rotations-comparable | reproduced | p = 0.1886 and 0.9870, identical to the paper [19]. |
| fig4a-mirror-faster | reproduced | All four p-values equal the paper's, with mirror faster [21]. |
| fig4a-performance-above-zero | reproduced | The lowest 95% CI bound is 1.213 [23]. |
| fig4b-trajectories-follow-direction | reproduced | On day 2, every direction in every context has a share of at least 0.798, against the 0.5 cut-off [25]. |
| fig5a-erasing-activation | reproduced | All nine regions are found in all three contexts. Only the local-maximum reading with Harvard-Oxford gives partial, because DLPFC has no peak at -90 [29]. |
| fig5a-contexts-alike | reproduced | No region differs between contexts. Dice is 0.90 to 0.92 [31]. |
| fig5b-preparation-activation | reproduced | All eight regions are found, and 68% of the preparation voxels are also active in erasing [33]. ACC under AAL rests on 24 voxels. |
| fig5b-preparation-versus-erasing | reproduced | Against +90, voxels and largest t both fall in DLPFC, BG and cerebellum and rise in OP [35]. All three regions are still significant in preparation, contrary to the Discussion's stronger wording. |
| fig6-visual-direction-occipital | reproduced | OP has 4354 voxels and LOC 2329. 69% of the significant voxels are occipital [39]. |
| fig7-movement-direction-regions | reproduced | All nine regions are found, but SMG has only 16 of 4054 voxels. Only five of the nine survive pFWE < 0.01 [41]. |
| fig8-rotation-contexts-decoded | reproduced | All eleven regions are found, stable over seeds. Four survive pFWE < 0.01 [43]. |
| rotation-vs-mirror-no-whole-brain-result | reproduced | No voxel is significant. The smallest pFWE is 0.064 to 0.076 by seed, and 0.057 with the code's outlier rule, so the margin is thin [45]. |
| fig9-preparation-rotation-vs-mirror-op | reproduced | 2605 OP voxels at pFWE < 0.05, 1720 at < 0.01 [47]. |
| fig9-preparation-cerebellum-fdr | reproduced (to the letter only) | 7 cerebellar voxels at FDR < 0.05, and 1 to 49 across seeds [49]. See B1. |
| preparation-rotations-not-decoded | reproduced | The smallest pFWE is 0.754 [51]. |
| roi-op-rotation-vs-mirror-erasing | reproduced | t = 2.85 to 2.92 (p < 0.005) under all four readings, within 2.739 ± 0.27 and stable over seeds [55]. |
| roi-cerebellum-rotation-vs-mirror-erasing | partially_reproduced | t = 2.16, p = 0.022 on smoothed maps, and t = 1.65, p = 0.057 unsmoothed. Both are far from 3.98 ± 0.40 [57]. |
| fig10a-rotation-performance-negative-correlation | reproduced | All nine regions are found, also at pFWE < 0.01 [60]. See B2. |
| fig10b-mirror-performance-negative-correlation | reproduced | All thirteen regions are found under both covariate readings. 80% of the brain is significant, so the region list discriminates little [62]. See B2. |
| fig10-no-positive-correlations | reproduced | The smallest pFWE is at least 0.991 for the main rule and 0.964 for the code's rule [64]. |
| rotation-structure-regions | partially_reproduced | The readings split. Voxel by voxel, all four regions count, on only 15 to 55 voxels each. As whole regions, none does, since each has 2636 to 5172 voxels in the second map [68]. |
| ppa-distinguishes-angle-without-correlation | not_reproduced | Both regions are decoded, but both also hold negative-correlation voxels (SPL 904, precuneus 63). This holds for every seed and both atlases [70]. |
| rotation-decoding-regions-mostly-correlated | reproduced | 11 of 11 regions under the best-supported reading. The voxel share is 0.41, which would fail [72]. |
| four-direction-decoding-not-correlated-rotation | reproduced | The smallest one-sided p is 0.571. It is also within the paper's bounds [76]. |
| bold-not-correlated-rotation | reproduced | The smallest one-sided p is 0.266. At +90 this does not meet the paper's own "p > 0.5", which the criterion does not judge [78]. |
| mirror-alternative-explanations-absent | reproduced | No significant cluster in either test, either direction, either mask or the code variant [80]. |
| context-regions-overlap-visual-movement | partially_reproduced | The voxel share is 0.257, which fails and barely exceeds the 0.240 an unrelated map would give. The region share is 19 of 19, which passes [83]. |
| movement-regions-match-activated-regions | reproduced | All six regions are found in both maps [85]. Outside the occipital lobe, only 25.5% of movement voxels are active, against 34.7% of all voxels. |

The paper states chance as 50%, and the notebook uses 50%. For four directions it uses 25%, as the claims file says.

## B. Problems

1. **[affects a conclusion] The cerebellar FDR region is not a stable or separate finding** ([49], `tfce_test`, `fdr_bh`).
   - The 7 voxels lie at z = -18 and -16 mm, in one cluster with the 3459-voxel occipital region. They look like its edge crossing an atlas border.
   - With 5000 permutations over 235,765 voxels, the FDR cut admits only voxels exceeded in at most 2 permutations. That explains the swing from 1 to 49 voxels by seed.
   - It also explains why FDR gives fewer voxels than pFWE (3459 against 3620).
   - 2 to 3 cerebellar voxels also pass pFWE, which the paper does not report.
   - `fig9-preparation-cerebellum-fdr` and `roi-cerebellum-rotation-vs-mirror-erasing` both rest on this region.

2. **[affects a conclusion] The Figure 10 accuracies mix block identity with context** ([60], [62], [66]).
   - This is the paper's own method, correctly followed, so the outcomes stand but their meaning is weak.
   - I ran `decode` on synthetic betas with only block-specific signal and no context signal. The "same blocks" maps gave +0.36 above chance, and the held-out maps gave about 0.
   - The notebook's real values are 0.27 and 0.03 to 0.04. With held-out blocks, Figure 10A has 0 significant voxels and Figure 10B has 1216, down from 188,774.
   - The conclusions should carry this caveat for both Figure 10 claims and the claims that depend on them.

3. **[affects a conclusion] The null result for rotation against mirror is close to threshold, and two open choices were not varied** ([37], [45]).
   - TFCE height and extent parameters and variance smoothing were run only at the standard values.
   - The covariate was computed only with outlier trials left out. The pinned code does the same, but the Methods do not say so.
   - With pFWE at 0.057 to 0.076, either choice could change the outcome.

4. **[affects a conclusion] "At least one voxel in the region" is a weak test when maps are large** ([41], [43], [60], [62], [83]).
   - The maps cover 16% to 80% of the brain, and the Figure 6 and 7 maps together touch all 19 named regions. The region reading of the overlap claim therefore could not fail.
   - The rule comes from the claims file and is applied correctly.

5. **[does not affect a conclusion] The code-rule FDR variant cannot be interpreted** ([37], [49]).
   - It used 1000 permutations, so the smallest possible p is about 0.001. At least 4,700 voxels would have to reach that minimum before any could pass FDR.
   - The printed "0 voxels" is a resolution limit, not evidence against the cerebellum.

6. **[does not affect a conclusion] "All ROIs" is a single region here** ([74], [76], [78]).
   - The Figure 10A map is one cluster of 87,705 voxels, 37% of the brain. The paper's wording implies several ROIs.
   - The criterion is met, but averaging over so large an area makes a local correlation hard to detect.

7. **[does not affect a conclusion, as far as I can tell] Preprocessing differs from the Methods** (`reslice`, `normalise`, `process`).
   - There is no unwarping, although the Methods state it.
   - ANTs replaces SPM's unified segmentation, and cubic interpolation replaces 7th degree.
   - The activation model is fitted on unsmoothed native images, and the contrasts are then normalised and smoothed.
   - The first three are marked DIFFERS in the module. The notebook cells I was given do not list any of them, so they must appear in the attempt's deviations.

8. **[does not affect a conclusion] The BOLD test uses a smaller mask than the criterion** ([80]). The Figure 10B mask is intersected with the group activation mask, giving 165,089 of 188,774 voxels. This is not stated.

9. **[does not affect a conclusion] `context_pairs` in `designs` is dead code.**

**Checks that passed**
- **Designs:** all 12, 12, 8 and 16 pairs satisfy the paper's constraints, with no block shared between training and test in the cross-validated sets. The rotation-against-mirror pairs match the pinned code line by line.
- **Classifier:** the SVM disagreed with scikit-learn in 1 of 8000 predictions.
- **Decoding:** pure noise gives chance in all maps, within about 0.015.
- **TFCE:** it matches brute-force integration to 0.03%.
- **Group tests:** t values, including permuted ones, match least squares. False-positive rates were 4.3% (Freedman-Lane) and 4.1% (sign flips).
- **Cluster inference:** 13 false positives in 448 null simulations (2.9%), and smoothness was recovered (12.2 mm against 12).
- **Preprocessing and GLM helpers:** slice timing, GLM betas, FDR and realignment up to 15 mm were all correct on synthetic data.
- **Scaling:** using all data, test included, follows the paper's code and uses no labels.

**Claims file:** I found no misreading of the paper in the passages I checked. The 13 code scripts I opened agree with its description of the outlier rule, screen centres, model settings and covariate.

**Blocked claims:** there are none. The archive lists 192 files and 6.48 GB for version 1.0.4, matching the notebook, and 1.0.4 is the latest snapshot.

## C. What I could not check

- **Motion correction in the worst subjects.** Subjects 12 and 14 show maximum displacements of 17.4 and 12.9 mm. Motion traces, or each volume's correlation with the first after realignment, would show whether these are real or failed fits.
- **Registration per subject.** Only a group mean image and a T1 correlation (0.72 to 0.82) are shown. Per-subject overlays of the functional image on the template would settle it, especially at the border between OP and cerebellum.
- **Influence of high-motion subjects.** Subjects 12, 14 and 18 have 145 to 228 outlier scans. Group results without them would show whether the near-threshold null and the Figure 10 correlations depend on them.
- **Cerebellar FDR.** A run with 50,000 or more permutations, and the cerebellar result with voxels next to the occipital lobe removed, would resolve B1.
- **Equal outlier counts.** Cell 25 reports exactly 701 outlier trials on both days. The code indexes the days separately and the per-direction shares differ, so I read it as coincidence. A per-subject table for day 1 would confirm it.
- **Region labels against the paper's figures.** Only the legends were available.
- **The ANTs step, the real-data fits and the atlas files.** I did not run these, as the data were not to be downloaded.
