**A. Outcomes** (43 claims: 28 tested, 15 blocked)

Outcomes are for run 0, the claim's own seed. "x of 5" counts the seed runs that reach "reproduced".

| Claim | My outcome | Reason |
|---|---|---|
| neuron-and-pair-yield | reproduced | Under the inclusion flag there are 802 neurons, 115–221 per session, and 68,579 pairs (cell 16). Reading (b), at least 3 spikes/s, gives 284 neurons and fails. The criterion needs only one reading. |
| simple-complex-counts | reproduced | The stored `MI_max` gives 236 and 566 (cell 18). This checks a deposited value, not a recomputed F1/F0. |
| fig1d-significant-ccgs | reproduced | 10,246 pairs (14.94%), 755–3,022 per session. All five session counts match exactly (cell 20). |
| table2-inhibitory-ccgs-rare | reproduced | 10,246 peaks and 136 troughs at 7 SD, 18,739 and 603 at 5 SD, all exact (cell 22). |
| fig2b-lag-grows-with-distance | reproduced | Slope 1.292 ms per 500 um, r_s 0.417, p ≈ 0 (cell 26). |
| fig2c-efficacy-decays-with-distance | reproduced | Half-decay 153.6 um, r_s −0.343 (cell 28). Only the part above the offset halves; the fitted curve never reaches half its value at zero. |
| fig2s1-s2-distance-every-session | reproduced | Signs hold in all five sessions. The largest p is 3.1e-7, for session 4 efficacy (cell 30). |
| fig2s3-distance-within-and-between-layers | reproduced | r_s is 0.215 and 0.329 for lag, −0.257 and −0.173 for efficacy, all p < 1e-5 (cell 32). In M2 alone, the between-layer efficacy correlation is +0.165. |
| distance-matching-is-close | reproduced | 5,078 of 5,123 matched pairs, 99.12% (cell 34). |
| fig4a-four-clusters-chosen | reproduced | Silhouette is highest at k = 3 (0.526, against 0.492 at 4), and at k = 3 in all five runs (cell 38). |
| fig4-four-classes | partially_reproduced | The sharp, forward and reverse classes are as described, with median lag 3 ms. The broad template has 0.049 before zero and 0.071 after, about 45% more on one side, which I do not call "about equal" (cell 41). 2 of 5. |
| class-sizes | not_reproduced | 2,212 sharp pairs against 1,408. Asynchronous 8.09% (lower limit 8.1) and synchronous 6.85% (upper limit 6.6) both miss (cell 44). 2 of 5. |
| class-peak-efficacies | reproduced | Medians 0.0208, 0.0191, 0.0140, 0.0145, all in tolerance and in order (cell 46). 5 of 5. |
| fig5a-async-pairs-farther-apart | reproduced | Medians 94 and 166 um against 444 and 390 um; all four p < 1e-100 (cell 50). |
| fig5a-broad-farther-than-sharp | reproduced | 157.5 against 94.0 um, p = 6e-29 (cell 52). |
| fig5s1-classes-differ-across-layers | reproduced | Undirected p = 2e-301 (cell 54). |
| fig5c-within-vs-between-layers | not_reproduced | Forward is 0.248, below its 0.261 limit. Broad is 0.488 with p = 0.22 (cell 56). The qualitative pattern holds. 2 of 5. |
| table1-layer-effect-beyond-distance | not_reproduced | Only the asynchronous effect holds. Sharp has p = 0.047 and broad p = 0.32 (cell 59). Fragile, see B1. 2 of 5. |
| table1-distance-effect | reproduced | −0.0043, −0.0017 and 0.0041 per um, all significant and in tolerance (cell 61). It also passes on the draw of cell 59. 3 of 5. |
| cell-type-pairings | reproduced | 5.24, 63.00 and 31.76%, p = 1e-152 (cell 63). |
| fig5d-simple-leads-complex | partially_reproduced | Forward 898 against reverse 873. Reading (a) gives p = 0.55 and reading (b) p = 0.0012 (cell 65). 3 of 5. |
| fig6b-sharp-within-input-layers | partially_reproduced | 4c-alpha and 4c-beta meet every condition. The 6 with 6 pairing has p = 0.25 (cell 69). 2 of 5; run 4 fails. |
| fig6c-no-class-dominates-4ca-4cb | reproduced | p = 0.17 with n = 114 (cell 71). This is a non-significant result in a small sample, not evidence that the proportions are equal. |
| input-layer-pair-distances | reproduced | 106.0 and 80.8 um over significant pairs (cell 73). Over all pairs, 140.7 and 98.2 um fail. |
| fig6d-layer6-leads-4c | reproduced | Forward is highest in both pairings, p = 8e-16 and 1e-9, with sharp significantly lower (cell 75). 5 of 5. |
| fig7b-forward-into-layer23 | partially_reproduced | Forward is highest in all five pairings. The 4c-alpha p is 0.00219 against a level of 0.00208 (cell 77). 4 of 5. |
| fig7c-synchronous-within-layer23 | reproduced | p = 3.9e-5. Sharp 14.0% and broad 13.7% exceed 10.5 and 10.9%; sharp against broad p = 0.78 (cell 79). |
| async-ccgs-mostly-narrow | reproduced | Reading (a) gives 82.8% and (c) 78.3%, both in tolerance. Reading (b), 77.0%, narrowly misses the 77.4% limit (cell 81). |
| signal-correlation-means; fig3a; fig3c; fig3d; fig3cd; fig3s1-s2; fig3e; fig3f; fig3-matched-correlations-smaller; glm-peak-lag; glm-peak-efficacy; fig5b-async-pairs-less-similar; fig5b-broad-more-similar-than-sharp (13 claims) | blocked (metadata_insufficient) | The deposit has no per-trial stimulus labels (cells 4 and 7). The paper's code reads `data.conditionID`, which was not deposited. |
| fig1b-contacts-per-neuron | blocked (data_missing) | No waveforms, contact lists or contact counts. |
| double-counted-spikes-rare | blocked (data_missing) | Only 1 ms bins; the claim needs a resolution of 0.167 ms. |

**Archive check for the blocked claims.**
- The Dryad API lists seven files for version 205977: README.md, README.pdf and session_1 to session_5.mat. It is the only version listed. The digests match those in the notebook.
- No separate label, waveform or spike-time file exists. From the deposit alone, no part of the 15 claims can be tested.
- The authors' code repository does hold per-neuron tuning averaged over trials. The notebook uses it in cell 89 as a non-deciding comparison, and labels it that way.
- With that tuning, the Figure 3 and regression values agree with the paper. That is recomputation from the authors' processed output, so "blocked" is right for this dataset.

**B. Problems**

1. **[affects a conclusion]** `table1-layer-effect-beyond-distance` turns on the random direction draw alone (`draw`, cells 42, 59, 61).
   - Both Table 1 claims concern the same regressions, but each uses its own draw.
   - With identical run 0 clusters, the draw in cell 59 gives sharp p = 0.047, so not_reproduced. The draw in cell 61 gives sharp p = 0.148 with the asynchronous effect holding, so two of three outcomes hold and the result is partially_reproduced.
   - The report should say this outcome is not stable.

2. **[affects a conclusion]** Outcomes that depend on the clustering vary with the t-SNE seed (cells 36–81).
   - Agreement of the other runs with run 0 is only 0.61–0.87 (cell 41).
   - Seven claims fall short in run 0: four-classes, class-sizes, 5c, Table 1 layer, 5d, 6b and 7b. Each is reproduced in at least two other seeds.
   - With the authors' stored clusters, all of them are reproduced (cell 92).
   - These shortfalls should be attributed to the substitute t-SNE and its random start. They are not evidence against the paper.

3. **[affects a conclusion]** The 0.1 imbalance limit for the broad class is the author's own (`judge_classes`, cells 39–41).
   - It is stated as an assumption, and other limits are shown. At 0.2, run 0 becomes reproduced.
   - The text says the limit was "fixed before the classes were seen". Cell 35 says earlier versions of the analysis were run, so this cannot be verified.

4. **[affects a conclusion]** Some run 0 outcomes sit at a threshold: 7b (0.00219 against 0.00208) and forward in 5c (0.248 against 0.261). Each uses one direction draw per clustering, so draw noise and clustering noise cannot be separated.

5. **[does not affect a conclusion]** The t-SNE settings were changed after a first version gave a silhouette peak at six clusters (cell 35).
   - This is disclosed, but the first version's output is not shown.
   - MATLAB's documentation does state exaggeration for 99 steps and a (1+d²)⁻¹ kernel, and the criterion asks for the documented defaults. The change is therefore justified, though fig4a depends on it.

6. **[does not affect a conclusion]** Cell 90 says the values match the paper "to the printed digits". The signal-correlation coefficient for lag is −0.3776, which rounds to −0.38, not the paper's −0.37. It is within tolerance.

7. **[does not affect a conclusion]** Cell 8 says the correlation at a lag of 144 or 432 trials is not the largest "in any session". Lag 432 was not computed for session 4 (NaN, 720 trials).

8. **[does not affect a conclusion]** The double-counting "upper bounds" (`near_coincidences`, cell 95) are not strict bounds on the paper's count. They use binarised bins and only the deposited 1.1 s trial segments, not necessarily the full recording. The notebook decides nothing from them.

9. **[does not affect a conclusion]** 590 of the 802 included neurons fire below the 3 spikes/s minimum stated in the Methods (cell 10). This is a discrepancy between paper and deposit, and the notebook reports it properly.

10. **[does not affect a conclusion]** The partial rule for `fig5c-within-vs-between-layers` in the claims file ("when the first three hold") is ambiguous. I read it, as the notebook does, as tolerance and p for sharp, forward and reverse. If it meant only the p-values, run 0 would be partial.

**Checks that passed**
- On synthetic data, `normalised_ccg` matched a brute-force calculation, and `jittered` preserved spike counts and the trial-averaged response.
- A planted +3 ms lead was recovered with the right sign.
- `silhouette_sq` equals scikit-learn's value.
- `MatlabTSNE` does run 99 exaggeration steps with one degree of freedom.
- `layer_index`, `fit_exponential`, `name_classes` and the width functions behaved as intended.
- Against the code at commit 39dda9d, these match: flanks, significance rule, layer borders, width rule, quantile filter, the 0.05/24 level and the chi-squared layouts.
- Every quote in the claims file is in the paper text. I found no misreading of the paper.
- There is no training and test split, so leakage does not arise.

**C. What I could not check**

- **Dryad README.** Its download needs a token (401), so I could not confirm the notebook's statements about it: onset at sample 100, layer codes, depth direction. Printing the README text in the notebook would settle this.
- **Loading.** I did not open the .mat files. The field list and shapes come from cell 4.
- **Figure-only values.** The claims file cites numbers read from figure panels, such as the Figure 4c percentages and pair counts. I had only the text.
- **Draw noise against clustering noise.** For 5c, Table 1, 5d, 6b and 7b, a table of outcomes over many direction draws with the run 0 clusters fixed would have let me separate them.
- **Equivalence to MATLAB's t-SNE.** The final KL divergence of each run, and of the stored embedding under the same affinities, would show whether run 0 is a poorer optimum.
- **The first t-SNE version.** Its silhouette table would let me verify the account in cell 35.
