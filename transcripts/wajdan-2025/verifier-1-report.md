**Verifier report, round 1: Wajdan et al. (2025), on PhysioNet cardiac-accel-canine-porcine 1.0.0**

There are 13 claims, taken from `wajdan-2025.yaml`. Outcomes below are mine. "Main" means the claim's own seed; the four extra seeds are in `seeds_1` and `seeds_2`.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| dataset-composition | reproduced | Cell 13: 46 animals (19 canines, 27 pigs), 289 files, and all 19 rows of Tables 1 and 2 match exactly. No file has LV volume, LAP, aortic flow or arterial pressure. Two pairs of files hold identical signals under two different intervention labels (cell 5). |
| fig5-micor-validation | blocked (data_missing) | The archive has no LV volume or LAP. I checked this myself: SHA256SUMS lists 289 JSON files plus LICENSE.txt, and the project page says each file holds only LVP, acc_x/y/z, ECG and metadata. |
| detection-pooled | reproduced | Cell 25, main seed: MVO 86.3% (tolerance 80.6–98.6), MVC 87.6%, MAE 13.9 and 12.9 ms (tolerance up to 14.3), all within. Three of the four extra seeds also reproduce; seed+4000 misses only on MVO MAE (14.37 ms). |
| table1-canine-detection | partially_reproduced | Cell 27: true detection rates are within tolerance (MVO 92.9, MVC 94.4). MVC false detections (4.3%, or 4.7% under reading 1b, against 8.2 ± 0.82) and MVO MAE (12.8 against 10 ± 1) fail under every reading. All extra seeds also give partial. |
| table2-pig-detection | partially_reproduced | Cell 28: true rates are within tolerance (79.5, 80.9) and both are below the canine rates. MAE and SD are within. False detections just miss: under reading 1b MVO is 19.4 (within) but MVC is 15.45 (tolerance from 15.75); under reading 1a MVO is 17.9 (tolerance from 18.18). All extra seeds give partial. |
| poor-detection-few-cases | not_reproduced | Cell 30: 2 of 5 values are within tolerance. Only 4 of 5 rows are below the All row: pig dobutamine MVO is 81.7 against an All row of 79.5. Extra seeds give N, N, P, N. |
| fig8-lvp-estimate-agreement | partially_reproduced | Cell 32: the upper limit is within tolerance (16.2–16.5) under the readings "peak" and "per beat", but the lower limit never is (best −18.1 against −16 ± 1.6). Beats correct on all four events: 4485, outside 5300 ± 530. Extra seeds: one reproduces, three are partial. |
| fig9-pdla-estimated-vs-measured | partially_reproduced | Cell 34: r = 0.99 and the mean difference are within tolerance under every reading. The 2 SD is 221–276 under every reading against 156 ± 15.6, and the same on every seed. The criterion defines no partial outcome; I grant partial because two of the three values hold. |
| fig10-indices-track-stroke-work | blocked (data_missing) | LVSW needs cardiac output, and the archive has no flow channel (checked as above). No part can be tested. |
| table3-ischemia | partially_reproduced | Cell 38, PSD sign reading 6b: all four tests are significant in the table's direction, but only 5 of 8 means are within tolerance (ischemia Vpeak −0.8 against 4.4 ± 1.6, baseline PDLA 2122, baseline Eff 0.44 fail). Under reading 6a only 2 tests hold. All extra seeds give partial. |
| table3-esmolol | partially_reproduced | Cell 40, reading 6b: Vpeak and PDLA differ from both baseline and ischemia at p < 0.05. PSD differs from ischemia (p = 0.0008) and not from baseline (p = 0.06). The esmolol Vpeak mean (4.3 against 7.7 ± 2.7) fails. Under reading 6a the Vpeak tests fail, giving not reproduced. Extra seeds: P, P, N, P. |
| table3-loading | not_reproduced | Cell 42: PDLA falls (600 to 554) with p ≥ 0.34 under every reading, so the key test fails. All extra seeds give N. |
| table3-unloading | not_reproduced | Cell 43: at most 1 of the 3 tests against baseline holds (PDLA, p = 0.027, baseline reading b). Vpeak and PSD do not change. All extra seeds give N. |
| table3-hemodynamics | partially_reproduced (the notebook says blocked) | LVSW and EDV cannot be tested; that is 4 of the 9 starred entries. The other 5 (Pmax and dP/dt max under ischemia and esmolol, Pmax under unloading) can be. Cell 45: all 5 are significant in the table's direction under baseline reading (b), and their means are within tolerance. 5 of 9 is "most", the criterion's partial rule. |

### B. Problems

1. **[affects a conclusion]** Cell 44 and the summary table in cell 0 call table3-hemodynamics blocked. The claim's partial rule ("significance holds for most starred entries") can be decided from the Pmax and dP/dt max entries alone, and the notebook's own cell 45 output satisfies it.

2. **[may affect a conclusion]** `run_cv` / cell 22: training stops at 100 epochs, whereas reference 8 trains for 250. The best epochs are 72–98 on the main seed and 63–99 on the extra seeds, so validation loss was mostly still falling at the cap. Cell 21 says a trial "stopped falling by epoch 61"; the fold logs contradict this. Undertraining could explain the canine MAE and false-detection misses (table1, table2) and the few-case rows.

3. **[affects a conclusion; reasonable but undisclosed]** `indices()`: under reading 6b the per-animal sign flip is applied to velocity, so to Vpeak, and not only to PSD. The paper supports this ("defined positive and negative sensor-directions…"). However, the claims file names reading 6 for PSD only, and cell 35 describes it only as "PSD sign". The significant Vpeak tests in table3-ischemia and table3-esmolol exist only under this flip. With Vpeak left unflipped, esmolol becomes not reproduced, and ischemia drops to 3 of 4 tests, which is still partial.

4. **[may affect a conclusion]** Pig rows, cells 28 and 30. The notebook's MVO/MVC rates look swapped relative to Table 2 in several rows, and consistently across all seeds:
   - Ischemiadob: 68.1/35.9 against the paper's 34.5/68.5.
   - Unloading: 68.5/91.6 against 84.7/56.6.
   - Ischemia: 89.9/83.8 against 83.7/92.7.

   Nothing in the code is species-specific, so the cause is either the paper's table or the labels. Compared under swapped columns, poor-detection-few-cases would meet its reproduced rule: 4 values within tolerance and all 5 below the All row.

5. **[may affect table1 error values]** Cells 9–11 and 19 show clock issues that are not corrected:
   - Series MK (canines MK21–23, which include all the LBBBisc animals) has its acceleration lagging LVP by 20–30 ms.
   - The dP/dt ground truth sits 7–9 ms off reference 8's labels in MK and MV.
   - MK22 is detected at 7% (MVO) and 28% (MVC).

   These offsets could inflate the canine MAE (12.8 against 10).

6. **[does not affect a conclusion]** Cells 15–17 and `micor`: the network is trained only on reading (1a, 2a, 6a) labels. The other readings, including (2c), which the notebook adds itself, are only rescored with that same network, not retrained. Excluding reading 2b is justified by cell 15 (it places MVC about 10 ms before dP/dt max).

7. **[may affect table3 Eff means]** `indices` eff_a: the denominator is a sum over samples, so it depends on sampling rate. The data are resampled to 500 Hz, while the pigs were recorded at 250–500 Hz. The scale of Eff relative to the paper is unchecked. The eff_b values (about 30) are clearly off the paper's scale, but that reading comes from the claims file.

8. **[does not affect a conclusion]** Two smaller points:
   - `rec_number` returns the animal digits for AP files ("AP105" → 5), not a recording number. This is harmless because series 1 has one recording per condition.
   - The claims file's maximum-effect reading (b) for ischemia ("lowest Vpeak") was not run; with one ischemia recording per series-1 animal, it cannot change anything.

9. **[does not affect a conclusion]** Cell 21 names `seeds_wajdan_2025.ipynb`, but the files are `seeds_1_…` and `seeds_2_…`.

I tested these helpers on synthetic inputs and they are correct:
- `ba_repeated`: the repeated-measures SD comes out as expected.
- `displacement`: a 10 mm peak-to-peak sine and its velocity are recovered.
- `loop_area`: the area of an ellipse is exact.
- `score`: matching and false-detection counts are right.

I found no leakage between training and test data: folds hold whole animals, the second copy of each duplicate is dropped from training, and the "fold" baseline variant agrees with "all".

### C. What I could not check

- **Training convergence.** The per-epoch validation loss (`train_net`'s `log`) is never printed. Printing the per-fold curves, or a 250-epoch run, would show whether 100 epochs undertrains.
- **The MVO/MVC swap (B4).** A per-row table of the notebook's MVO and MVC (true and false %) beside Table 2 under both column assignments, plus a per-series (MK vs MV) detection summary, would settle whether the swap and the MK lag matter.
- **Eff scaling.** The original sampling rate of each recording is not in the files. An output of Eff_a recomputed after decimating the AP and MP pigs to 250 Hz would bound how much the rate matters.
- **Recordings used for series 1.** The recording paths chosen per animal and condition are printed only for series 2.
- **Fold assignment.** I could not verify that reference 8's six-split CSV matches the paper's (unspecified) nested cross-validation folds.
- **The network itself.** I could not run the network code (no torch here), so its architecture was checked by reading only.
