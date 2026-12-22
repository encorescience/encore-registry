**Verifier report, round 2: Wajdan et al. (2025), PhysioNet cardiac-accel-canine-porcine 1.0.0**

Counts come from `wajdan-2025.yaml` and `wajdan-2025-01.yaml`. The claims file has 14 claims and the attempt record 14 outcomes; my round-1 report said "13 claims", which was my miscount. Its table had 14 rows.

**The main problem in this round:** across the whole notebook, the prose does not describe its own printed outputs. The re-executed notebook ran 2026-12-21 08:55–09:50 (54.5 min, cell 62). The **Result:** cells, the Summary, the README and the attempt record quote a different run in every network-dependent number. The record says "two later runs gave the values above exactly". This notebook does not, so training is not reproducible under a fixed seed. The two seed notebooks also differ from the seed values quoted in the record.

### 1. Outcomes

| Claim | Record | Agree? (judged on the printed outputs) |
|---|---|---|
| dataset-composition | reproduced | Yes (cell 13: 46/19/27/289, 19 of 19 rows) |
| fig5-micor-validation | blocked | Yes |
| detection-pooled | reproduced | Yes, narrowly. Cell 29: 86.68 / 87.34 %, MAE 14.26 / 13.11 ms. MVO MAE is 0.04 ms inside the 14.3 bound, not 13.81 as stated. |
| table1-canine-detection | partial | Yes. Cell 32: MVC false 4.73 % and MVO MAE 12.96 ms miss. |
| table2-pig-detection | partial | Yes. Cell 34: MVC false 14.00 % (15.36 % under 1b) misses. |
| poor-detection-few-cases | not_reproduced | **No: partially_reproduced.** Cell 37 prints "Within tolerance: 1 of 5 \| below the species' All row: 5 of 5". The criterion's partial rule is "all five lie below the All row rate and fewer are within tolerance". Pig dobutamine MVO is 78.8, below the All row's 79.53. This is also seed-sensitive (the seed notebooks give N, N, N, N) and is not flagged. |
| fig8-lvp-estimate-agreement | partial | Yes for the main seed (cell 40). The record says "partial under all five seeds", but `seeds_2` prints seed+4000 `readings_both 2`, outcome **R**. The claim should carry `seed_sensitive: true`. |
| fig9-pdla-estimated-vs-measured | partial | Yes (cell 43; the criterion has no partial rule, as I noted in round 1) |
| fig10-indices-track-stroke-work | blocked | Yes |
| table3-ischemia | partial | Yes (cell 48, 6b: 4 tests, 5 of 8 means) |
| table3-esmolol | partial | Yes (cell 51, 6b; N under 6c). The record says seed+1000 is "reproduced", but `seeds_1` prints **P** for +1000. |
| table3-loading | not_reproduced | Yes (cell 54: PDLA falls, p = 0.82 and 0.63) |
| table3-unloading | not_reproduced | Yes (cell 56: at most 1 of 3 baseline tests, PDLA) |
| table3-hemodynamics | partial | Yes (cell 59: 5 of 5 under baseline (b), 8 of 8 means) |

**Assumptions.** `assumed: true` is set on the 11 network-dependent claims. Each one points to a stated deviation: reference-8 architecture, the 100-epoch cap, one network for four events, MICOR (2a, 1a, 6a), reference 8's folds, the 6b flip of Vpeak, the last recording as maximum effect, and Eff at 500 Hz. All are reasonable. The 100-epoch deviation, however, rests on a convergence result that the outputs contradict (section 2).

### 2. Sentences the printed numbers do not support

- **Cell 26 (convergence):**
  - "best epochs are 69 to 93": cell 23 prints 70–98.
  - "lowest loss at epochs 128 to 143, 1 to 4% below": cell 25 prints best epochs 104 / 151 / 164 / 125, and reductions of 1.7–5.0 %.
  - "raises the true detection rates by 1.4 to 3.3 points (canines MVO 92.71 to 94.66%, MVC 93.45 to 94.86%; pigs MVO 84.12 to 87.39%, MVC 79.75 to 81.30%)": cell 25 prints dog MVO 91.57→93.64, dog MVC 93.18→**92.25**, pig MVO 85.05→**84.17**, pig MVC 80.83→**80.34**. Three of the four rates fall.
  - "changes the false detection rates by less than 0.5 points and the mean absolute errors by less than 0.6 ms": pig MVC false changes by −2.19 points, dog MVC MAE by +2.67 ms, dog MVO MAE by −1.48 ms.
  - The same unsupported "raises the rates by 1.4 to 3.3 points" appears in cell 30, cell 61, the detection-pooled deviation and its notes ("the pooled rates would stay within tolerance"), and the round-1 response.
- **Cell 30:** "86.62% and 87.25%… 13.81 and 13.02 ms"; cell 29 prints 86.68, 87.34, 14.26, 13.11. "(86.57% and 87.31%)": printed 86.64 / 87.41. "83.66 to 87.49%": printed 84.41–88.18.
- **Cell 33:**
  - "93.41% and 93.99%… 8.56%… 4.37% (4.82%)… 12.38 ms… 11.56 ms… 14.96 and 14.27… 8.83 and 8.93": cell 32 prints 93.75, 93.92, 8.39, 4.73 (5.27), 12.96, 11.60, 15.66 / 14.16, 9.10 / 9.07.
  - "MK… MVO 73.83%, MVC 81.45%… MV 96.48% and 95.92%… median signed error 12 and 20 ms": printed 78.02, 87.47, 96.21, 94.92, and 12 and **22** ms.
  - MK shift "94.15% and 94.44%, the MVO error 12.69 ms… MVC error 10.80… 4.02%": printed 93.85, 94.18, 13.32, 10.42, 4.60.
  - "within 8 points… except ischemia MVO (74.5%)… LBBB loading MVO (76.1%)… LBBB MVO (89.8%)": printed 82.4, 85.9, 89.0. LBBBisc MVC is 76.0 against 63.0 (13 points) and is not listed.
- **Cell 35:**
  - "79.73% and 80.64%… 13.68 and 13.35 points… 18.51%… 13.47% (15.01%)… 15.51 and 14.70… 18.65 and 17.89": cell 34 prints 79.53, 80.89, 14.22 / 13.04, 18.78, 14.00 (15.36), 15.82 / 14.83, 18.92 / 17.90.
  - "6 of the 10 pig rows lie closer… swapped (esmolol, ischemia, ischemia with dobutamine, niprid, loading and unloading)": cell 34 prints "Rows closer with the columns swapped: ['ischemiadob', 'loading', 'unloading']". Esmolol and niprid are ties, and ischemia is closer as labelled.
  - "MVO 62.6% and MVC 31.5%": printed 65.9 / 33.7.
- **Cell 38:** whole paragraph.
  - "MVO 61.6% and MVC 60.0%… within tolerance": printed 63.0 / **76.0**; MVC is not within.
  - "62.6%… 31.5%": printed 65.9 / 33.7.
  - "83.7%… above the pig All row (79.7%)": printed 78.8, *below* 79.53.
  - "Two of the five… four of five": printed 1 and 5.
  - "MK22… MVO 3.6%, MVC 13.8%": printed 7.1 / 58.6. "MKCMS06 and MKCMS07… 17.6% and 21.3%": printed 23.5 / 23.4.
  - "four values are within tolerance and all five below… would meet the reproduced condition": printed 3 of 5, which is partial, not reproduced.
- **Cell 41:** "-18.43 to 16.79… -18.16 to 16.57… -23.23 to 22.08… -25.31 to 24.13… 4474… 5624… -3.22… 10.68… 2.00, SD 4.46". Cell 40 prints −18.48 / 16.67, −18.23 / 16.44, −23.25 / 21.92, −25.21 / 23.85, 4430, 5608, −3.27, 10.65, 1.88 / 4.47.
- **Cell 44:** "0.988 to 0.992… -7.8 to 56.7… 216.9 to 292.0". Cell 43 prints 0.987–0.992, −8.43–55.80, 218.5–293.2.
- **Cell 49:** "9.44 to -0.84 (p = 0.0052), PSD -2.88 to 7.17 (p = 0.0001), PDLA 2126.5 to 471.8, Eff… (p = 0.0028)… p = 0.99 and 0.18… 30.13 to 13.74… 11.49 to 11.50, p = 0.99… 0.90 to 0.55". Cell 48 prints 9.65→−0.85 (p = 0.0038), −3.11→6.83 (p < 0.0001), 2133.71→464.58, p = 0.0030, 0.93 / 0.18, 30.18→13.69, 11.50→11.30 (p = 0.93), 0.89→0.55.
- **Cell 52:** "9.44 to 4.53, p = 0.0027… 1281.2, p = 0.0023… 0.0261 and 0.0029… 0.0012… 0.0952… -0.84… 0.0019… 0.0765… 0.1574". Cell 51 prints 9.65→4.49 (p = 0.0035), 1284.20 (p = 0.0021), 0.0198 / 0.0038, 0.0009, 0.0580, −0.79, 0.0017, 0.0676, 0.1475.
- **Cell 55:**
  - "599.9 to 614.7, p = 0.85… 625.3 to 614.7, p = 0.89": cell 54 prints 595.74→575.73 (p = 0.82) and 619.01→575.73 (p = 0.63). PDLA falls.
  - "Vpeak and PSD do not change significantly (p = 0.15 and 0.09)": printed p = 0.13 and **0.0244**, so PSD does change.
  - "Eff… 0.41 to 0.51, p = 0.016": printed 0.41→0.52, p = 0.020.
- **Cell 57:**
  - "625.3 to 476.6, p = 0.0209… not under (a) (p = 0.0641)": cell 56 prints 619.01→453.97 (p = 0.0127), and under (a) **p = 0.0313**, which is significant.
  - "p from 0.1566 to 0.9736": printed 0.3831–0.9715.
  - "4b, p = 0.0022… but not in Eff (4a, p = 0.0892) or PDLA (p = 0.2712)": printed 0.0015, **Eff (4a) p = 0.0300** (significant), PDLA 0.3342.
  - "6.69, -3.19, 476.6, 0.40… +2.38… p = 0.0893": printed 6.37, −2.81, 453.97, 0.41, +2.01, 0.0300.
- **Cell 60:** "810.5 to 682.0… 0.0408… 536.8… 83.1 to 69.2… 0.0117… 79.3 to 69.2, p = 0.0649". Cell 59 prints 810.7→681.6, 0.0406, 537.2, 83.1→70.2, 0.0085, and 79.4→70.2 with p = 0.0761.
- **Summary (cell 61):**
  - The table row "poor-detection-few-cases | not reproduced" (cell 37 supports partial).
  - "raises the rates by 1.4 to 3.3 points" (cell 25).
  - "MK detections lie 12 to 20 ms after the labels" (cell 32: 12 and 22).
- **README:**
  - "Poor detection… Not reproduced" (cell 37).
  - "12 to 20 ms" (cell 32).
  - "About 40 minutes" (cell 62: 54.5) and "About 35 minutes each" (seed notebooks: 50.8).
  - "as a check of the 100-epoch cap, four of them again for up to 250 epochs" is accurate.
- **Attempt record notes.** Every network-dependent `measured` and `notes` number repeats the figures above.
  - The record's seed values do not match the seed notebooks. Pooled MVO: record "85.94, 85.79, 85.12, 86.08", printed 85.64 / 84.93 / 86.77 / 85.69. Fig8 seed limits and fig9 2 SD differ in the same way. The esmolol "+1000… reproduced" is printed as P.
  - Other numbers also differ: table1 "per canine 61.1 to 100 / 67.2 to 100" (printed 67.4–100 / 76.1–100), table2 "34.3 to 100 / 51.7 to 98.6" (printed 45.3–100 / 39.1–100), and pooled "AVO and AVC… 94.54% and 90.08%" (printed 95.16 / 89.69).
  - The data-only statements are supported by the outputs: dataset-composition (cells 3, 13), page counts (cell 7), and ECG all-zero in 18 files with p99 medians 0.50–1.24 g (cell 3).
- **My round-1 reasons** are stated fairly and in the record's own words, under `verifications`, problem by problem. The one inaccuracy is in the record's framing: it says my values "come from that earlier run… the outcomes are the same under both". That is true of my values, but the run recorded in the notebook is a third run.

### 3. Round-1 points

**Resolved:**
- P1: hemodynamics is now partial.
- P3: the Vpeak flip is disclosed, and 6c is printed.
- P6: the network is trained on one reading only, and this is disclosed.
- P7: `eff_a250` is printed, and the baseline Eff is outside tolerance at either rate.
- P8: `rec_number` is fixed, and the series-1 recordings are printed.
- P9: the seed notebooks are named correctly.
- P5 is resolved in substance. The series breakdown and the 30 ms shift are printed (cell 32). The shift does not rescue the canine misses (MVO MAE 13.32, MVC false 4.60), so the conclusion "the lag does not explain the misses" holds, though its numbers are wrong.

**Partly resolved:**
- P2: the curves are printed and the epoch-61 sentence is gone. But the stated result of the 250-epoch check is contradicted by cell 25. Longer training does not consistently raise the rates, so the deviation's "somewhat undertrained… raises the rates by 1.4 to 3.3 points" is unsupported. Cell 25 does support that the canine misses persist.
- P4: the swap is printed as a sensitivity check, but only 3 of 10 rows are closer swapped, not 6.

**Remaining issues that bear on a conclusion:**
1. Every network-dependent conclusion, the summary, the README and the record must be regenerated from the run actually saved. Their numbers come from another run.
2. poor-detection-few-cases is partially reproduced on the printed outputs (cell 37), and it is seed-sensitive.
3. fig8 is seed-sensitive: seed+4000 gives R.
4. Training is not deterministic under a fixed seed, so the record's statement of exact reproduction is false. Detection-pooled now holds by 0.04 ms on MVO MAE, so its "reproduced" sits at the tolerance edge, a margin the record does not show.
5. Prose for loading and unloading:
   - Loading: under (a, 6b) the PSD and Eff "absence" parts fail (p = 0.024 and 0.020).
   - Unloading: the PDLA fall is significant under both baselines, and Eff (4a) differs from loading.

   The outcomes stay "not reproduced", but the stated reasons are wrong.

### 4. Critical findings

The `findings` list has one critical finding: **finding 1 (duplicate recordings).**

- **What the output shows.** Cell 5 (tag `finding-duplicate-recordings`, the cell the finding names) prints both pairs: AP105 adrenaline/niprid and AP109 esmolol/ischemia. Each has 14932 samples, with max |difference| 0.0 for LVP, acc_y and ECG, and "SHA-256 equal: False". acc_x enters only through the grouping hash, and acc_z is not compared in the output, so "identical… acceleration" is shown for acc_y and acc_x, not for acc_z.
- **Distinct count.** Cell 13 prints "distinct recordings: 287". The finding gives no `versions` or `fixed_in`.
- **Rating.** Critical is the right rating. One recording is deposited as two under different intervention labels, and at most one label can be right. Nothing in the files or checksums shows it. An analysis that takes the labels as given compares AP109's ischemia with its own esmolol recording in Table 3 series 1.

Finding 4 (MK lag) is rated major, which is acceptable while the data cannot show a clock offset; if they did, it would be critical. Its numbers ("MVO 73.8%, MVC 81.5%… 96.5% and 95.9%", "12 to 20 ms") do not match cell 32 (78.02, 87.47, 96.21, 94.92; 12 and 22 ms).
