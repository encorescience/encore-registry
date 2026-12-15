**Verifier report, round 2: Takasaki, Abbasi-Asl & Waters (2020) on CRCNS pvc-13**

The claims file has 23 claims, and the attempt record has 23 outcomes: 11 reproduced (5 flagged `assumed: true`), 4 not reproduced and 8 blocked. The Summary in cell 72 gives the same counts.

### 1. Outcomes

| Claim | Agree? | Comment |
|---|---|---|
| dataset-size: not_reproduced | Yes | Cell 20 prints 1381 classified and 2679 total, both outside 1030.5–1259.5. Cutting the blank frames is the right step, and it is what takes the count out of range. |
| fig1a, three-photon-cubic, fig1b: blocked (data_missing) | Yes | Cells 3 and 13. |
| fig3c-superficial-motion: reproduced | Yes | Cell 23: all 16 readings hold. |
| fig3d-superficial-roi-count: not_reproduced | Yes | Cell 26. |
| fig3e-superficial-roi-match: reproduced | Yes | Cell 29: under the centroid rule with all ROIs, the lowest superficial value is 80.2%. |
| fig3f-superficial-correlation: reproduced | Yes | Cell 32: only the median over IoU-matched ROIs passes, on 70–182 ROIs per depth. The pass is narrow, and the record says so. |
| fig3-three-photon-stable: reproduced, assumed | Yes | Cell 39: 48 of 96 combinations hold, all with classified ROIs. The assumption is stated and reasonable. It is not actually decisive: on the stored values, 12 of 48 combinations also hold. |
| fig3b-two-photon-contrast-decline: reproduced, assumed | Yes | Cell 35: it holds on the registered projection at every dark level, including none, so the dark-level assumption is not decisive. The pass rests on the registered 2p mean image at 650 µm, where registration failed. The record discloses this. |
| fig3c-two-photon-motion-deep: reproduced, assumed | Yes | Cell 42: only row 6 holds (27.25 µm). The search window and the 0.68 µm pixel assumptions are stated and reasonable, but the value is set by the window (cell 42: shifts of 96–102 pixels). |
| fig3d-few-rois-deep: reproduced | Yes | Cell 45. |
| fig3ef-match-correlation-decline: not_reproduced | Yes | Cell 48: 0 of 48 pairs hold. With the blank frames cut, no correlation reading has its onset in 360–450 µm. |
| fig3h, fig3g, fig3j: blocked (data_missing) | Yes | Cells 3 and 13; `open_tiff.ipynb` holds no timing. |
| fig4a-in-focus-decline: reproduced | Yes | Cell 51. |
| fig4a-balance-depth: reproduced, assumed | Yes | Cell 55: 395.3–419.8 µm with dark current subtracted. The assumption is stated, bracketed (`lo`/`hi`) and reasonable. |
| measures-deteriorate-400-550: not_reproduced | Yes | Cell 58. |
| fig4a-model-prediction: reproduced, assumed | Yes, with a limit | Cell 67. I cannot check the equations: they come from JATS XML that I don't have, and the text under `paper/` lost them. The P_z0 "cap" assumption is stated and plausible. Under "axis", one reading (n 1.36, Fi as printed, 764.5 µm) also passes. |
| fig4a-three-photon-no-background: reproduced | Yes | Cell 70. |
| depth-limit-equals-balance-depth: blocked | **No** | It can be decided now: see section 3. |
| mouse-variability-deep: blocked | **Doubtful** | See section 3. |

### 2. Sentences the printed outputs do not support

- **Cell 21, the Summary in cell 72, and the dataset-size notes in the record:** "1382 (reading b)" and "2556 (reading c)". Cell 20 prints 1381 and 2554.
- **Cell 40 and the fig3-three-photon-stable notes:** "0.752 and 0.866 of its 220 to 350 um mean". Cell 39 prints (0.752, 0.858). Working it out from cell 20 gives 54.0 / 62.9 = 0.858.
- **Cell 46 and the fig3d-few-rois-deep notes:** "47.3, 54.5 and 105.8". Cell 45 prints 54.0.
- **Summary (cell 72):** "unmarked frames with both lasers off, 6 to 96 per movie". Cell 15 shows 6 to 66 blank frames per movie; 96 is the number of frames cut.
- **Summary, README, cell 15 comment and the blank-frame finding:** "both lasers off". Cell 15 shows the 2p and 3p blank counts differ (66/62, 6/9, 24/29). So some frames are dark in one movie only.
- **The finding's "with 30 imaged frames between two dark runs":** the outputs print only the first and last blank index (0 and 95), so they do not show this layout.
- **Record notes, claims not in this run's outputs:**
  - dataset-size, "Before the blank frames were cut, reading (b) gave 1225". This isn't printed, and my round-1 cell 19 showed 1226.
  - fig3-three-photon-stable, "largest three-photon SD 2.80 to 3.19 um" before the cut. This isn't printed either.
- **Cell 62 and the depth-limit-equals-balance-depth notes:** "so the claim cannot be decided here". The outputs contradict this (section 3).
- **Run time, minor:** cell 4 says "about 55 minutes" and cell 5 prints 43.1 min. The README's "57 to 61 minutes" is not shown anywhere.

All the other conclusions, the README table and the notes agree with the outputs.

**My round-1 reasons in the record:** all 23 are present and faithful to what I wrote. The one for fig3d-few-rois-deep drops my numbers but keeps the point.

### 3. Round-1 points

**Resolved:**
- **1 (dark current):** it is measured from the blank frames and assumed, bracketed, for the other 20 pairs.
- **2 (outliers):** the blank frames are found (cell 15, clean split: spatial SD ≤10.4 against ≥32.0) and cut. The three outlier movies are now ordinary.
- **3, in part:** measures-deteriorate-400-550 is decided.
- **4:** the `any()` test is fixed; row 3 of cell 42 now fails.
- **5:** both model claims are implemented.
- **8:** cell 42 prints the 1.1.0 search window.
- **9:** the ROI counts behind each correlation are printed and the caveat is stated.
- **C items:** all covered except mouse identity, which is not in the data.

**Partly resolved:**
- **6 (mask offsets):** expt181003 at 650 µm is fixed. expt180831 at 550 µm still uses (33, 56) and drops 11 masks, because the median shift difference itself is (33, 57). This does not affect any conclusion.
- **7 (failed deep 2p registration):** disclosed but unchanged. The fig3b pass and the 27.25 µm value of fig3c-two-photon-motion-deep both rest on it.

**Remaining points that bear on a conclusion:**

1. **depth-limit-equals-balance-depth can be decided as reproduced without the direction match.**
   - Cell 61: with the centroid match on all ROIs (deepest depth 450 µm) and correlation `a/mean/all` or `b/mean/all` (450 µm), the median of the three depths is 450 µm whatever the direction match gives.
   - 450 µm is inside 360–495 µm.
   - It is within 50 µm of the balance depth under reading (b) (411.1–419.8 µm) and some (a) readings (404.5 and 404.7 µm), from cell 55.
   - Other pairs also decide it: match 450 µm with correlation 400 µm keeps the median in 400–450 µm, within 50 µm of every (b) value.
   - Like the other claims, this criterion is met under one set of readings, so the claim should be reproduced and not blocked. That is the same reasoning the attempt used to decide measures-deteriorate-400-550.
2. **mouse-variability-deep turns on a reading I now think is not reasonable.**
   - The ECR half passes only when the depths with a single experiment are given a range of 0 (cell 64, reading ii). A range across one experiment is undefined, and setting it to 0 makes the shallow variability look small by construction.
   - Under the only defined reading (i), the ECR half fails under every dark-subtracted reading (ratio 0.82–1.45). The claim needs both halves, so it would be not_reproduced whatever the direction match gives.
   - I recommend not_reproduced. Failing that, the record should say that the blocked status depends on reading (ii).
3. **The fig3b and fig3c-two-photon-motion-deep passes rest on 2p registrations at 600–650 µm that hit the search limit (round-1 point 7).** Both are disclosed and allowed by the criteria. I flag them because they are fragile.

### 4. Critical findings

None of the six findings in the record is rated `critical`.

The closest is the blank-frame finding, number 6, rated `major`. Cell 15 shows what it states, apart from the "both lasers off" and "30 imaged frames between two dark runs" details noted in section 2. I agree with `major`: it changes the ROI counts, the correlation and two outcomes, but the blank frames show in the frame means and are easy to cut.
