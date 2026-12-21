**Verifier report, round 1: Browe et al. 2023 (doi:10.7554/elife.81978), Dryad 44j0zpchc v219238**

The claims file has 40 claims and the notebook has a section for each. My outcomes: 31 reproduced, 7 partially reproduced, 2 blocked.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1a-ho2-in-chat-neurons | blocked (data_missing) | Only immunohistochemistry images could test this. Dryad's file list (I queried it) has 45 xlsx files and README.docx, and no images. |
| fig1b-subnetwork-chrmp | reproduced | The deposited per-slice percentages (Figure 5A '<50%' rows) give 19.43 ± 3.37 against the paper's 19.43. Reading (a), by area, gives 17.57, also within tolerance (cell 21). |
| fig1c-irs-prebotc-chrmp | reproduced | 0.279 → 0.406, paired t p = 0.0206, both means within tolerance (cell 23). The deposited baseline SEM is 0.039, so the paper's "0.39" is a misprint, as the claims file assumed. |
| fig1c-irs-xii-chrmp-unchanged | reproduced | p = 0.701, the same as the paper (cell 25). |
| table1-chrmp-frequency-amplitude | partially_reproduced | XIIn frequency p = 0.0436 (paper 0.044). The other three are p ≥ 0.14. All means are within tolerance. This is the partial pattern the criterion names (cell 27). |
| fig1d-io-ratio-chrmp | reproduced | 1.073 → 0.596, p = 8e-7, both within tolerance. Means are over at most 25 deposited cycles, a deviation the claims file allows (cell 29). |
| fig1e-transmission-chrmp | reproduced | 94.13 → 75.10, p = 6e-7, exact means (cell 31). |
| fig1f-failures-across-burst-areas-chrmp | reproduced | Readings (a) and (b) of "many" both hold: 57.4% of untransmitted bursts against 9.2% of transmitted are at or below 0.5. "A range" holds: failures fall in 15 of 15 bins above 0.5 (cell 33). |
| table1-ho2-null-frequency-amplitude | partially_reproduced | Frequency holds (Student p = 0.0006 for both regions). XIIn amplitude gives Student p = 0.04984 and Welch p = 0.020, both below 0.05, so the amplitude claim of absence fails under the criterion (cell 35). |
| fig2b-irs-prebotc-ho2-null | partially_reproduced | Student p = 0.036 with HO-2 null higher, but both means are outside tolerance: wild-type 0.223 against 0.323, HO-2 null 0.386 against 0.419 (cell 37). |
| fig2c-irs-xii-ho2-null | reproduced | Student p = 0.0178, both means within tolerance (cell 39). |
| fig2d-io-ratio-ho2-null | partially_reproduced | p = 1e-6 in the stated direction, but the wild-type mean is 1.087 against 1.023 ± 0.03 (cell 41). |
| fig2e-transmission-ho2-null | reproduced | 98.21 against 64.11, p = 1e-7, exact means (cell 43). |
| fig2f-failures-across-burst-areas-ho2-null | reproduced | Reading (a) 0.571 against 0.112, reading (b) 0.571, failures in 14 of 15 bins above 0.5 (cell 45). |
| fig3b-premotor-transmission-unchanged | reproduced | I/O p = 0.373 (paper 0.816) and transmission p = 0.312, both ≥ 0.05. Means are within tolerance (cell 47). |
| fig3c-premotor-to-xii-reduced | partially_reproduced | The transmission part holds: p = 0.041, exact means. The I/O part is blocked (data_missing): the README lists a baseline I/O file that is not on Dryad, which I confirmed from the API file list (cells 12, 49). |
| fig4a-drive-current-chrmp | reproduced | p = 0.0037, exact means (cell 51). |
| fig4b-action-potentials-chrmp | reproduced | p = 3e-5, exact means (cell 53). |
| fig4c-rheobase-inspiratory-chrmp | reproduced | p = 0.0071, exact means. It still holds without the 3 duplicated rows (p = 0.017) (cell 55). |
| fig4s1-rheobase-noninspiratory-chrmp | reproduced | p = 0.0117, exact means (cell 57). |
| fig5b-subnetwork-disinhibition | reproduced | Student p = 0.0197, means 19.43 and 6.72 (cell 59). |
| fig5c-irs-disinhibition | reproduced | Student p = 0.0193, means within tolerance (cell 61). |
| fig6a-cse-in-chat-neurons | blocked (data_missing) | No images in the archive (API file list). |
| fig6b-h2s-xii-ho2-null | reproduced | Dunnett p = 2e-7 for HO-2 null XIIn and 0.88 for inferior olive, exact means (cell 64). |
| fig6d-nahs-transmission | reproduced | All four means within tolerance and falling with dose. The deposit has n = 9 at 100 µM (cell 66). |
| fig6e-nahs-io-ratio | reproduced | All means within tolerance and every NaHS mean below control. The ANOVA (p = 0.071) is reported only; the paper gives no p (cell 68). |
| fig7b-corm3-io-ratio | reproduced | 0.651 → 1.056, p = 0.0092, both within tolerance (cell 70). |
| fig7c-corm3-transmission | reproduced | p = 0.031 (paper 0.020), exact means (cell 72). |
| fig7e-double-null-io-ratio | reproduced | HO-2:CSE null mean 1.018 is within tolerance. Against all 11 HO-2 null slices p = 0.006; against the "Slice 1–7" variant p = 0.024 (cell 74). |
| fig7f-double-null-transmission | reproduced | p = 0.00073 (paper 0.0007), mean 91.57 (cell 76). |
| fig8b-lpag-io-ratio | partially_reproduced | p < 0.05 under both subset readings, but the L-PAG mean is 1.141 against 1.01 ± 0.03 (cell 78). |
| fig8c-lpag-transmission | reproduced | p = 5.9e-5, mean 95.92 (cell 80). |
| fig8e-lpag-drive-current | reproduced | Mann-Whitney p = 0.00067 matches 0.0007, and Student p = 0.046. Exact means (cell 82). |
| fig8s1-prebotc-not-rescued | partially_reproduced | Subnetwork part holds: Dunnett p = 0.25 and 0.40, with both treated groups lower. The IrS AMP part is blocked (data_missing): the archive's only Figure 8 supplement file holds subnetwork data alone (cells 4, 84). |
| fig9a-apamin-drive-current | reproduced | Exact Wilcoxon p = 0.03125 matches the paper (paired t p = 0.135). Exact means (cell 86). |
| fig9b-apamin-action-potentials | reproduced | Wilcoxon p = 0.0156 and paired t p = 0.013, means within tolerance (cell 88). |
| fig9c-apamin-rheobase | reproduced | Wilcoxon p = 0.0156 matches (paired t p = 0.11), exact means (cell 90). |
| fig9s1c-tolbutamide-network | reproduced | Transmission p = 0.76 and I/O p = 0.0032 (paper 0.83 and 0.037). All means within tolerance (cell 92). |
| fig9s1def-tolbutamide-neurons | reproduced | Wilcoxon p = 0.375, 0.125 and 0.219, identical to the paper, with exact means (cell 94). |
| table2-chrmp-and-ho2-null-alike | reproduced | Frequency Student p = 0.0002 with HO-2 null faster. The six absences have Student p from 0.097 to 0.84. HO-2 null subnetwork (16.70) and IrS under reading (a) (0.386) are within tolerance (cell 96). |

### B. Problems

1. **[affects a conclusion]** Cell 35, table1-ho2-null: the recomputed XIIn amplitude p is 0.04984 under Student's test and 0.020 under Welch's. Both fall below the 0.05 threshold the criterion sets, so the claim can only be partially reproduced. The sheet's own P-Value row prints 0.0502, which neither test reproduces, and the notebook does not look into why. The verdict depends on a difference in the fourth decimal place.
2. **[does not affect a conclusion]** Cell 29: baseline and ChrMP459 I/O slices are paired by column position even where the headers differ ('220613C'/'220613B', '20d15000'/'20d15000A', 'Slice 1.2'/'Slice 1 .1'). Nothing checks that these are the same slice. With p = 8e-7 the result does not change.
3. **[does not affect a conclusion]** Cells 74 and 78: the "Slice 1–7 of Figure 2D" subset is the notebook's own pick. Cell 15 argues against it: only 2 of the 7 HO-2 null transmission values in Figures 7F and 8C appear among Figure 2E's 11. The fallback the criterion prescribes (all 11) was also run, and both readings give p < 0.05.
4. **[does not affect a conclusion]** Cell 49: the file named "preBotC - premotor IO Ratio ChrMP" for Figure 3C is assumed to hold premotor-to-XIIn values. The reasoning is plausible (35 zero cycles, values differ from the Figure 3B file) but unverified, and it only feeds a mean check.
5. **[does not affect a conclusion]** Module docstring and cells 21, 33, 59: treating the bin label as the upper edge is reasonable, since there is no "0" bin. Under the lower-edge reading, reading (b) for fig2f falls to 154/310 = 0.497 (from the cell 45 counts), but reading (a) still holds, so neither fig1f nor fig2f changes.
6. **[does not affect a conclusion]** Cell 21: Figure 5A's '<50%' counts do not match the area-bin counts, which differ per slice by −29 to +7 points. The notebook never establishes what measure the deposited classification uses. The criterion accepts the deposited percentages, and the area reading is also within tolerance.
7. **[does not affect a conclusion]** Cells 74 and 78: the deposited SEMs are 0.059 for HO-2:CSE null I/O and 0.119 for L-PAG I/O, against 0.02 and 0.03 in the paper. This suggests the 25 deposited cycles are not the paper's 120 s window. The notebook does not discuss it, but the criterion already accepts plotted cycles as a deviation.
8. **[does not affect a conclusion]** Cell 19 says the README lists 47 workbooks. Cell 4 shows its table of contents lists 46; "File Count: 47" includes the README itself.
9. **[does not affect a conclusion]** The notebook correctly finds and runs variants for these data-integrity issues:
   - duplicated rows and columns in 4A, 4C, 1E, 1D and 3B;
   - four Figure 2E "HO-2 null" values identical to wild-type ChrMP459 values in Figure 1E;
   - control transmission above 100% in Figure 6D;
   - a '% Sub' cell set to 0 where its counts give a nonzero percentage.

   None of them changes an outcome.

I tested the helpers on small hand-built inputs, using a temporary environment because this one had no scipy. `io_means`, `burst_area_bins`, `sub_sheet`, `duplicate_columns` and `wilcoxon_exact` (including a zero difference) behaved as intended. `sub_sheet` needs each group name to sit above its label column; the real file fits this, since cell 84 gets n = 11, 6, 5. Every number in the notebook comes from the loaded files, nothing is fit or trained, and the units check out (Figure 7F fractions are scaled ×100; drive currents are negative pA).

### C. What I could not check, and which output would have let me

- **Excel layouts.** I did not download the data, so I could not see the raw layouts. These outputs would have let me check the parsing:
  - the raw first rows and column-0 labels of the Figure 1F, 2F and 5A workbooks (bin labels, group headers);
  - the 'Cummulative XIIn' sheet of Table 1 as stored.
- **The 0.0502 in the Table 1 sheet.** Loading the workbook with `data_only=False` and printing the formula in the XIIn AMP P-Value cell would show which test produced it, and would settle problem 1.
- **Slice pairing in Figure 1D.** A table of Figure 1D baseline and ChrMP459 headers next to the Figure 1E row order and Table 2 ChrMP.3 headers would show whether the positional pairing is right.
- **Slice identifiers.** The README descriptions for the Figure 3C I/O file and the Figure 7F and 8C HO-2 null groups would show which slices they are.
- **Gaps in I/O columns.** Per-slice counts of empty, "N/A" and zero cells in the I/O files would confirm that gaps are non-events and failures are zeros. The cycle shares in cell 11 roughly support this but do not prove it.
- **Archive check for the blocked parts.** The Dryad API gives one version (219238) and 46 files (546,718 bytes). There are no images, no Figure 3C baseline I/O file, and the only Figure 8 supplement workbook has subnetwork data alone. Nothing more of fig1a, fig6a, the fig3c I/O part or the fig8s1 IrS part can be tested from the archive.
