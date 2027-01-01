# Round 2 verification: tso-2018-01

Cell numbers are 0-based indices in the notebook handed over now. The claims file has 12 claims and the attempt record has 12 outcomes.

## 1. Outcomes and assumptions

I agree with all 12 outcomes.

| Claim | Outcome | Agree | Assumption, or basis |
|---|---|---|---|
| fig1a-ratings-matched | blocked (data_missing) | yes | No ratings files (cells 3, 11). |
| fig1b-appraisal-time | blocked (data_missing) | yes | No press times (cell 11). |
| neurosynth-eleven-clusters | reproduced | yes | 1,000 studies, 135 clusters, 11 large, 11 regions (cell 23). |
| table1-neurosynth-values | reproduced | yes | **Assumed: downsampling and reclustering.** Stated and reasonable. The reading is not in M4 and was found by matching Table 1; the record says both. Under M4's own nearest-neighbour reading the grade would be partial (8 of 11). All 11 sizes match exactly, and no other of the nine combinations matches more than 2 (cell 26). |
| table2-social-regions | partially_reproduced | yes | **Assumed: SPM8 style normalization.** Stated and reasonable: 10 of 10 Table 2 peaks lie on SPM's grid, 0 on FSL's (cell 26). 5 of 9 regions against 4 of 9 (cell 29). |
| table2-cluster-values | not_reproduced | yes | 2 and 4 of 17 values; 9 are needed for partial (cell 33). |
| fig2-map-overlap | partially_reproduced | yes | **Assumed: significant clusters, SPM8 style.** Stated and reasonable from the legend. 6, 4 or 9 of 9 by reading (cell 36). |
| fig3-social-higher-all-rois | reproduced | yes | 11 of 11 in all 16 combinations (cell 41). |
| fig3-bf-nine-of-eleven | partially_reproduced | yes | 7 above 3, and 8 or 9 above 1, in all 16 (cell 44). |
| fig3-no-credible-effect-ifg-ltp | partially_reproduced | yes | **Assumed: normalization and masks.** Stated and reasonable. R IFG is at or below 1 in 16 of 16, L temporal pole in 2 of 16 (cell 47). |
| fig3-bayes-factor-values | not_reproduced | yes | At most 2 values within 10% and 7 in band over the 16 combinations (cell 50). |
| discussion-tpj-absent | blocked (methods_underspecified) | yes | The paper defines no TPJ. The added counts (cell 53) are descriptive. |

**Claims file:** I found no misreading of the paper's text. Values it takes from the figure images are still unchecked, because the figures are not in `paper/`.

## 2. Sentences the outputs do not support

The numbers I checked in the conclusions, Summary, README and record agree with the outputs, except as listed here. None of these points changes a grade.

**Should be corrected**

1. **Cell 45:** "Missing voxels are not the explanation, though".
   - Cell 44 shows only that the count stays at 7 of 9 at a threshold of 0.2.
   - That threshold adds back the voxels that cell 40 says have lost functional signal, so it cannot rule out signal loss.
   - R amygdala also falls from 1.58 to 0.39, so its value does depend on those voxels.
   - The Summary's "with full coverage too" (cell 55) needs the same caveat: the voxels are included, but their signal is not recovered.
2. **Cell 31:** "Three of the missing regions have weaker effects near their peaks in reading (a)".
   - This is wrong for two of the three. R superior parietal has z 4.19 (paper 3.85) and L superior/middle frontal has 4.10 (paper 4.04) (cells 29, 33).
   - What falls short there is cluster size: 49 against 66 voxels, and 39 against 84.
3. **Finding 5 and cell 55:** "The high resolution T1 images are skull-stripped and have 116 or more slices"; "The T1 images are skull-stripped and resampled".
   - Cell 14 prints only sub-01, sub-02 and sub-03.
   - "Resampled" is an inference from the slice thickness.
4. **Record, fig1b-appraisal-time:** "about 5 s for every image" (also in cell 13). Cell 11 gives a median of 4.43 s for the fourth image of a block.
5. **Record, `reviewed`:** "The Bayes factors agreed closely. FLIRT placed the brain near the affine fits here on average, less so in one participant (sub-07)."
   - No output shows either check, and no number is given.
   - Cell 22 says FLIRT "placed the brain close to both affine fits" and leaves out the sub-07 exception.

**Minor**

6. **README:** "It takes about nine minutes". Cell 56 prints 7.5 min.
7. **Cell 51:** "The order of the regions is much the same".
   - The support given is a correlation of log values, not of ranks.
   - From the printed values I get a rank correlation of 0.79 in the adopted reading, or 0.72 without L OTJ. "Broadly similar" would fit.
8. **Cell 34:** "their order is partly the same". This is understated: in reading (a) the three largest clusters are in the paper's order (L OTJ, PCC, R OTJ).
9. **Cell 31 and the record:** "5 regions are found in 3 cases".
   - The counts are right, but the right fusiform is found in only 2 of the 13 leave-one-out maps.
   - In the third case the fifth region is R superior parietal (cell 29).
10. **Cell 54:** "They belong to the clusters the paper calls occipito-temporal junction". Cell 53 counts voxels in any significant cluster. The printed extents make this likely but do not show it.
11. **Cell 0 (outside the requested sections):** "the T1 files have the same checksums in all snapshots, and the functional files differ in their headers only (checked below…)". Cell 7 compares sub-04 with sub-14 within each snapshot. No output compares files across snapshots.

**My round-1 reasons:** all 12 are stated faithfully, close to my wording and without a change of meaning. One wording problem remains. "The cell numbers in the reasons are those of the notebook handed over in this round" should say "in round 1", because cells 21 to 38 there are now cells 23 to 50.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Missing participant | Resolved as far as the data allow. Reduced power is stated (cells 8, 31, 55). |
| 2. Normalization decides two grades | Resolved (cells 31, 37, 55). |
| 3. Registration quality | Mostly resolved. T1 fit is shown for all 13 (Dice at least 0.978 for SPM style) and a correlation-ratio variant also gives 4 of 9 (cells 21, 29). Functional-to-T1 alignment has only a figure and the NMI values. |
| 4. ROI coverage | Voxel counts and coverage are resolved (cell 39). The inference in cell 45 is not (section 2, item 1). |
| 5. Weak R fusiform hit | Resolved (cells 29, 31), with item 9 above. |
| 6. Added reclustering reading | Resolved. All nine combinations are shown (cell 26). |
| 7. 14 as deposited | Resolved. |
| 8. Whose images they are | Resolved. Stated as an inference (cell 8). |
| 9. Left-right direction | Resolved. Margins and inference are stated (cell 20). |
| 10. Joint eigenvariate | Resolved. Reasons are given (cell 38). |
| 11. `hrf` docstring | Resolved. |

Of what I could not check in round 1, the Table 1 specificity, the ROI coverage map and the voxels near the TPJ are now shown.

**What remains and bears on a conclusion**
- **table2-social-regions** is on its grade boundary. It depends on the normalization and on 7 voxels at the right fusiform. This is disclosed and cannot be settled from the paper.
- **fig2-map-overlap** depends on the threshold and the normalization. This is also disclosed.
- **Amygdala and temporal pole shortfalls** cannot be assigned to signal loss, functional-to-T1 misalignment, the missing participant or a real difference. Cell 45 should say so.
- **Agreement with SPM, FLIRT and BayesFactor** is not shown in the outputs. The record says no outcome rests on it.

## 4. Critical findings

Two findings are rated `critical`: numbers 1 and 2.

**Finding 1: sub-04's images are sub-14's (`finding-duplicate-subject`, cell 7)**
- **Shown:** yes.
  - Both T1 images and runs 1 to 3 have identical voxels, and the five file pairs share checksums in 00003.
  - Picture order differs in all three runs.
  - Sub-04 has events but no images for run 4, and an empty events file for run 5.
  - No other image files in 00003 share a checksum, which supports 13 distinct participants.
- **Versions:** the identical voxels are shown in 00001, 00002 and 00003. No `fixed_in` is given, which is right.
- **Rating:** `critical` is right. One person is deposited as two, nothing in the files says so, and an analysis of 14 counts one brain twice.

**Finding 2: left and right reversed in the functional headers (`finding-func-left-right-all`, cell 19)**
- **Shown:** the main part is.
  - The mirrored image fits better in 13 of 13 (gain 0.0017 to 0.0111).
  - T1 asymmetry correlations are positive in 13 of 13 (0.07 to 0.25).
- **Not in the named cell:**
  - The header signs, the shared voxel order and the corner origin are in cell 9 (`finding-func-left-right`), printed for sub-01 only.
  - The Table 2 peak comparison (3.78 against 3.18) is in cell 29.
  - The finding should name cells 9 and 29 as well.
- **Versions:**
  - It is shown for all participants only in 00003.
  - For 00001 and 00002 the only evidence is the qform of one run, as the finding says.
  - The finding omits that in those two versions the sform has code 1 and a zero diagonal (cell 9), unlike 00003. Software that uses the sform would not read the same orientation there.
  - No `fixed_in` is given, which is right.
- **Rating:** `critical` is right for 00003. The two headers contradict each other, no file says so, and following them exchanges the hemispheres. That the functional header is the wrong one is an inference, and the finding says so. For 00001 and 00002 the rating is less well supported.
