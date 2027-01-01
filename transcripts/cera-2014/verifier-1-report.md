**A. Outcomes**

The claims file has 15 claims. All 15 are tested in the notebook and none is blocked. Every outcome below is for the claim's main reading (F1, K1, and B1 where it applies).

| Claim | My outcome | Reason |
|---|---|---|
| t0-no-group-difference | reproduced | Cell 17: no voxel passes FDR q < 0.02 for any seed against the pooled error, and none in the two-sample variant. B2 gives 2 to 21 voxels per seed under F1/K1, but the criterion judges absence on B1. |
| t0-anterior-insula-fc | not_reproduced | Cell 19: 11 of 28 pairs, and 9 to 11 over the four F/K readings; 14 are needed for partial. This is not robust: `drop5` F1/K1 gives 15, and N2 F1 gives 16 and 15, all partial. |
| t0-posterior-insula-fc | not_reproduced | Cell 21: 8 of 28 pairs, and at most 12 under any setting. |
| anterior-posterior-patterns-differ | partially_reproduced | Cell 28: 6 of 8 comparisons go the stated way (4 of 4 frontal, 2 of 4 sensorimotor). All 16 readings are partial. |
| t1-anterior-insula-largely-similar | reproduced | Cell 30: 11 of 11 regions are kept under F1/K1 and F1/K2. F2 gives 9/10 and 8/9, which is partial. The result is weak because only 11 of the 28 expected pairs existed at T0, and Dice is 0.51 to 0.61. |
| t1-anterior-insula-adds-stg-dlpfc | partially_reproduced | Cell 32: 4 of 8 pairs under reading (a), exactly at the bound and all STG. dlPFC is never found in the main setting. F2 gives 3 of 8, which is not reproduced. |
| t1-posterior-insula-fc | not_reproduced | Cell 34: 8 of 28 pairs, and 5 of 14 under the one-group reading. Parahippocampal gyrus, MCC and SPL have no voxel in any map. |
| no-drug-effect-other-seeds | reproduced | Cell 36: no voxel passes B1 for AIlh, AIrh or PIlh in any setting. B2 gives 110 voxels across the three seeds, but it is a variant here. |
| drug-effect-pirh | not_reproduced | Cell 38: no PIrh voxel passes B1 (smallest q 0.482). B2 gives 2 positive and 20 negative voxels, when about 28 of 44178 are expected by chance. The outcome depends on slice order (problem 1). |
| pirh-sfg-putamen-acc-bilateral | not_reproduced | Cell 43: no voxel in any of the six regions in any of the 32 rows. |
| pirh-right-mtg | not_reproduced | Cell 45: no voxel in right MTG or right BA 22 in any row. |
| pirh-left-insula-temporal-pole | not_reproduced | Cell 47: nothing passes B1. All four main-setting B2 readings are formally partial, from 2 parahippocampal voxels outside BA 34. The posterior insula and temporal pole are always empty. |
| pirh-mcc-increase | not_reproduced | Cell 49: no MCC voxel under (a) the contrast or (b) the paired test in any row. The largest paired t in the main setting is 2.82. |
| pirh-table1-only-regions | not_reproduced | Cell 51: no voxel in the main setting. One precuneus voxel appears under ascending F2/K2/B2. |
| pirh-table1-clusters | not_reproduced | Cell 53: no cluster matches in place in any row. Cell 54 shows no positive effect at the eleven coordinates. |

**B. Problems**

1. **[affects a conclusion] Cells 6 and 7: the slice-order check does not exclude interleaved acquisition.**
   - **Flaw:** the code sums cross-spectra over all neighbouring pairs. In interleaved data, odd-to-even and even-to-odd pairs have lags of opposite sign (about +0.84 and -0.78 s), so they largely cancel.
   - **Test:** I ran `slice_spectrum` and the cell 6 formula on synthetic data.

     | Order | 1 apart (s) | 2 apart (s) | 3 apart (s) | 5 apart (s) |
     |---|---|---|---|---|
     | Interleaved descending (synthetic) | -0.105 | -0.055 | -0.167 | -0.230 |
     | Sequential descending (synthetic) | -0.055 | -0.111 | -0.166 | -0.277 |
     | Notebook, real data | +0.001 | -0.036 | -0.069 | -0.102 |

   - **Consequence:** the printed expectation "odd then even about +/-0.84" is wrong for this statistic, and a lag near zero is no evidence for sequential reading. The data fit neither order clearly.
   - **Not run:** interleaved order is missing from `slice_time`. If it is the true order, the sequential correction leaves timing errors of up to about 0.78 s.

2. **[affects a conclusion] Cells 38 and 47: slice order changes outcomes.**
   - Ascending order turns `drug-effect-pirh` from not reproduced to reproduced under F1/K1/B1 (q 0.015) and F2/K1/B1 (q 0.003). It also turns `pirh-left-insula-temporal-pole` to partial in the same readings.
   - Each change rests on one 27 mm³ voxel in the left parahippocampal gyrus, so it is not evidence for the paper's pattern. Still, "not reproduced" for these two claims rests on an unresolved assumption and must be reported that way.

3. **[affects a conclusion] Cell 19: `t0-anterior-insula-fc` depends on two details the paper leaves open.** They are how the WM and CSF signals are sampled, and whether five volumes are dropped. N2 also changes two things at once (no smoothing, and an eroded WM mask), so the cause cannot be separated. The notebook runs these settings, but the conclusion must state the dependence.

4. **[does not affect a conclusion] `Group.__init__`, cell 3: the analysed mask is smaller than the criterion's, and the loss by region is not shown.**
   - [W] specifies the voxels of the brain mask (56467). The notebook uses the 44178 covered by all 52 sessions. The Bonferroni cut moves only from 9.19 to 8.98, in the lenient direction.
   - I recomputed the region sizes with `brain_voxels` and `regions`. The losses are uneven:

     | Region | Template mask | Analysed |
     |---|---|---|
     | Left temporal pole | 169 | 87 |
     | Left BA 34 | 35 | 10 |
     | Left BA 10 | 338 | 163 |
     | SFG | 2448 | 1647 |

   - About half of two regions named in the drug claims was never tested. Putamen, insula and MCC lose nothing, and all eleven Table 1 coordinates are covered.

5. **[does not affect a conclusion] Cells 43 to 53: a required report is missing.** [R] asks for the nearest suprathreshold voxel to each table coordinate and its distance. The notebook never prints it. Cell 54 gives unthresholded values near the coordinates instead.

6. **[does not affect a conclusion] Cells 19 to 25: the within-group failures are largely about the threshold.** At FDR q < 0.05 the three region claims reach 28, 26 and 28 of 28 pairs. Matching Table 2's map sizes needs t of about 3.1 to 3.5, not 8.98. The criterion still decides, but these outcomes should not be described as absent connectivity.

7. **[does not affect a conclusion] `anatomy`, `session`, cell 3: registration quality is thinly documented.** The template correlation is only 0.60 to 0.68, and no T1w-to-template or EPI-to-T1w overlay is shown. `session` computes `epi_seed` and offers a `check` output, but the notebook uses neither. The maps in cell 26 look anatomically plausible.

**Checks that passed**
- On synthetic inputs, these behaved correctly: `slice_time` (both orders), `Realigner.fit`, `_seed_weights`, `one_sample`, `two_sample`, `fdr_t`, `bonferroni_t`, and the F2/K1 output of `seed_maps`.
- The Table 1 values and the Table 2 sums in the notebook match the paper.
- I saw no hard-coded results, and no training/test split is involved.
- I found no place where the claims file misreads the paper's text or tables.
- The paper states no chance level for a selection, so there was none to compare.

**Archive check**
- No claim is treated as blocked. The snapshot has 156 BOLD files and 51 T1w images, as the notebook says.
- `task-rest_bold.json` and the two run sidecars I read have no `SliceTiming`. The original study's acquisition paragraph does not give the slice order either.

**C. What I could not check**

- **True slice order, and the outcomes under interleaved order.** Two outputs would settle most of this: cell 6 lags computed separately for odd-to-even and even-to-odd pairs, with coherence; and every claim rerun with interleaved ascending and descending order.
- **Registration and seed placement in individual subjects.** Overlays of EPI, T1w and template for each session, with the four seeds and the `epi_seed` values, would have let me.
- **Effects in the excluded voxels.** A table of region size before and after the coverage cut, and maps using the subjects available at each voxel, would have let me.
- **That descending order was fixed before any group map was computed (cell 7).** No output can show this.
- **Figures 2 to 5 of the paper.** Only their legends were supplied.
- **The preprocessing on real data.** As instructed, I did not download the images or rerun the notebook.
