## A. Outcomes

My outcomes use the adopted readings. The claims file has 23 claims. I get 7 reproduced, 13 partially reproduced, 3 not reproduced and 0 blocked. Cells in the reasons are fig2 notebook cells down to `suppression-diminishes-with-delay`, and fig4 notebook cells from `layer2-pca-307` on.

| Claim | Outcome | Reason |
|---|---|---|
| fig2a-new-immediate-faces | partially_reproduced | UN-UI runs 200–1500 ms, as reported. FN-FI starts at 260 ms (allowed 200 ± 20), and the weaker outcome counts (cell 24). With the authors' epochs it is reproduced. |
| fig2a-new-immediate-scrambled | partially_reproduced | Measured 280–1060 ms. The offset matches the figure (1060), but the onset is outside 360 ± 36 under every reading (cell 26). |
| fig2a-new-immediate-familiar-over-unfamiliar | partially_reproduced | 680–800 and 900–1000 ms. The onset is within tolerance, but the offset of 1000 is outside 1220 ± 122 (cell 28). |
| fig2a-new-immediate-faces-over-scrambled | partially_reproduced | F>S starts at 420 ms (reported 240). U>S starts at 280 ms and its last interval ends at 1500 ms (reported 960) (cell 30). |
| fig2a-new-delayed-familiar | partially_reproduced (fragile) | 680–740 and 840–900 ms; the offset misses 1160 ± 116. There is no cluster in seed 4, the EOG rule, no ICA, ten iterations or the usual cluster test (cell 32). |
| fig2a-new-delayed-none-unfamiliar-scrambled | reproduced | No cluster under any reading. Peak means are 0.511 and 0.495 (cell 34). |
| fig2a-new-delayed-familiar-over-scrambled | partially_reproduced | Measured 460–1160 ms against 580–800; overlaps, both edges out (cell 36). |
| fig2a-immediate-delayed-above-chance | partially_reproduced | FI-FD (280–1160) matches. UI-UD has an extra interval ending at 1500 ms. SI-SD is only 520–600 ms (reported 560–900) (cell 38). |
| fig2a-immediate-delayed-faces-over-scrambled | partially_reproduced | Onsets of 440 and 400 ms are within tolerance. Last offsets of 1160 and 1200 ms are not (reported 840 and 780) (cell 40). |
| fig2b-new-immediate-most-pronounced | reproduced | N-I is largest for all three face types on both measures, under every reading (cell 45). |
| fig2b-new-delayed-minimal | reproduced | N-D has 39, 0 and 0 significant cells of 5625, the fewest for every face type (cell 47). |
| fig2b-familiar-more-substantial | partially_reproduced | Holds for N-I and N-D. In I-D, unfamiliar exceeds familiar (1634 vs 1202 cells) (cell 49). With the authors' epochs it is reproduced. |
| suppression-diminishes-with-delay | reproduced | Significant bins, N-D vs N-I: 6 vs 62, 0 vs 65, 0 vs 39 (cell 51). |
| layer2-pca-307 | not_reproduced | 214 components against 307 ± 30.7. The input variants give 152 to 221 (cell 5). |
| fig4a-fatigue-layer16 | partially_reproduced | 120–460 ms against 200–1320; overlaps, both edges out (cell 18). |
| fig4a-fatigue-layer14 | partially_reproduced | 120–440 ms against 160–1000 (cell 20). |
| fig4a-fatigue-early-layers | partially_reproduced | Layer 2: 160–260 and 380–1320 ms. Layer 4: 120–440 ms only. Not reproduced under seed 2, O5b, O5b with O6b, or pre-ReLU (cell 22). |
| fig4a-fatigue-layers-10-12 | partially_reproduced | Only layer 12's early window is overlapped. The other three of four windows fail, and mean similarity is negative in both late windows (cell 24). |
| fig4a-fatigue-none-layers-6-8 | not_reproduced | Both layers have a cluster at 120–440 ms, and both have clusters under every reading (cell 26). |
| fig4a-sharpening-almost-none | not_reproduced | Part (i) fails: clusters in layers 10, 12, 14 and signed layer 16. Layer 8 is at 140–280 ms, not 640–680 (cell 28). See problem 2. |
| fig4b-fatigue-layer16-extensive | partially_reproduced | 1464 significant cells, but the diagonal is significant only at 120–460 ms, 8 of the 35 bins required (cell 33). |
| fig4b-sharpening-layer16-weak | reproduced (depends on the reading) | 97 vs 1464 cells, peak 0.086 vs 0.356. With signed ranking Sharpening has more cells (2245 vs 1057), which gives partial (cell 35). |
| fatigue-over-sharpening | reproduced (criterion only) | 8 vs 5 layers and 166 vs 37 bins. The pre-ReLU reading ties at 7 vs 7 and 121 vs 121 (cell 37). The timing and layers differ from the paper's. |

No claim is blocked in the notebook, and I agree. The OpenNeuro API lists 1.1.0 as the latest snapshot, with 18 `eeg.set` files and 450 `.bmp` files. It has no `participants.tsv`, as the notebook says.

## B. Problems

1. **[affects a conclusion] High-pass filter not varied (fig2 cells 13–14, `bandpass`).**
   - The notebook shows that the authors' epochs match its no-ICA data only at 1–28 Hz.
   - The two still decode differently. UI-UD has 688 cross-temporal cells with the authors' epochs and 1668 with "no ICA".
   - The pair seeds are the same, so the likely source is content outside the compared band, probably slow drift below 1 Hz. The notebook does not examine or mention this.
   - Three claims move to reproduced with the authors' epochs: `fig2a-new-immediate-faces`, `fig2a-immediate-delayed-above-chance` and `fig2b-familiar-more-substantial`.
   - O2 (filter design) was run under one setting only. "O1b" is therefore not just an ICA alternative.

2. **[affects a conclusion] The cluster test is liberal (`cluster_test`; fig2 cells 19–21, fig4 cell 14).**
   - It matches NeuroRA 1.1.6.4, which I read, and it follows M4.
   - The notebook's own simulation gives 13.3% false positives, against 5.3% for the usual test.
   - Under the usual test, FN-FD and SI-SD have no cluster. `fig2a-new-delayed-familiar` would then be not reproduced.
   - All adopted Sharpening clusters (layers 8 to 16) also vanish. The failure of part (i) of `fig4a-sharpening-almost-none` may therefore come from the test.
   - The Methods text does not say that clusters stay fixed, so the usual test is a reading the paper allows. It is printed but never carried through to outcomes.

3. **[affects a conclusion] Layer 16 ranking (`layer_rdms`, fig4 cells 0 and 11–12).**
   - Absolute ranking is adopted, though the claims file says signed ranking follows Equation 1 and that support for absolute ranking is weak.
   - The justification is resemblance to Figure S3B. I looked at S3B, and it has no immediate-repeat blocks at layer 16, so the choice is defensible and is stated.
   - It decides `fig4b-sharpening-layer16-weak` (reproduced vs partial).
   - The two rankings are also mixed across claims, because the criterion of `fig4a-sharpening-almost-none` fixes signed ranking.

4. **[affects a conclusion] The network inputs fail their only check (fig4 cell 5).**
   - The count of 214 against 307 means the weights, image preparation or PCA differ from the paper's.
   - All nine other Figure 4 outcomes rest on this unvalidated network. Their mismatches cannot be put down to the paper.

5. **[does not affect a conclusion] The "O9 both" rows at layer 16 are undefined, not "not_reproduced" (fig4 cells 18, 33, 35).**
   - The peak mean is NaN.
   - On synthetic data, `pca_rdm` returns all NaN when one component is kept, and `cluster_test` silently returns no cluster on NaN input.
   - Layer 14 in the same row may have the same fault. These rows should read "undefined".

6. **[does not affect a conclusion] Dropout left on in the untrained network (`layers`, fig4 cells 11–12).**
   - This is unusual, is inferred by eye from Figure S2B, and is stated as an assumption.
   - The notebook's layer 14 looks grainier than the paper's, which still shows blocks.
   - With dropout off, no claim's adopted outcome changes.

7. **[does not affect a conclusion] Figure S3A is cited as a basis for O5, but no output shows that comparison (fig4 cell 0).** The text of Modified DCNN RDMs supports the reading anyway.

8. **[does not affect a conclusion] Eye-artefact removal looks incomplete (fig2 cell 12).**
   - Residual frontal–VEOG correlation is 0.4 to 0.6 in several participants.
   - In sub-006 it rises from 0.46 to 0.80. The notebook does not comment.
   - The EOG rule changes only `fig2a-new-delayed-familiar`, which is already marked fragile.

9. **[does not affect a conclusion] Decoding is biased below chance.** On pure noise `decode` gives about 0.478, a result of unstratified splits of balanced classes. This follows the authors' code. It explains the sub-0.5 means and makes tests against 0.5 conservative. The notebook does not mention it.

10. **[does not affect a conclusion] "All formal readings agree" (fig2) omits seeds.** Cell 32 prints True for `fig2a-new-delayed-familiar` although seed 4 gives not_reproduced.

11. **[does not affect a conclusion] `fatigue-over-sharpening` passes on counts alone.** Fatigue's clusters are mostly at 120–460 ms, include layers 6 and 8, and group-mean similarity is negative around 600–850 ms in layers 8–14 (fig4 cell 15). This is not the sustained pattern the paper argues from.

**Helper checks that passed**
- The SVM solver matches scikit-learn, with 0 sign mismatches in 7500.
- `smooth2d` matches a direct implementation of NeuroRA's rule.
- Equations 1 and 2, the block averaging and rule W behave as specified.
- PCA component signs are arbitrary, but on synthetic data the effect on the 9 x 9 RDM was negligible (Spearman at least 0.999).
- I found no train/test leakage and no hard-coded results.

**Claims file.** I found no misquotation in the passages I compared with the paper. Two points to report:
- M4 takes fixed clusters from the code, where the Methods are silent. This should be listed as an open detail.
- O8 is fixed for `fig4a-sharpening-almost-none` but left open for `fig4b-sharpening-layer16-weak`.

## C. What I could not check

- **Source of the difference between the authors' epochs and "no ICA".** Needed: gain and correlation below 1 Hz, and one decoding run with a different high-pass filter.
- **Outcomes under the usual cluster test.** Needed: an outcome row using it for every claim, including signed layer 16 for Sharpening and the cross-temporal matrices.
- **Whether "O9 both" is NaN at layer 14, and why.** Needed: component counts and NaN counts for every untrained network. The notebook computes the component counts but does not print them.
- **Whether the modified RDMs resemble Figures 3 and S3.** Needed: plots of the 1350 x 1350 RDMs for all layers, models and networks.
- **Why layer 2 gives 214 components.** Needed: counts for another VGG-Face port and for standardised features.
- **Real-data runs.** I did not re-run the notebook, download recordings or weights, or compare the weights' SHA-256 with the port's page. I did not open the OSF deposit, so statements about the authors' scripts there are unchecked. I read only NeuroRA.
- **Published Figures 2 and 4.** They are not in my materials, so values read from those images (such as the 1060 ms offset) are taken from the claims file.
