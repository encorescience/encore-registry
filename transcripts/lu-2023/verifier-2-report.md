## 1. Outcomes and assumptions

The claims file has 23 claims and the record has 23 outcomes, with matching ids. They are 9 reproduced, 11 partially reproduced, 3 not reproduced and 0 blocked. **I agree with all 23.** Seventeen carry `assumed: true`; each assumption is stated, and I find each reasonable. Cells are those of the current notebooks.

| Claim | Recorded | Comment |
|---|---|---|
| fig2a-new-immediate-faces | reproduced, assumed (O2, O3) | Agree (cell 29). The onsets, 220 and 180 ms, sit exactly on the 200 ± 20 limit. |
| fig2a-new-immediate-scrambled | partial | Agree (32). |
| fig2a-new-immediate-familiar-over-unfamiliar | partial | Agree (35). |
| fig2a-new-immediate-faces-over-scrambled | partial | Agree (38). |
| fig2a-new-delayed-familiar | partial, assumed (O2, M4) | Agree (41). No longer sensitive to the seed. |
| fig2a-new-delayed-none-unfamiliar-scrambled | reproduced | Agree (44). |
| fig2a-new-delayed-familiar-over-scrambled | partial, assumed (O1, O3) | Agree (47). |
| fig2a-immediate-delayed-above-chance | partial, assumed (O1), seed | Agree (50). |
| fig2a-immediate-delayed-faces-over-scrambled | reproduced, assumed (O1, O2), seed | Agree, but fragile (53). Seed 5, the authors' epochs, the EOG rule and no ICA all give partial. |
| fig2b-new-immediate-most-pronounced | reproduced | Agree (59). |
| fig2b-new-delayed-minimal | reproduced, assumed (O2, M4) | Agree (62). |
| fig2b-familiar-more-substantial | reproduced, assumed (O2) | Agree, by cell count only (65). By mean accuracy it holds for 1 of 3 pairs. |
| suppression-diminishes-with-delay | reproduced | Agree (68). |
| layer2-pca-307 | not reproduced, assumed (O9, O7) | Agree (fig4 cell 5). |
| fig4a-fatigue-layer16, fig4a-fatigue-layer14 | partial, assumed | Agree (22, 25). |
| fig4a-fatigue-early-layers | partial, assumed, seed | Agree under the fixed-seed rule (28). Three of five seeds give not reproduced. |
| fig4a-fatigue-layers-10-12 | partial, assumed | Agree (31). One window of four is overlapped. |
| fig4a-fatigue-none-layers-6-8 | not reproduced, assumed | Agree (34). |
| fig4a-sharpening-almost-none | not reproduced, assumed | Agree (37). It fails on layer 16 under either cluster test and either ranking. |
| fig4b-fatigue-layer16-extensive | partial, assumed | Agree (43). |
| fig4b-sharpening-layer16-weak | reproduced, assumed | Agree under the adopted reading (46). See section 3, point 2. |
| fatigue-over-sharpening | reproduced, assumed | Agree, on the counts only (49). |

**The filter (O2).**
- The sharp filter is well supported. Epoch means correlate with the authors' at 0.953–0.997, against 0.605–0.966 for the default filter (fig2 cell 13).
- The claims file says O2 "is followed with EEGLAB's default filter, a standard choice". The adopted reading departs from that. Fig2 cell 0 says so, but the record's O2 deviations do not.

**Claims file.** I found no new misreading of the paper.

## 2. Sentences the outputs do not support

Almost every number in the Results, Summaries, README and notes matches the outputs. The exceptions are below.

**Wrong**
1. Record, finding 4: "The analyses here do not use positions, except that ICLabel does, from the .set files." `preprocess` in `facerep_eeg.py` passes the `electrodes.tsv` coordinates to ICLabel (lines 224, 233 and 241). The `.set` positions are only returned for the check. There is no numerical effect in 1.1.0, where the two agree within 0.005 cm.
2. Record, finding 1: "Snapshots 1.0.0 to 1.0.5 have both". Fig2 cell 8 checks 1.0.0, 1.0.3, 1.0.4 and 1.0.5 only.
3. Record, finding 4, `versions` 1.0.2 to 1.0.5. Only 1.0.5 is shown (see section 4).
4. Fig4 cell 0: "The result under each other reading is shown for every claim." The default filter with ICA was not run for Figure 4, as the record's deviations admit. O7c was not run either.
5. Fig4 cell 16: "blocks at layers 6 to 12 that Figure S3D does not have", repeated in the Summary (cell 51). Cell 15 also gives 0.37 / 0.57 at layer 14, and the blocks are visible in its figure.

**Incomplete or misleading**

6. Fig2 cell 26: "One pair, new against delayed unfamiliar faces, is decoded from -500 to -380 ms … under the adopted reading and on the authors' epochs."
   - Cell 25 also shows I-D F>S significant from -60 to 0 ms on the authors' epochs.
   - Cell 54 and the record's note say familiar faces "also differ just after 0 ms". On the authors' epochs that interval starts before the image, and this is not said.
7. Fig2 cell 51: "With the default filter decoding of scrambled faces ends at 600 ms, and the usual cluster test finds none." This is true only for the default filter with the usual test. With the adopted filter the usual test finds 480–900 ms (cell 50).
8. Fig2 cell 54: "with the default one both differences last to 1160 ms or later." With the usual test, F>S ends at 980 ms (cell 53).
9. Fig2 cell 20: "It does not favour either side of a difference between two face types." The shuffled test covers one familiar and one unfamiliar pair, and no scrambled pair (cell 19).
10. Fig4 cell 47: "significant clusters, small ones as in the paper's figure"; record: "Its clusters are small". No cluster sizes are printed. The figure in cell 41 appears to show one connected L-shaped cluster, out to about 1000 ms.
11. Fig4 cells 18 and 17: the row `O1b and O2b` is the default filter without ICA. In the claims file O1b means the authors' epochs, so the label is wrong, although cell 17 explains it.
12. Fig2 cell 70: "What differs is the edges of some intervals." A reported interval is also missing (FN-FD, 1100–1160 ms) and an unreported one appears (U>S, 1040–1180 ms).

**README.** Its 23 outcomes match the record. The run times are approximate. The memory need and the OSF refusal are not shown in any output.

**My round-1 reasons.**
- They are given in my words, shortened fairly.
- The record is right that my opening count (7 and 13) was wrong and my table (6 and 14) was right.
- One omission matters. Under fig4b-sharpening-layer16-weak, the reason drops my statement that the claims file finds support for absolute ranking weak.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1 Filter not varied | Resolved. Without ICA, UI-UD falls from 1668 to 718 cells, against 688 on the authors' epochs (cell 59). |
| 2 Cluster test liberal | Resolved. The usual test is carried through and changes no adopted outcome. |
| 3 Layer 16 ranking | Resolved as far as possible. The Figure S3 comparison supports absolute ranking (fig4 cell 15), and the mixed rankings are stated. |
| 4 Network fails its check | Partly resolved. Standardised nodes give 286 and are carried through. No other port was tried, and the Summary states the limit. |
| 5 "O9 both" undefined | Resolved. |
| 6 Dropout | Resolved as a disclosure. See point 2 below. |
| 7 Figure S3A cited for O5 | Resolved. |
| 8 Eye artefacts remaining | Resolved. Residuals and the "either rule" are shown. |
| 9 Bias below chance | Resolved, apart from item 9 above. |
| 10 Seeds omitted from agreement | Resolved. |
| 11 Passes on counts alone | Resolved. |

**What remains that bears on a conclusion**
1. **The filter choice was not blind to outcomes.**
   - The text says it was chosen "before the claims were decoded with it".
   - Round 1 had already shown that the authors' epochs, which this filter matches, give reproduced for two of the three claims that then changed: fig2a-new-immediate-faces and fig2b-familiar-more-substantial.
   - The signal evidence justifies the choice, but the notebook and record should state this. The README should say that the filter changed after round 1 and decides three outcomes.
2. **"Weak" Sharpening at layer 16 depends on the untrained network as well as the ranking (fig4 cell 46).**
   - Without dropout it has 1071 cells against 1474, and a peak of 0.33 against 0.39.
   - With plain initialisation it has 1597 against 2320, and 0.485 against 0.5.
   - The criterion still passes, but Sharpening is then not weak. The conclusion and notes mention only the ranking.
3. **The network is still not shown to be the paper's.** All nine other Figure 4 outcomes rest on it. This is stated.
4. **The node count (O6) is doubtful for Sharpening.** Figure S3D fits "all nodes" better. This is stated, and it changes no outcome.

## 4. Critical findings

**No finding is rated `critical`.** The record has 16 findings. Five carry a severity: one `major` (number 4) and four `minor`. I would not raise any of them to `critical`.

Finding 4 (rotated `electrodes.tsv` for sub-008 and sub-014) is the nearest case:
- **Shown:** fig2 cell 10 shows the problem in 1.0.5 (differences of 12.43 and 13.33 cm) and its absence in 1.1.0 (0.005 cm).
- **Not shown:** for 1.0.4, cell 6 shows only that two `electrodes.tsv` files differ from 1.1.0, not which ones or how. Nothing is printed for 1.0.2 or 1.0.3. Print these or cut `versions` to 1.0.5.
- **Rating:** `major` is defensible. The README names the wrong file as faulty, so a user who follows it gets wrong positions. But the files do disclose the conflict, and the other participants' orientation settles it.

The `minor` ratings of findings 1, 2, 3 and 5 are right.
