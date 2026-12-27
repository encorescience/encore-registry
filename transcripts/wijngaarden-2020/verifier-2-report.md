## Verification, round 2: doi:10.7554/elife.59816 (Dryad 8cz8w9gnj, version 89894)

The claims file has 71 claims. The attempt record has 71 outcomes with matching ids: 11 tested and 60 blocked (43 data missing, 17 metadata insufficient). I read the printed outputs and the paper. I did not open the data or re-run the notebook. Cell numbers are indices in the round-2 notebook.

### 1. Outcomes

| Claim | Stated | Agree? | Basis |
|---|---|---|---|
| fig1e-border-cell-fraction | partially reproduced, assumed | Yes, conditionally | Cell 17: 8.70% (a) and 8.31% (b), with both counts too high. The seven-day assumption decides it (1A). |
| figs1-2d-emd-independent-of-rate | reproduced | Yes | Cell 20: r = 0.029, p = 0.488. Every border-cell variant has p > 0.28. |
| figs1-2e-emd-against-distance | partially reproduced | Yes | Cell 23: 0.273 and 0.215, outside 0.153 to 0.187. |
| figs1-2c-border-score-misses-cells | reproduced | Yes | Cell 26: 41.8% either, 26.3% both. The highest reading run is 48.9%. |
| fig1g-rate-not-different | reproduced, assumed | **No** | Cell 29: p = 0.065 under (a) and 0.003 under (b). The Methods favour (b) (1B). |
| fig1h-spatial-correlation-higher | partially reproduced | Yes | Cell 32: 0.519 is within tolerance and 0.192 is not. p = 3.5e-150. |
| figs4-1a-egocentric-fraction | reproduced | Yes | Cell 35: 39.4%, and 37.9 to 40.7% over the seven-day readings. |
| figs4-1a-tuned-cells-with-distance | not reproduced | Yes | Cell 38: 23.2 and 23.6%, with 1008 and 993 cells. |
| fig4j-distance-tuning | reproduced | Yes | Cell 41: all maps and both distance steps meet the criterion. |
| fig4i-hemispheric-bias | partially reproduced, assumed | **No, as argued** | Cell 44: the literal criterion fails on the adopted map, and the adopted axis is poorly supported (1C). |
| fig4g-border-cells-keep-direction | reproduced, assumed | Yes, conditionally | Cell 47: p = 0.077 against alpha 0.013. The session assumption is stated and reasonable. The test is weak. |
| 43 claims, data missing | blocked | Yes | Cell 8. |
| 17 claims, metadata insufficient | blocked | Yes | Cells 9 and 10. See point 2 for an overstated reason. |

**1A. Only the first recording is regular on the seven days.** The assumption is stated, and the missing `spatialCorr` supports it. The notebook prints contrary evidence that it does not discuss:
- **Tuned border cells by hemisphere (cell 44).** The paper has 41 left and 149 right. "Both regular" gives 42 and 164. The adopted reading gives 66 and 168.
- **Total counts (cells 17, 35, 38).** The adopted reading is further from the paper than "both regular" on each:

| Count | Paper | Both regular | Adopted |
|---|---|---|---|
| Border cells | 485 | 543 | 594 |
| Tuned border cells | 190 | 206 | 234 |
| Tuned cells | 666 | 926 | 1008 |

- **Map correlations (cell 5).** In rats 293 and 294, five of the six days have values (0.16 to 0.37) at or above the rat's regular-pair median (0.18 and 0.16).

The percentage reaches 8.1% in three of the eight combinations of seven-day and rate readings. The outcome is acceptable only as conditional.

**1B. The 0.5 Hz criterion on the day's rate.** The assumption is stated, but the text points the other way.
- Methods, "RSC border cells", ends: "These cell classification criteria were applied only for the regular sessions of the manipulation experiments."
- The Results on MEC inhibition speak of cells dropping "below the rate threshold of 0.5 Hz in the manipulated session", which is a rate per session.
- Neither the notebook nor the record cites either passage.
- Under (b), p is 0.003 to 0.041 for every seven-day reading, so the claim is not reproduced.
- A third reading, the mean rate over the regular recordings only, was not run.
- Unless that reading or the authors say otherwise, I would record not reproduced, resting on an assumption.

**1C. The hemispheric bias.**
- **Criterion.** "Partially reproduced" needs more than half of each hemisphere's cells on the contralateral side. On the mean map the left has 33 of 66, which fails. Splitting the midline cells evenly was introduced this round, and it is what keeps the outcome at partial. The last map has 45% before splitting.
- **Axis.** The notebook cites the Methods sentence that aligns the front with "north". North is 90 degrees in a polar plot, which is row 12 if rows run from -180. Row 12 reversed gives -116 and 49 degrees, both within tolerance, and 67 and 74% contralateral. Row 12 as stored gives 116 and -49, with 33 and 26%.
- **Empty bins.** The gap at row 6 lies 45 degrees off straight ahead under the adopted row 8. That is hard to square with the notebook's own remark that a head can hardly be there.
- **Consequence.** The outcome runs from not reproduced to possibly reproduced, depending on the axis. On the adopted axis and the literal criterion it is not reproduced.

**Claims file.** I found one omission. The fig1e criterion leaves the rate reading open without mentioning the Methods sentence in 1B. I found no other misreading in the tested claims.

### 2. Sentences the outputs do not support

The numbers I checked in the conclusions, README and notes match the outputs. These statements do not hold as written:

1. **Cell 45 and the fig4i notes:** "nothing but the means supports it" (row 12 ahead). The Methods sentence quoted in cell 43 also supports row 12 as ahead, though not the reversal.
2. **Cell 45 and the fig4i notes:** "Under half of the sixteen the majority on both sides would be ipsilateral or absent" and "under half of them there is no contralateral majority". Cell 44 shows exactly 8 of 16. The wording can be read as "fewer than half".
3. **Cell 45, omission:** it reports the "both regular" readings that meet the criterion, but not the "left out" last map, where the hemispheres do not differ (Kuiper p = 0.13, left Rayleigh p = 0.51).
4. **Cell 11:** "The conditions cannot be narrowed down to one experiment", and the round-1 responses, "No set of days fits".
   - Cell 10 tests only the 21 three-recording days together (112 border cells).
   - Those of rats 293 and 294 alone hold 20 + 7 = 27 border cells, against the paper's 25 for the drop edge.
   - This does not identify the sessions, but the statement is too strong. The block stands.
5. **Cell 4 and the deviations:** the absence of a value "says" there was no regular pair. It suggests this. Finding 6 correctly writes "probably".
6. **Cell 27, omission:** "All are below half" is true of the pooled readings run.
   - By rat (cell 26), more than half pass in four of eight: 88/143, 40/51, 18/33 and 25/48.
   - Rat 293 (15/111) lowers the total. Without it the share is 233/483 = 48%.
   - Weighting by rate was not run with the seven days left out, where the share is already 48.9%.
7. **Cells 46 and 48:** rat 167 is described by recording 1 (eight of ten days), but other rats by a turn in both middle recordings. On that stricter test rat 167 has six days (2, 3, 5, 8, 9, 10; cell 12).
8. **Finding 5:** see section 4.

**Summary and README.** The outcome tables match the record, and I found no unsupported number. The README's "units and ranges of every measure" is slightly too broad, since cell 3 prints no range for `borderMap` or `spatialCorr`.

**My round-1 reasons.** They are given faithfully and essentially in my words, with the B-points merged in. `agrees: false` for fig4i is consistent with the response, which says the outcome was then "reproduced". The fig4i reason omits my doubt about the empty rows 5 to 8, though the response addresses it.

### 3. Round-1 points

| Point | Status |
|---|---|
| B1, seven days | Run and shown for every claim it can affect. The choice of main reading remains open (1A). |
| B2, border score distance | Resolved. |
| B3, axis | Dependence now stated. The choice of axis is not resolved (1C). |
| B4, rotation sessions | Resolved as far as the file allows. The weakness of the test is stated. |
| B5, rate reading | Dependence stated. The adopted reading is not the better supported one (1B). |
| B6, session types | Mostly resolved. The conclusion is overstated (point 2, item 4). |
| B7, figs4-1d and other parts | Resolved. |
| B8, medians or means | Resolved. |
| B9, far peak | Resolved. |
| B10, code points | Resolved: NaN handling, half-turns and a permutation Kuiper test. |
| B11, claims file | No action was needed. The new omission is in section 1. |

**What remains that bears on a conclusion:**
1. **fig1g:** cite the Methods sentence, run the mean rate over regular recordings, and reconsider the outcome.
2. **fig4i:** apply the criterion literally or justify the split. Weigh row 12 against row 8, and print literal shares and all three maps for row 12 reversed.
3. **fig1e:** set the paper's 41 and 149 tuned cells, and its other counts, beside each seven-day reading.
4. **figs1-2c:** state the split between rats. The outcome need not change.

### 4. Critical findings

**No finding is rated `critical`.** The record has 11 findings: five `major` (1, 2, 3, 4, 6), one `minor` (5) and five without a severity (7 to 11). None gives `versions` or `fixed_in`. I would not raise any to critical, as the outputs show no mislabelled, duplicated or misfiled data.

Two notes on the others:
- **Finding 5 (cell 14).** The output shows padded entries and 18 silent neurons with a score of 0. It does not show that "every field" is zero-filled, or that the other silent neurons "have NaN". `minor` is right.
- **Finding 6 (cell 5).** The named cell shows the seven days and the 27 others. The percentages 8.70, 8.52 and 7.95 are in cell 17, which the finding does not name. `major` is right.
