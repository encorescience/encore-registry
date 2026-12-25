**A. Outcomes**

All 29 claims in the claims file are tested and none is blocked. My count is 24 reproduced, 2 partially reproduced and 3 not reproduced.

| Claim | Outcome | Reason |
|---|---|---|
| metadata-table-link | reproduced | Cell 8: 132/132 files match one row. Age and sex agree 121/121 and solution 132/132. Drift is within 1 mV for 125/132 (94.7%, threshold 90%). |
| human-cells-subjects | partially_reproduced | The deposit holds 121 files and 36 patient ids. Dropping the 3 QC failures gives 118 files and 35 ids (17 M, 18 F), but 114 distinct cells (cell 20), within 10% of 118. If the five double-id pairs are merged there are 30 people, and neither count matches. |
| mouse-cells-subjects | reproduced | Cell 22: 11 files, all P21, L5 and blockers, 1 interneuron. Five mice is inferred from 5 recording days, which I confirmed from session dates in the archive. The deposit itself has 11 subject ids; counting those literally would make this partial. |
| total-recordings | reproduced | 121 + 11 = 132 (cell 24), confirmed in the archive API. |
| table1-human-condition-counts | reproduced | Cell 26: all 12 numbers match, counting files and patient ids. With merged people the aCSF subjects are 18, not 19. |
| fig1-region-sex-counts | reproduced | Cell 28: 60/43/8/7 cells and 17/16/1/1 subjects. All frontal and parietal cells are L5 in aCSF. |
| human-age-distribution | reproduced | Cell 30: 40.51 ± 12.03, range 21 to 59, n = 35. The as-deposited 36 ids (40.22 ± 11.98) also pass. |
| morphologies-neuromorpho | reproduced | Cell 32: reading b gives 7/7 human neocortex and 7/7 deposited; reading a gives 6/7 deposited. The layer, solution and sex of the seven files under b match Figure 1. |
| qc-baseline-drift | partially_reproduced | Cell 34: 2 of 132 deposited recordings exceed 10 mV (13.29 and 10.22), under the 10% limit. Both are marked as QC failures in the paper's table. |
| stimulus-durations | not_reproduced | Cell 36: 109/132 (82.6%) are within 540 to 1,100 ms, below the 90% needed for partial. This depends on the stored sampling rates (problem 1). |
| fig2-example-traces | not_reproduced | Cell 38: rheobase is 150 pA in both human cells, with 0 spikes at 100 pA. Only the mouse meets every part (1 of 3; partial needs 2). |
| fig3a-blockers-raise-input-resistance | reproduced | Cell 42: 208 against 80.9 MΩ, t(18.8) = 4.94, p = 9.3e-5. The direction and significance hold under F2 and F3, but one mean leaves tolerance in each. |
| fig3b-species-input-resistance | reproduced | Cell 48: p = 0.21 (F3: 0.172). This rests on four mis-scaled mice; without them p = 0.004, with human higher. |
| fig3c-blockers-no-effect-ap-width | reproduced | Cell 44: t(28.1) = 1.14, p = 0.265. |
| fig3d-species-ap-width | reproduced | Cell 52: 2.25 against 1.545 ms, p = 0.0355. With one mean per subject p = 0.33. |
| fig3e-blockers-no-effect-rate | reproduced | Cell 46: t(40.4) = 0.259, p = 0.797. |
| fig3f-species-rate | reproduced | Cell 50: t(25.4) = -0.071, p = 0.944. |
| fig4a-nmdg-raises-input-resistance | reproduced | Cell 55: 266 against 179.5 MΩ, t(16.3) = 2.50, p = 0.0235. F3 puts both means outside tolerance. With one mean per subject p = 0.068. |
| fig4b-cutting-solution-sag | reproduced | Cell 57: p = 0.752. |
| fig4c-example-hyperpolarization | reproduced | Cell 40: both cells are L23 with blockers and the stated cutting solutions. Steps differ by 8.3 to 9.1%. Deflection is 71.3 against 41.3 mV. |
| fig5a-lobe-input-resistance | reproduced | Cell 59: χ² = 2.782, p = 0.249. F2 and F3 agree. |
| fig5b-sex-input-resistance | reproduced | Cell 63: F1 gives t(69.3) = -1.33, p = 0.189. F2 gives p = 0.0438, so the absence depends on the floor. |
| fig5c-lobe-sag | reproduced | Cell 61: χ² = 3.499, p = 0.174. |
| fig5d-sex-sag | reproduced | Cell 65: p = 0.951. |
| epileptogenic-tissue-by-lobe | not_reproduced | Cell 67: 0 of 15 frontal and parietal cells carry the label. The only labelled cell is temporal. |
| fig6-age-input-resistance | reproduced | Cell 69: R = -0.011, p = 0.92 (printed: -0.0048, 0.97). No variant is significant. |
| fig6-seizure-duration-input-resistance | reproduced | Cell 71: R = -0.017, p = 0.88. |
| fig6-age-sag | reproduced | Cell 73: R = 0.132, p = 0.241. L5 cells alone, the population in the legend, give p = 0.0365. |
| fig6-seizure-duration-sag | reproduced | Cell 75: R = 0.105, p = 0.35. L5 cells alone give p = 0.0478. |

**B. Problems**

1. **[affects a conclusion]** `mains_peak`, cells 5 and 6: the sampling-rate check cannot rule out the most relevant error, a rate stored at half its true value.
   - In that case 60 Hz mains appears at 30 Hz, outside the 35 to 90 Hz search band, and the 120 Hz harmonic appears at exactly 60 Hz.
   - I ran the function on synthetic traces with a true rate of 20 kHz stored as 10 kHz. It returned a clear 60 Hz peak whenever a 120 Hz harmonic was present.
   - The 23 files outside the range have steps of 1.200 or 1.224 s, twice 600 or 612 ms, and the Methods state 20 kHz. If those rates were halved, stimulus-durations would be reproduced.
   - Only 3 of the 23 have a clear peak. The outcome follows the files as stored, but cell 6 overstates the support for it. AP widths and rates in those cells depend on the same point.

2. **[affects a conclusion]** Cells 11, 12 and 20: the unit of "subject" and "cell" decides human-cells-subjects.
   - Patient ids give 35. The notebook's merge gives 30, or 31 for all files.
   - Session dates in the archive confirm that each of the five pairs shares a recording day.
   - The merge is an inference. Two pairs disagree on age, one of them also on sex. Patients 1808 and 1809 also share a day (2018-03-20) with different age and sex, so a shared day alone is not proof.
   - The conclusion should state both counts and the reading used.

3. **[does not affect a conclusion]** Cell 48: fig3b meets its criterion only with four mouse recordings whose spikes are 147 to 181 mV. Removing them reverses the direction and gives p = 0.004. The halving variant (p = 0.96) uses a factor the author assumed, stated as approximate in cell 17. The write-up must carry this caveat.

4. **[does not affect a conclusion]** Cell 14: the voltage-scale check looks only at spike peaks above 70 mV, a cutoff of the author's own.
   - Human recordings from the same period are not examined for a scale error. All NMDG subjects have 2018 ids (18xx), and the mis-scaled mice are from January and February 2018.
   - The NMDG example 18320021 settles near -152 mV (cell 40 figure), and the lowest stored voltage in any file is -235 mV (cell 3). Neither is discussed.
   - A scale error there would undermine fig4a and fig4c, though both criteria are met as written.

5. **[does not affect a conclusion]** Cell 55: cutting solution is confounded with layer (NMDG 10 L23 and 2 L5; sucrose 4 L23, 5 L3c and 16 L5) and with recording period. The layer counts are printed without comment.

6. **[does not affect a conclusion]** Cell 42: in fig3a the current floor is fully confounded with the solution. All 18 blocker cells use -100 pA and all 40 aCSF cells use -500 pA. With a common floor the difference falls from 127 to 72 to 78 MΩ but stays significant. This should be stated beside the result.

7. **[does not affect a conclusion]** `process`: F2 and F3 change the floor but keep the baseline interval by group (0.05 or 0.0001 s). The claims file does not set the interval for these variants, and the notebook does not state the choice.

8. **[does not affect a conclusion]** Cell 32: two reconstructions disagree with the deposited metadata, without comment. NMO_159991 is a 42-year-old woman, left or right side aside, while its file says a man of 57 and left. NMO_194161 is from the left side, while its file says right. The six shared ids are typed in, with no output showing their source.

9. **[does not affect a conclusion]** Cell 8: the table's drift for 18129009 is 10.07 mV and the recomputed value is 3.05 mV. That recording is excluded only on the table's label, and the recomputation does not support the exclusion.

10. **[does not affect a conclusion]** Claims file: the thresholds of the link claim were written after the author had joined the files to the table, as the file discloses. The drift result (94.7%) passes a 90% threshold but would miss 95%.

11. **[does not affect a conclusion]** `code_window`: if the last sweep has a 0 pA step, the rule returns the whole sweep (confirmed on synthetic input). Cell 5 shows a largest discrepancy of 0.8 ms from the half-amplitude window, so no file here is affected.

I found no misreading of the paper's text in the claims file. Its sample-size argument for pooling 81 cells in Figure 6 holds: I recomputed ranges of 45 to 87, 79 to 100, 76 to 92 and 67 to 82. `welch` matches SciPy on synthetic data, and the printed summary statistics reproduce the reported p-values for fig3a, fig4a and fig5b. There is no model training, so leakage does not arise.

**C. What I could not check**

- **True sampling rates of the 23 files with long steps.** Add a per-file spectrum from 20 to 200 Hz with power at 30, 60, 120 and 180 Hz, plus the rate in the ABF header and any independent timing.
- **Voltage scale of the 2018 human recordings.** Add per-subject spike height, baseline against the typed RMP, and minimum voltage, split by cutting solution.
- **Number of mice.** The notebook blanks the table's `subject_id` for mouse rows (cell 8). Printing it would test the inference from recording days.
- **Fidelity to the paper's code.** I did not open the repository or IPFX 1.0.3, neither being among my materials. That covers the `get_stim_info` rule, the notebook 07 call, the `idmap` dictionaries, the NeuroMorpho lists and the claim in cell 4 that the unit errors cancel. Quoting the relevant source lines and printing the IPFX version would help. The close match to the paper's statistics is indirect support.
- **`analyze` and `load`.** I did not run them, because IPFX, pynwb and the data were not available here. A table of per-cell features, sweeps used and rheobase would allow independent recomputation.
- **The epileptogenic label.** I saw only the notebook's counts. The raw `is_epileptogenic` values by lobe would show whether the label is absent or miscoded in the table.
- **Numbers printed only in figure images** (Figures 1, 2, 4C and 6). I took these from the claims file, since `paper/` holds text only.
