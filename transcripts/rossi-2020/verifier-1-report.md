## Verifier report, round 1: Rossi et al. 2020 on MMASH 1.0.0

The claims file holds 24 claims, all tested and none treated as blocked. My outcomes are 7 reproduced, 11 partially reproduced, 6 not reproduced and 0 blocked.

"Main" is the notebook's main reading: malik / time / clock / random / adjacent / ES (a). Cell numbers count from 0.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| data-5min-windows | reproduced | Cell 13: 6154 clock-aligned windows, or 6142 from the first beat, against 6130 ± 613. Cumulative beat time gives 4693, but one reading is enough. |
| preproc-artifact-fraction | not_reproduced | Cell 15: malik gives 2.91 ± 4.43% and kamath 2.33 ± 4.37%, against 2.18 ± 1.29%. Kamath matches the mean, but no rule matches the SD. User 4 (about 21% flagged) drives the SD. |
| table1-sdnn-descriptive | partially_reproduced | Cell 18: both orders hold, but 0 of 17 values are within tolerance (5 min SDNN 85.0 ± 47.6 against 72.7 ± 30.2). The closest reading has 2 of 17. |
| table1-sdnn-agreement-no-missing | partially_reproduced | Cell 20: the trends hold, with 3 of 20 values within tolerance. ES runs 0.03 to 0.43 against 0.20 to 0.67. |
| table1-sdnn-agreement-70-missing | partially_reproduced | Cell 22: the 70% against 0% directions hold, with 2 of 20 within tolerance. |
| table2-rmssd-descriptive | partially_reproduced | Cell 24: the orders hold under main with 0 of 17 within tolerance. A karlsson reading reaches 13 of 17. |
| table2-rmssd-agreement-no-missing | partially_reproduced | Cell 26: every ES is below 0.2, with 7 of 20 within tolerance. The best reading has 11. |
| table2-rmssd-agreement-70-missing | partially_reproduced | Cell 28: the directions hold under main, with 3 of 20 within tolerance. |
| sdnn-2min-small-es | partially_reproduced | Cell 30: the largest ES is 0.245, so the class holds, but 0 of 4 extremes are within tolerance. |
| sdnn-1min-larger-es | not_reproduced | Cell 32: the smallest ES is 0.27, below 0.405. Cell 42 shows 30 s ES of 0.44 to 0.46 at 0 to 10%, so the 30 s part fails too. |
| sdnn-no-systematic-error | reproduced, resting on an assumption, low confidence | Cell 34: with 22 participants, 0 of 21 rows are significant. With pooled windows, 21 of 21 are. I follow the n = 22 reading because the paper's own printed r values contradict its text under pooling. |
| rmssd-30s-trivial-es | reproduced, fragile | Cell 36: karlsson / time / first / adjacent gives 0.173, 4.48 and 23.4, all within tolerance. Only 2 of 72 readings do this, and main is partial. |
| rmssd-no-systematic-error | not_reproduced | Cell 38: under main, 12 of 33 rows are significant with n = 22 and 33 of 33 with pooled windows. No combination gives zero. |
| rmssd-70-short-small-es | not_reproduced | Cell 40: ES at 70% is 0.133 (1 min) and 0.176 (30 s). Neither passes 0.2. |
| sdnn-bias-grows-shorter-window | reproduced | Cell 42: all 7 percentages hold under main and under all five seeds. |
| sdnn-window-length-over-missing | reproduced | Cell 44: the smallest rise with length is 0.395, and the largest rise with missing values is 0.221. |
| missing-values-small-effect | reproduced, borderline | Cell 46: all 10 directions hold, and the largest SDNN ES rise is 0.198 against a bound of 0.2. |
| es-change-rmssd-vs-sdnn | not_reproduced | Cell 48: the order is reversed under main in all three readings, for example rMSSD 0.061 against SDNN 0.100 in (a). |
| rmssd-es-increase-50-70 | partially_reproduced | Cell 50: the 70% rise exceeds the 50% rise in every window, but the means are 0.032 and 0.062 against 0.05 and 0.15. |
| table3-spearman-5min | partially_reproduced | Cell 56: the stated orders hold in 28 of 54 readings, including all cumulative-time readings with spectra (a) and (b). At most 1 of 10 values is within tolerance. Main with (a) or (b) narrowly fails (LF 0.898 above VLF 0.876). |
| table4-5min-spectrum | partially_reproduced | Cell 58: shares and LF/HF are within tolerance in 4 of 54 readings, for example karlsson / time / cumulative / (a). No absolute-power match goes with them. The criterion asks for "one reading". Main fails (VLF share 38.7%). |
| fig1-ultrashort-lose-vlf | reproduced | Cell 62: VLF falls at every step, LF and HF ES are below 0.2 at 0%, and all are below 0.5. 28 of 36 readings agree. |
| table4-vlf-totalpower-es | partially_reproduced | Cell 64: the classes of reading (a) hold, but total power is also trivial at 3 and 2 min for every percentage. 19 of 35 cells match. |
| table4-missing-shifts-bands | not_reproduced | Cell 66: LF rises instead of falling at 4, 3 and 2 min, and HF falls at 30 s. LF/HF at 4 min and 70% is 1.39 against 0.69. All 36 readings fail. |

### B. Problems

1. **[affects a conclusion] Asymmetric outcome rule (`rossi_criteria.outcome`, cell 0).**
   - One matching reading is enough for "reproduced". Otherwise only the main reading counts, even when other readings are partial.
   - The notebook says "as the criteria say", but the claims file does not give the fallback to the main reading.
   - It decides table3-spearman-5min (28 partial readings) and table4-5min-spectrum (4).
   - It could also change sdnn-1min-larger-es (2 of 36), rmssd-70-short-small-es (13 of 72) and es-change-rmssd-vs-sdnn (24 of 72 in reading a).

2. **[affects a conclusion] The main spectrum reading is not defined (cells 0, 54 to 58).** `MAIN` names no periodogram reading. In table3-spearman-5min, main is not reproduced under (a) and (b) but partial under (c), so "the outcome of the main reading" is ambiguous.

3. **[affects a conclusion] sdnn-no-systematic-error depends on the unit of the test (cell 34).**
   - The n = 22 result is also fragile. One row has p = 0.0505, and two of five seeds give one significant row.
   - Every karlsson reading gives 11 to 21 significant rows.
   - A non-significant result with n = 22 is weak evidence of absence.
   - The notebook states no rule for the disagreement. The criterion defers to `docs/protocol.md`.

4. **[affects a conclusion] rmssd-30s-trivial-es rests on a marginal match (cell 36).**
   - One of the five seeds (+4000) gives no reproduced reading. The others give 1 or 2 of 72.
   - The match uses karlsson, which flags 4.8 ± 11.2% of beats and so does not fit the paper's 2.18 ± 1.29%.
   - It meets the criterion, but it may be a product of searching many readings. The conclusion should say so.

5. **[does not affect a conclusion] missing-values-small-effect sits on its bound (cells 46, 68).**
   - Two of five seeds put main above 0.2, and 20-beat bursts give 0.252.
   - 46 of 72 readings are not reproduced. Some reading reproduces it under every seed.

6. **[does not affect a conclusion] The choice of adjacent over bridged rMSSD is sound but poorly argued.**
   - I checked reference 23. It supports the "no interpolation" quote and the Gilbert settings (burst length 10, p = 1/L).
   - On synthetic windows, bridging gives a positive rMSSD bias that grows with missing values (about +12 ms at 4 min, 70%). Table 2's bias is negative.
   - ES is an absolute value, so it hides this sign. Partial results from bridged readings may therefore come from errors in the wrong direction. The notebook does not say so.

7. **[does not affect a conclusion] Clock-aligned windows are the main reading, though the claims file header says cumulative beat time (cells 0, 13).** The count supports the clock (6154 against 4693), and both were run. The notebook should give this reason.

8. **[does not affect a conclusion] Leaving intervals outside 300 to 2000 ms missing after interpolation is an assumption.** It is stated in the helper docstring and is reasonable, and `time_raw` was run beside it.

9. **[does not affect a conclusion] acar is dropped after the flagging claim (cell 16).** This is justified. In my test, ten outliers in a row made the library flag every later beat, while a clean series had none flagged.

10. **[does not affect a conclusion] Spectral coverage is narrower (`spectral`, cell 60).**
    - Spectrum (c) is not run on ultra-short windows, and the variants use malik only.
    - On synthetic data LF rises with missing values under both (a) and (c), so (c) is unlikely to rescue table4-missing-shifts-bands.

11. **[does not affect a conclusion] `build` passes the original beat times to the periodogram, not the interpolated ones.** Reconstructed intervals are therefore paired with unreconstructed times for the flagged beats.

12. **[does not affect a conclusion] The "closest reading" line in `judge` (cell 11) ignores partial outcomes when ranking.** It can print a not-reproduced reading as closest when partial ones exist, as in cells 32, 40 and 48.

13. **[does not affect a conclusion] Claims file, reported and not corrected.**
    - It places reference 23 in Healthcare Technology Letters. The notebook uses Sensors 19(14) 3163, whose Gilbert and time-domain interpolation text fits the paper's citations.
    - It attributes "by cumulative beat time" to Methods 2.2, which does not say this.

**Checks that passed:**
- The expected values and tolerances in `rossi_criteria.py` equal the claims file for all 19 claims that have them. The Table 1 and 2 effect sizes and the Table 4 marks match the paper.
- No result is taken from the paper's values.
- Units and the handling of day "-29" are correct.
- The spectrum matches astropy and hrv-analysis (cell 10), and the simulated missing percentages match their targets.
- There is no model training, so leakage does not apply, and the paper states no chance level.

**Blocked claims:** there are none, so no archive check was needed for one. The PhysioNet page lists 1.0.0 as the only version.

### C. What I could not check

- **The rule for disagreeing readings.** `docs/protocol.md` was not among my materials. Quoting the passage in the notebook would settle sdnn-no-systematic-error and problem 1.
- **Which readings gave each partial outcome** in cells 32, 40 and 48. A table of outcome by detection, reconstruction, window, rMSSD and ES reading would show whether they are all bridged. Signed bias beside ES would show the direction.
- **How close the matching readings are for rmssd-30s-trivial-es.** The three values for every reproduced reading and seed would show this.
- **Equations 1 and 2 and Figure 1.** They are not in the supplied text. ES reading (a) does agree with the printed bias and SDs in the rows I checked.
- **The data themselves.** As instructed, I did not download them or re-run the notebook, so all measured values are taken from its outputs.
