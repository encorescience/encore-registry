## Verifier report, round 2: Rossi et al. 2020 on MMASH 1.0.0

The claims file holds 24 claims, and the attempt record gives an outcome for each: 7 reproduced, 10 partially reproduced, 7 not reproduced, none blocked. Cells count from 0. "Main" is malik / time / clock / random / adjacent / ES (a), and spectrum (a) for band powers. I did not download the data or re-run the notebook.

### 1. Outcomes and assumptions

I agree with all 24 stated outcomes. One differs from my round-1 outcome (table3-spearman-5min).

| Claim | Stated outcome | Agree | Assumption and comment |
|---|---|---|---|
| data-5min-windows | reproduced | yes | Cell 13: 6154 and 6142 against 6130 ± 613. |
| preproc-artifact-fraction | not_reproduced | yes | Cell 16: no rule gives both the mean and the SD. |
| table1-sdnn-descriptive | partially_reproduced | yes | Cell 20: all 18 readings agree. |
| table1-sdnn-agreement-no-missing | partially_reproduced | yes | Cell 23: all 36 readings agree. |
| table1-sdnn-agreement-70-missing | partially_reproduced | yes | Assumed: the main reading decides (34 of 36 agree). Reasonable. |
| table2-rmssd-descriptive | partially_reproduced | yes | Assumed: adjacent differences. Reasonable; all 18 bridged readings fail. |
| table2-rmssd-agreement-no-missing | partially_reproduced | yes | Cell 32: all 72 readings agree. |
| table2-rmssd-agreement-70-missing | partially_reproduced | yes | Assumed: adjacent differences. All 23 failures are bridged. |
| sdnn-2min-small-es | partially_reproduced | yes | Cell 38: all 36 readings agree. |
| sdnn-1min-larger-es | not_reproduced | yes | Assumed: the main reading decides (2 of 36 partial). |
| sdnn-no-systematic-error | reproduced | yes, low confidence | Assumed: n = 22. It is the only unit consistent with the paper's r values and text. |
| rmssd-30s-trivial-es | reproduced | yes, fragile | Assumed: karlsson. Meets the criterion in 2 of 72 readings. |
| rmssd-no-systematic-error | not_reproduced | yes | Cell 50: every combination has a significant row under both units. |
| rmssd-70-short-small-es | not_reproduced | yes, narrowly | Assumed: ES reading (a). Under (b), the main cleaning gives 0.204 at 30 s, which would be partial. |
| sdnn-bias-grows-shorter-window | reproduced | yes | Cell 56: 7 of 7 percentages under main. |
| sdnn-window-length-over-missing | reproduced | yes | Cell 59: 0.395 against 0.221. |
| missing-values-small-effect | reproduced | yes, borderline | Cell 62: 0.198 against 0.2. |
| es-change-rmssd-vs-sdnn | not_reproduced | yes | Assumed: adjacent differences. Well supported by the bias signs in cells 65 and 94. |
| rmssd-es-increase-50-70 | partially_reproduced | yes | Assumed: the main reading decides (49 of 72 partial). |
| table3-spearman-5min | not_reproduced | yes, narrowly | See below. |
| table4-5min-spectrum | partially_reproduced | yes, low confidence | See below. |
| fig1-ultrashort-lose-vlf | reproduced | yes | Cell 83: 52 of 72 readings, and main under five seeds. |
| table4-vlf-totalpower-es | partially_reproduced | yes | Cell 86: all 72 readings agree. |
| table4-missing-shifts-bands | not_reproduced | yes | Cell 89: all 72 readings agree. |

**table3-spearman-5min.** I gave partially reproduced in round 1.
- The protocol text now quoted in cell 0 lets the author adopt one best-supported reading when readings differ. Applying it here as in the other claims is consistent.
- Main fails the stated order (LF 0.897 above VLF 0.876), and spectrum (b) fails too.
- My agreement depends on that quotation being accurate, because `docs/protocol.md` was not supplied.

**table4-5min-spectrum.** The partial outcome rests on windows by beat time, which the attempt rejects as its main reading (4693 windows against 6130), and on a spectrum without units. The criterion's words "under one reading" allow it, and the record says what it rests on.

**Flags.** Every `assumed: true` outcome states its assumption. The flag is not applied evenly:
- `missing-values-small-effect` is reproduced only with adjacent differences (12 of 72 readings, 0 of 36 bridged, cell 62).
- `sdnn-bias-grows-shorter-window` is also reproduced only with adjacent differences (31 of 72, 0 of 36 bridged, cell 56).
- `rmssd-30s-trivial-es` rests on a named reading in the same way and is flagged. The two above should be flagged too, or the difference explained.

### 2. Sentences against the printed outputs

The README table and the Summary table are identical, and both match the record. The numbers I checked in the conclusions, Summary, README and record notes match the outputs, except for the following.

**Not supported or misleading**
1. **Cell 48:** "All matching readings use karlsson with adjacent differences and windows on the clock". The two matches under the claim's seed use windows from the first beat, as the same paragraph says earlier. Clock-aligned windows match only at seed +1000 (cell 47). The record's note omits the window phrase and is correct.
2. **Cell 96:** "Two outcomes depend on the main reading". More do.
   - sdnn-1min-larger-es has 2 of 36 partial readings, and es-change-rmssd-vs-sdnn has 24 of 72.
   - Four partial outcomes have readings that are not reproduced: table1-sdnn-agreement-70-missing, table2-rmssd-descriptive, table2-rmssd-agreement-70-missing and rmssd-es-increase-50-70.
   - The record itself marks these as assumed.
3. **Record, repeated deviation:** "that rule was written down after a first exploratory run, and no outcome depends on it".
   - This holds only if "that rule" means the exclusion of the variants. It follows the main-reading rule, on which several outcomes do depend. It should name the rule.
   - The same text says the main reading was fixed "before computing any HRV value". The main spectrum was named only after round 1. The `verifications` response shows this, but the deviations do not.
   - It matters for table3-spearman-5min, because the main cleaning with spectrum (c) gives partially reproduced (cell 75).

**Incomplete, but not wrong**
- **Cell 17 and the record:** "the SD is still out of tolerance" without user 4 is true of the two values quoted. Kamath with interpolation between the steps gives an SD of 1.410 (cell 16), inside the limit of 1.419. Its mean, 1.368, is out of tolerance, so the outcome stands.
- **README:** "repeated recordings (none)". Cell 3 compares only the first 200 intervals of each pair.

**Not shown by any output**
- The reason acar flags nearly every beat (cells 17 and 18). My round-1 test supports it.
- That the dataset page does not mention the holes (cell 96 and finding 1). The paper's text does not mention them.
- The earlier HF value of 1483 in three responses, which belongs to the previous run.

**My round-1 reasons**
- They are given in my words, with light splicing and shortening, and none is distorted.
- Two omissions soften them slightly. For sdnn-no-systematic-error, my sentence that the n = 22 result "is also fragile" is dropped, though its evidence is kept. For rmssd-30s-trivial-es, "The others give 1 or 2 of 72" is dropped.
- The record does not mention the reference 23 part of my problem 13.

### 3. Round-1 points

| Point | Status |
|---|---|
| 1. Outcome rule | Resolved. Cell 0 quotes the protocol, and each section counts the readings. |
| 2. Main spectrum undefined | Resolved. It is (a), but see section 2, item 3, on when it was named. |
| 3. Unit of the SDNN test | Resolved. The rule, power (0.57), seeds and karlsson counts are stated. The weakness remains and is disclosed. |
| 4. Marginal rMSSD match | Resolved, apart from the wording in cell 48. |
| 5. Bound of 0.2 | Resolved. |
| 6. Adjacent or bridged | Resolved. Cells 65 and 94 show that bridged readings have the wrong sign. |
| 7. Clock windows | Resolved. |
| 8, 9. Long intervals, acar | No change was needed. The first is now named as an assumption. |
| 10. Spectral coverage | Resolved. Spectrum (c), ES (b) and all three rules are run. |
| 11. Periodogram times | Resolved in `build` (`tp`). Counts and values were updated, and no outcome changed. |
| 12. Closest reading | Resolved. |
| 13. Claims file | Partly resolved. The beat-time attribution is said to be raised in a questions file, which I was not given. The reference 23 journal is not addressed. |

**What remains that bears on a conclusion**
- sdnn-no-systematic-error, rmssd-30s-trivial-es and missing-values-small-effect are weak reproductions. The notebook says so.
- table3-spearman-5min, table4-5min-spectrum and rmssd-70-short-small-es depend on choices the paper does not settle. This is stated.
- The three wording corrections in section 2 are still needed. None changes an outcome.

**Claims file, reported and not corrected**
- The header cites Methods 2.2 for windows "by cumulative beat time", which that section does not say.
- The header places reference 23 in Healthcare Technology Letters, while the notebook uses Sensors 19(14) 3163.

### 4. Critical findings

No finding is rated `critical`, and I would not raise any to it.

- **Finding 1 (recording holes, `major`):** cell 5 shows what it states about the holes. `major` is right, because the holes are visible when `ibi_s` is compared with the time column, and they change the window count and time base.
- **Findings 2 to 5 (`minor`):** cells 6, 7, 7 and 8 show them, and `minor` is right for each. In finding 5, "many are about twice their neighbours" is illustrated by only 24 intervals.
- **Findings 6 to 8:** these are questions or inconsistencies in the paper and carry no severity.
- No finding gives `versions` or `fixed_in`.
