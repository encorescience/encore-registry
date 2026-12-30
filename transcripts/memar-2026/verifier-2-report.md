**Round 2 verification: memar-2026-01**

There are 20 claims and 20 outcomes: 11 iEEG claims tested and 9 EEG claims blocked. I agree with every outcome. Many quoted figures come from an earlier execution and do not match the current outputs, but none of the mismatches flips an outcome. The only `critical` finding should be `major`.

Cell indices count all cells from 0. "Main", "mask" and "surr" are the three notebooks.

## 1. Outcomes and assumptions

| Claim | Agree | Outcome and basis | Assumption |
|---|---|---|---|
| intra-ieeg-mean | yes | reproduced: 0.602 (a), 0.571 (b); five seeds 0.598 to 0.602 (main 16, 18) | Flagged. Reasonable, but neither the notes nor main 19 says what the outcome rests on (event reading a, m = 1.0). |
| table2-ieeg-intra-subjects | yes | partially reproduced: 8 of 12 (b), 4 of 12 (a) (main 21) | Stated. Reading (b) is allowed by the claims file but is the weaker one: the Methods say the data "were preprocessed (…) and were segmented", and `smr.py` calls (a) "the paper's order". Under (a) the outcome would be not reproduced. |
| cross-ieeg-mean | yes | reproduced: 0.350 to 0.358 (a); 0.315 to 0.319 (b) is outside (main 24) | Stated, reasonable |
| table2-ieeg-cross-subjects | yes | not reproduced: 0 or 1 of 12 under all eight readings (main 27) | Stated, reasonable |
| cross-below-intra-ieeg | yes | reproduced under (a); partial under (b) (main 30) | Stated, reasonable |
| fig4a-mask-sweep-ieeg | yes | reproduced: falls at every step under (a), 12 of 12 subjects (mask 6) | **Not flagged.** The full sweep was run only under (a), so it should be `assumed: true`. |
| full-mask-above-zero-ieeg | yes | reproduced, 12 of 12 (surr 14) | Stated, reasonable |
| fig5a-coverage-ieeg | yes | not reproduced: Local is below Non-local under both readings (mask 11) | Stated for events. The seed fragility is not stated (section 3). |
| surrogate-ieeg | yes | reproduced under (a), (a) end-matched and (b) (surr 8) | Not flagged, though it rests on event reading (a), as intra-ieeg-mean does. The flags are inconsistent. |
| surrogate-order-ieeg | yes | not reproduced: phase lowest in 0 of 12 under every reading run (surr 11) | Stated, reasonable |
| lagged-ieeg-no-gain | yes | reproduced: +0.3% (surr 17) | **Not flagged.** Run only under (a), so it should be `assumed: true`. |
| 9 EEG claims | yes, blocked | The data are not in 000055 | I gave `data_missing`. I accept `not_runnable`, because the claims file marks these claims `data: elsewhere`. |

- **No single preprocessing reading gives the whole stated set.** The Table II intra-subject outcome needs (b); the two cross-subject successes need (a). The record says this only in its questions to the authors. The Summary and README should say it too.
- **Claims file.** I found no misreading that changes a test. It calls the place of preprocessing "Not stated", although the wording quoted above favours (a).

## 2. Sentences the outputs do not support

**Errors that go beyond the last digit**

| Where | Text | Printed |
|---|---|---|
| Surr 21, main 34; record, intra-ieeg-mean deviations and lagged response | speed deviations change sub-07 "by at most 0.0002" for every model | 0.0003 instantaneous, 0.0004 lagged, 0.0001 Local, 0.0000 phase (surr 20) |
| Record, lagged notes | 1000 epochs "changes the lagged score by 0.0002" | 0.0004 (surr 20) |
| Record, intra-ieeg-mean deviations | median best epoch "80 to 117 per subject" | 69 to 119 (a), 60 to 130 (b) (main 16) |
| Record, lagged notes and response | "86 to 115" | 89 to 114 (surr 17) |
| Main 28 | rho "0.08 to 0.27" | 0.03 to 0.31 (main 27) |
| Record, table2-cross notes | "0.27 (p = 0.39) for the first reading and 0.08 to 0.27 for the others" | 0.31 (p = 0.319), then 0.03 to 0.24 (main 27) |
| Main 25 | "0.352 to 0.357 under the other three readings" | 0.350 to 0.358 (main 24) |
| Record, intra-eeg-mean notes | notebooks "take 45, 37 and 50 minutes in this revision" | 65.6, 41.7 and 54.5 min (main 35, mask 14, surr 22) |

The same intra-eeg-mean note says the iEEG analyses "filled the run's five hours". Nothing printed shows that.

**Small drift from an earlier execution**
- **Cross mean (main 25, 31, 34; record):** "0.352 ± 0.105" is printed as 0.353 ± 0.103. The (b) range "0.315 to 0.318" is 0.315 to 0.319.
- **Cross-subject values (record, `measured`):** nine of the 12 differ from main 24 by 0.001 to 0.009. The largest is sub-06, 0.289 against 0.298. Main 28 and the notes give sub-05 as 0.267 (printed 0.272), and sub-12 as 0.646 and 0.480 (printed 0.645 and 0.481).
- **m = 0 average (main 19; mask 9, 12, 13; record):** "0.714" is printed as 0.713.
- **Lagged average (surr 18, 21; record):** "0.604" is printed as 0.603. The per-subject range "-0.0092 to +0.0195" is -0.0096 to +0.0196.
- **Local median epoch (record):** "104 (a)" is printed as 103.
- **Transfer difference (record):** "0.245 to 0.250" is 0.245 to 0.252, and "0.253 to 0.256" is 0.252 to 0.256 (main 33).
- **sub-07 intra (b) (record):** 0.616 and +0.085 are printed as 0.617 and +0.086.

**Wording and unprinted figures**
- **Seeds (record, intra-ieeg-mean):** "plus 0, 1000 … (each also setting the split)" is wrong for plus 0, which uses split seed 42 (main 15, 17).
- **Epoch labels (main 4; record):** labels "over intervals of seconds to hours" is not printed. The totals in main 3 give a mean of about 2 minutes for `Sleep/rest`. This matters because the phrase supports not running event reading (b).
- **"845 GB" (record):** not printed. The shapes in main 3 give about 923 GB uncompressed.
- **README:** the `reaches` table is "offset … by the session's start time". The offset is the time from 19:00 of the previous day to the session start (main 3).
- **README, Table II intra-subject row:** it omits that the outcome rests on preprocessing (b), although the cross-subject rows name their reading.
- **Main 24:** `TAB_CROSS_SD` has 0.006 for sub-12, but the paper and claims file have 0.007. This has no effect, as sub-12 misses by more than 0.13.
- **Round variant (mask 7; record):** 0.685 and 0.660 are attributed to round 1, so this notebook cannot confirm them.

The other result, Summary, README and note figures I compared match the outputs.

**My round-1 reasons.** They are stated faithfully and essentially in my words, with cell references removed and the relevant numbered problems merged in. The `data_missing` disagreement is reported. Several author responses repeat the stale figures above.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Event reading (b) | Not run, now disclosed. That is acceptable, since the paper defines no rest trial. "Any rule would be invention" is a reason to label such a run as assumed; it does not make the run impossible. |
| 2. Preprocessing (b) | Resolved for cross-subject, coverage and the three code surrogates. Partial for the sweep (two ends only). Not run for lagged. |
| 3. End matching | Resolved under (a): 0.196, still above IAAFT at 0.184. Not run under (b), as disclosed. |
| 4. Speed checks | Resolved in substance, on one subject. The quoted bound is wrong. |
| 5. Event tables | Resolved: trials rebuilt from `ReachEvents`. |
| 6. `starting_time`, sub-02 and sub-09 | Resolved: all 0; both subjects discussed (main 3, 13). |
| 7. Overlap | Resolved: none (main 8). |
| 8. float16; 9. electrodes without coordinates | Resolved: both stated. |
| 10. m = 0 variant; 11. SD across electrodes | Resolved: both reported. |
| iEEG half of the two mixed claims | Resolved (main 33). |

**What remains that bears on a conclusion**
1. **Event reading (b) is untested.** The three not-reproduced outcomes and the partial one stay conditional on event reading (a).
2. **fig5a under preprocessing (b) is nearly a tie.** Local is 0.569 and Non-local 0.571, a gap of about 0.002. The intra-subject mean moved by 0.004 over seeds and splits (main 18). One reading with Local above Non-local would meet the criterion, and no seed check was run or its absence disclosed. Repeat Local and Non-local over the five seeds under (b), or state the fragility. Under (a) the gap is 0.035 and secure.
3. **Missing `assumed: true`** on fig4a-mask-sweep-ieeg and lagged-ieeg-no-gain, and on surrogate-ieeg for consistency.
4. **Stale figures.** The conclusions, summaries and record need regenerating from the current outputs.

## 4. Findings rated `critical`

**Finding 1 (the `reaches` table in three files) is the only one rated `critical`.**

**What the outputs show**
- **Offsets, session starts and events past the end (132, 22, 83):** shown (main 3).
- **Clock-check values:** shown (main 12). sub-06 ses-3 is clear: 9.28 against 3.42, with 17 electrodes above |t| = 4. sub-01 ses-7 is weak: 3.83 against 3.39, with none above 4. sub-04 ses-3 shows nothing at either set of times.
- **`ReachEvents` is on the recording's clock:** well supported for sub-06. For the other two it rests mainly on the same offset rule and on `ReachEvents` staying inside the recording. The finding should say so for sub-04.
- **"Elsewhere the two agree within 1 ms":** shown for the 51 files with no mismatch. For the other 196 events of sub-08 ses-4, only agreement within 10 ms is shown.
- **"nothing in the table says so":** contradicted by the finding itself, since the table places events after the end of the recording.

**Rating: `major`, not `critical`.** The error is real, and event-locked analyses using `reaches` in these files would be wrong. But the files do show it: `ReachEvents` in the same file disagrees by more than 8 hours, and many events fall past the end of the recording. A user who checks either would notice, so "nothing in the files shows it" is not met.

The four other data findings are rated `minor`, and I agree. The sixth finding, questions for the authors, has no severity.
