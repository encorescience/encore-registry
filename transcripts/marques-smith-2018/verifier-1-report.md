**Verifier report: Marques-Smith et al. 2018 (doi:10.1101/370080) on CRCNS spe-1, round 1**

The claims file has 25 claims. The notebook tests 24 and treats one as blocked.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| dataset-43-cells-patch-modes | reproduced | Cell 13: 43 archives and 43 table rows; 30 cell-attached voltage-clamp, 8 cell-attached current-clamp, 5 whole-cell. |
| distance-range | reproduced | Cell 15: mean 59.59 µm, sample SD 33.98 µm, min 10.07 µm, max 143.98 µm. All are within tolerance. |
| depth-mostly-layer-5 | reproduced | Cell 17: 36 of 43 cells lie at 700–1,500 µm. |
| inclusion-21-of-43 | partially_reproduced | Reading (a) gives 24 included cells and 1 non-canonical cell (only c20), both outside tolerance. Reading (b) gives 21/16/2/4, but its 4 non-canonical cells are copied from the figure. Its 16 cells below 10 µV are table values, not computed PSTAs, and two of them are at 9.4 µV. Only the 2 cells with fewer than 200 spikes (c17 with 117, c43 with 186) are confirmed from the data. |
| clear-eap-vs-undetected-depth | reproduced | Cell 21: Mann-Whitney p=0.743, Kolmogorov-Smirnov p=0.866; depth against distance Spearman p=0.884. |
| firing-rate-not-correlated-with-amplitude | partially_reproduced | Cell 23: r=0.183, p=0.241. The p-value is ≥0.05, but r is outside 0.115±0.0115. |
| interneurons-5-of-21 | reproduced | Cell 25: exactly c7, c12, c16, c18 and c22 (23.8%), and 21 of 21 agree with the table's Cell Type. Caveats: 11 of the PSTAs come from the first 270 s only, and 3 cells needed the fallback (problem 5). |
| interneurons-lower-amplitude | partially_reproduced | Cell 27: the pyramidal-cell median (66.0 computed, 66.7 from the table) matches 64.4. The interneuron median (16.7 computed, 14.1 from the table) misses 12.7±1.27. Interneurons are still the lower group. |
| distance-not-different-pc-in | reproduced | Cell 29: exact test U=31, p=0.495. Medians 67.6 and 72.2 µm; GraphPad-method IQRs 57.2 and 35.6 µm match exactly. |
| distance-major-factor | not_reproduced | Cell 31: Spearman of amplitude against distance over 43 cells gives r=−0.005, p=0.98, so the criterion's correlation fails. Among the counts, the 3 cells at 60–100 µm above 200 µV match. Within 50 µm the count is 12 (tolerance 14±1.4); within 60 µm it is 13, which matches. |
| sessions-classified | not_reproduced | Cell 33: mixed 6 and clear-only 3 match, but clear-then-undetected is 3 (claim 2) and undetected-only is 3 (claim 4). The candidates are 5, not the named 7. This criterion cannot be met as written (problem 3). |
| predicted-channel-accuracy | not_reproduced | Cell 35: 10 of 21 by the Methods formula (main reading) and 13 of 21 by the table's chan_predicted. Both miss 15±1.5. The variant is borderline: with the table's own chan_highest it gives 14, which is within tolerance (problem 1). |
| fig3-c46-example | reproduced | Cell 37: 6,805 spikes with the Methods' 100 Hz filter (6,803 in the file); highest channel 181. |
| fig5-detection-nine-cells | partially_reproduced | Cell 39: reading (a) finds 10 cells, outside 9±0.9. Reading (b) finds 9 (with c27 in place of c24), but c37's ratio is 0.952, not ≥1, so only the count matches. |
| fig5-below-threshold-undetected | not_reproduced | Cell 41, main reading (both in µV): 3 of the 14 cells below 0 (c19, c21, c27) have ratio ≥0.5, and c22's ratio is 0.207, not <0.1. Under the code's mixed-unit variant the first part holds (0 exceptions), which would be partial. |
| fig6-spikes-retained | partially_reproduced | Cell 43: the main reading (reference = the PSTA's features) retains 53.6%, far from 85.4±8.5. The code's reference (mean of per-spike features) gives 85.1% (mixed units) and 85.4% (µV). |
| fig6b-feature-cv | reproduced | Cell 45: under the main reading 6 of 7 CVs are within tolerance (half-width 21.2 misses 24.8). Peak-peak amplitude is lowest and symmetry highest. |
| fig6b-sd-under-20-and-30-percent | reproduced | Cell 47: under the main reading the four features are below 20% and half-width and ratio below 30%. |
| fig6c-amplitude-decline | reproduced | Cell 49: slopes are negative in 7, 7 and 6 of 9 cells for the three amplitude features. None of the other four reaches 8 of 9 with one sign (all sign tests p≥0.18). |
| fig6-c14-amplitude-drift | partially_reproduced | Cell 51: with the main retention the start is 106.5 µV (tolerance 108–132) and the end 88.5 µV matches. With the code's retention both match (118.8 and 94.0 µV). |
| fig7-waveform-classes | reproduced | Cell 53: 194 waveforms without a spike, 707 classified; mean shares 45.5%, 47.6% and 7.0%. All are within tolerance. |
| fig7-waveform-locations | partially_reproduced | Cell 55: 62% of biphasic-negative waveforms lie between 8 rows below and 4 above, and the triphasic median offset is 4 rows; both hold. But 14 biphasic-positive waveforms lie at +25 rows, more than 24 rows above. |
| fig7ab-c21-early-negative-below-soma | reproduced | Cell 57: the earliest minimum is on channel 181, 4 rows below the soma row, at −0.433 ms against −0.267 ms on the highest channel. The margin is one sample (problem 10). |
| fig7a-c24-waveform-progression | reproduced | Cell 59: highest channel 218, its waveform is biphasic negative, and above it the triphasic median offset (5) is below the biphasic-positive one (19). |
| rig-alignment-in-air | blocked (data_missing) | I listed the archive myself. It holds only `data/c*.tar.gz`, `Data_Summary.xlsx`, `Recording_Catalogue.pdf` (one page of figures per cell, according to the data description), the descriptor, the checksums and the file list. No calibration measurements are there, and no part of this claim can be tested. |

## B. Problems

1. **[affects a conclusion]** Cells 7, 35 and 27. Eleven included cells were read for their first 270 s only. Their PSTAs are centred on `extracellular_spikes.npy` + 5 samples, an offset that is unknown for these cells. As a result the computed highest channel differs from the table's for c4, c7, c22 and c44, and c22's amplitude is 32.1 µV against the table's 16.6.
   - For predicted-channel-accuracy, c44 (172 here against 175 in the table) flips the table variant from 14 of 21 (within tolerance) to 13 of 21 (outside). I checked this against the table itself.
   - The computed interneuron median also rests on these partial PSTAs.
2. **[affects a conclusion]** Cell 19, inclusion-21-of-43.
   - The 16 cells below 10 µV are taken from the table, not computed as the criterion asks, and two of them sit at 9.4 µV. The notebook's own computed-against-table differences reach +22% to +93% for the partially read cells, so either could cross 10 µV.
   - Reading (b) copies the non-canonical cells from the figure, so it cannot test the count of 4.
3. **[affects a conclusion]** Cell 33 and the claims file. The paper's seven dark-neuron candidates include c2 and c15, which are both among the 21 included cells (Supplement to Figure 4-1B). The criterion defines "clear EAP" as the inclusion set, so it can never return the named list. This is a misreading in the claims file, or an inconsistency in the paper, and the notebook does not flag it. The session counts (3 clear-then-undetected, 3 undetected-only, against 2 and 4) also show that the paper's grouping is not the 21.
4. **[affects a conclusion]** Cell 35. The notebook reconstructs "targeted channel depth" as the distance from the probe insertion point to the Chan coordinates.
   - That is the notebook's own assumption, and it does not reproduce the table's chan_predicted for 8 of the 21 cells (differences of 4 to 6 channels).
   - The Methods' 137 µm offset between the probe tip and the deepest channel is not addressed.
   - The main-reading result (10 of 21) rests on this assumption.
5. **[does not affect a conclusion]** `spike_features_adaptive`, cell 25. The code as written raises an error on c16, c18 and c22. I tested the helper on synthetic waveforms: the fallback fires only for troughs narrower than about 5 samples, and its half-widths match the true width (0.067 ms for a 0.079 ms trough). So the interneuron labels are not an artefact of the fallback. Because the paper's code must have run on these cells, the PSTAs here probably differ from the paper's (partial reads).
6. **[does not affect a conclusion]** `stream_cell` and `_preprocess`. The paper's file 1 writes the `filtfilt` output into the int16 memmap (truncation) and truncates the common median with `.astype(int)`. The helper rounds instead, which can change the 7×MAD threshold by a few bits. No detection ratio or x value lies close enough to 0.5 or 0 to flip.
7. **[does not affect a conclusion]** Cell 23 has a leftover comment, `# variant: rate from the probe file lengths`, with no code under it. I also checked that the table in the paper's code repository has the same MD5 as the CRCNS `Data_Summary.xlsx`. The paper's own `spearmanr` line on that table gives r=0.183, so the 0.115 in the paper cannot come from this table.
8. **[does not affect a conclusion]** `classify_waveform`. The fallback branch offsets its indices by `j-10` while slicing from `max(j-10, 0)`, which is wrong when j<10; the original code uses negative slicing. This is an edge case.
9. **[does not affect a conclusion]** Cell 41. The thresholds come from the 30-channel block around the table's chan_highest, not the computed highest channel; the two differ for 4 partially read cells.
10. **[does not affect a conclusion]** Cell 57. Channel 181 (row −4) is earlier than rows −6 to −10 by one sample (0.033 ms). The "1 to 4 rows" test passes by that single sample.
11. **[does not affect a conclusion]** Cell 55. The "none beyond 24 rows" test fails only on row +25, the last row in the window (500 µm).
12. **[claims file, affects a conclusion]** distance-major-factor. Judging "major factor" with a Spearman test over all 43 cells, including the 12 to 14 nearby cells with small EAPs that the paper itself names as exceptions, is the reader's own test. It arguably misreads the paper's qualitative statement; the outcome rests on it.

## C. What I could not check

- **Full-recording PSTAs for the 11 partially read included cells.** I could not see their highest channel, amplitude or features. Adding full-read highest channel and amplitude, at least for c44, c22, c4 and c7, would settle predicted-channel-accuracy and the computed interneuron amplitudes.
- **The two 9.4 µV cells.** A data-computed PSTA amplitude for these cells, and ideally for all 16 cells below 10 µV, would make the count of 16 come from the data.
- **The c16, c18 and c22 features.** Their half-width under the Methods' definition (width at half the negative peak) and at the code's starting threshold were not printed; either would confirm the interneuron labels without the fallback.
- **Detection under the code's rounding.** I could not confirm the detection ratios and thresholds with the paper's truncation to int16 applied; adding that variant would do so.
- **The paper's grouping for sessions-classified.** I could not recover which grouping gives the paper's 2 and 4 session counts and the seven candidates. Printing the cells that are "without clear EAP" in Supplement to Figure 4-3D would let it be compared.
- **Recording_Catalogue.pdf (47 MB).** I did not open it; according to the data description it holds only per-cell figures.
