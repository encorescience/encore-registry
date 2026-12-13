I've corrected 10 claims and the file is ready for an attempt (`ready: true`). It has 32 claims, and the checker still reports 0 problems after my edits:

`claims/chehade-2026.yaml: 32 claims, 32 quotes, 15 statistical values, 0 problems`

I checked the claims against the paper text, the legends, the Supplement and the paper's Zenodo deposit (version 20213678: the Source Data Table, the R and MATLAB code). I also read the TH quantification protocol the Methods cite. The statements, sources, quotes, p-values and expected values match the paper and its Source Data Table, and every main finding has a claim. Nothing was committed.

**Changes, by claim**
- **supp3-pairwise-correlation-unchanged:** the file said only IT cells had uncorrected p below 0.05 in the Source Data Table. CSp non-reaching cells do too (p = 0.036 and 0.034); I listed them all. The deciding BH correction is not named by the paper, so I marked the outcome as resting on that assumption.
- **fig5-stable-csp-fraction:** the Source Data Table holds the tracked cells' categories. Only reading (a) reproduces the paper's 4% and 10% (6/146 and 16/146), so it is now the reading judged and the others are variants.
- **fig5-fleiss-kappa:** complete cases reproduce the paper's values (0.273 and 0.114) and are now the reading judged. The MitoPark tolerance of 0.01 excluded the 0.114 behind the paper's "0.1", so I set it to 0.05.
- **fig6-seven-functional-clusters:** I removed a 0.01 silhouette margin that nothing in the paper or code gives.
- **fig6fi-cluster-proportions:** the code runs its Fisher age-pair tests per cell type. I said so and kept the pooled version as the main one, as in Fig. 6F-I.
- **fig7a-reach-decoding-accurate:** the file required every mouse above 0.5, which the paper's own data fail (0.44, 0.49, 0.5). It is now judged on the group means against the paper's range of 0.75 to 0.83.
- **fig7b-more-pcs-for-85-percent:** I replaced an invented "significant at three or more ages" rule with the group-effect test the code uses.
- **supp6a-weight-variability-no-difference:** the code models log(SD), not SD; corrected.
- **supp1i-striatal-th-loss:** the region of interest was called a "standard choice". The cited protocol fixes 150 x 150 rectangles and mean gray value, so I added that. Rectangle placement and how the two hemispheres are averaged are named as open.
- **supp1df-lens-position-matched:** I noted that the Source Data Table lists each mouse's lens coordinates.

**Still open**
- **Two absence claims conflict with the paper's own numbers.** For supp3 (pair correlations) and supp6a (weight variability), the Source Data Table shows significant results at the paper's stated p < 0.05. An attempt cannot match both the paper's words and its numbers.
- **Peri-event analysis:** the classification statistic and the magnitude and variability measures stay open between the listed readings. There is no code for them in the deposit.
- **Lens position:** the paper names no test, so the two readings stand.
