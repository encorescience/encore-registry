# Verifier report, round 2: neyhart-2024-01

I worked from the printed outputs and did not re-run anything. `docs/protocol.md` is not in the directory, so I followed your brief.

## 1. Outcomes and assumptions

The attempt record holds 51 outcomes for the 51 claims: 28 reproduced, 12 partially reproduced, 4 not reproduced and 7 blocked. 21 are marked `assumed: true`. The README table and the Summary table (cell 168) match the record in every row.

**I agree with all 51 outcomes.** That includes fig7e-generalizes-across-areas, where I disagreed in round 1.

**fig7e.** I now accept "reproduced, on an assumption".
- **Evidence:** in cell 166, with recordings held out within each area, all three areas pass under the claim's seed in both panel readings. By training area they pass at all five seeds, and in the other panel reading at four of five.
- **Why the assumption is reasonable:** the criterion needs held-out epochs of each model's own area.
- **What should be stated in cell 167 and the outcome's notes:**
  - The hold-out was changed after round 1 had graded the claim partial. Only the `verifications` response shows this.
  - It departs from the Methods, which hold out "10% of total recordings".
- **Strength:** weak. MO rests on two held-out scans, and the narrowest margin is 0.22 against 0.23.

**Assumptions that are missing or incomplete**

| Claim | Problem |
|---|---|
| methods-lambda-by-state | Should be `assumed: true`. It is reproduced only for lambda in the printed form with 3 s removed on both sides of runs. Lambda squared, the code's form and "3 s before only" (8.8%) all grade partial (cell 149). |
| fig2b-offset-decay-by-area | Should be `assumed: true`. "Not reproduced" rests on nearest-event matching. With matching by bins, three of five seeds grade partial (cell 36). The notes say so, but the flag is absent. |
| fig4c-peaks-by-run-speed, fig4e-peak-location-in-run | The order of the two running rules is not listed as an assumption. With "1 s first" no reading is reproduced (cells 99, 109). |
| fig2c-rise-time-not-speed-dependent | Only the run order is listed. The definition of rise time matters more: O1 (b) and (c) both give "not reproduced" (cell 39). The notes say this, but the assumption list does not. |

The other stated assumptions are reasonable. The 0.01 mm/s pupil threshold is the weakest, because it was chosen on event counts after the results had been seen. It is disclosed, and it is decisive for fig3c-peak and fig4g, which are reproduced at no other threshold or filter. For fig3d-peak a few other settings also pass, but the stated 0.02 mm/s does not.

**Claims file.** I found no place where it misreads the paper's text. Values printed only in figures or the supplement could not be checked.

## 2. Sentences the numbers do not support

1. **Cell 93, and the fig4b-axon-decays-faster notes:** "The ACh median is within tolerance and the axon median is not".
   - The ACh median is 7.84 s. The tolerance is 8.81 ± 0.88, so the lower limit is 7.93 (cell 92). Both medians are outside.
   - The response to round 1 repeats the error: "The ACh median is now within tolerance".
2. **Same cell and notes:** "the medians 9.72 and 2.28 s, of which the axon median again is outside".
   - 9.72 is also outside, as the upper limit is 9.69. The outcome stays partial.
3. **Cells 113 and 116, and the deviations of fig4f and fig4g:** "Results with them kept are shown" (the three axon scans).
   - They are not shown. Cells 112 and 115 use only the 21-file set, and no row keeps the three scans.
4. **"46 VIS files from 14 mice are usable after the Methods' exclusions"** (deviations of many outcomes and finding 11), and cell 168, "46 usable VIS files".
   - Cell 5 prints 48 usable VIS files. 46 is the number that contribute runs (cells 7, 23).
5. **Cell 168:** two-area scans are "split into two files each with nothing to link them", and finding 8, "no field links the two".
   - The session ids share the scan stem (25402_1_1_Ach_SS1 and 25402_1_1_Ach_V1, cell 20). The notebook pairs the files by that stem.
6. **README:** "It takes about 51 minutes".
   - Cell 169 prints 46.4 min.
7. **Cell 113 and the fig4f notes:** "with the other definitions of the rise time axons lead and a value fails".
   - This holds at the adopted setting. It fails with no minimum speed under O1 (b), where the lead is 0.00 and the grade is "not reproduced" for both filters (cell 112).
8. **Cell 167 and the fig7e notes:** "as it would under two of four further seeds".
   - One of the two (seed +1000) is partial only because MO has a single held-out epoch, whose SD is 0.0 (cell 166). That seed should be marked not evaluable.

All other sentences I checked in the conclusions, Summary, README and notes agree with the outputs.

**Undisclosed choice.** Five VIS files with a zero or negative depth (22713_2_2, 24741_4_1, 24741_6_1, 24741_8_1 and 24741_8_3, cell 16) pass the 100 µm rule in cell 5 and are kept. Their depth is unknown, and no conclusion says so.

**Round-1 reasons.** The record gives them in my own words. I compared every `reason` with my report by script and found no difference beyond formatting. All 13 problems appear. Problem 1 is attached only to fig7b, although I wrote that all fig7 outcomes rest on it.

## 3. Round-1 points

| # | Point | Status |
|---|---|---|
| 1 | LSTM recordings | Resolved. All 104 files are the main set, with the 86-file set as a variant (cells 152 to 166). |
| 2 | Axon-model recordings | Resolved. 25 recordings are the main set (cells 127, 133). |
| 3 | Coherence bias | Resolved. There are rows with at least 41 windows and matched window counts, and no grade changes (cells 121, 124). |
| 4 | Pupil threshold | Resolved as far as the data allow. Cell 14 shows that no scale is deposited. It remains a stated assumption chosen after the results. |
| 5 | Empty held-out set | Mostly resolved. The single-epoch case remains (section 2, item 8). |
| 6 | Added 1 s spike window | Resolved. It is labelled as an addition and not graded (cell 146). |
| 7 | Sign of the decay fit | Resolved. Rising fits are dropped and counted, with a "keep" variant. No outcome changes. |
| 8 | Quiescence variant | Resolved. It is run, and it lowers methods-lambda-by-state to partial. |
| 9 | Three discarded axon scans | Stated as an assumption. The variant is missing for fig4f and fig4g. |
| 10 | Added readings | Resolved. They are labelled. |
| 11 | LSTM settings | Partly resolved. LSTM-256 is still fitted only with gradient steps, and other split and scaling combinations are not run for the single-variable, null and still models. Both are disclosed. |
| 12 | O1 (a) at run onset | Resolved in the text. The evidence is called weak. |
| 13 | VIS sample | Resolved as far as possible. Cell 7 traces the runs, and the rest is said to be unexplained. |

**What remains that bears on a conclusion**
- The two wrong tolerance statements in fig4b-axon-decays-faster.
- The missing three-scan rows for fig4f and fig4g, which should either be run or no longer claimed.
- The missing or incomplete assumptions in section 1.
- The disclosure for fig7e that the hold-out changed after round 1.
- The meaning of an "iteration" for fig7b and fig7c. With one gradient step, no fit on the 104 files passes fig7b (cell 154), and six of eight fall short on fig7c (cell 157). This is disclosed.
- The five VIS files of unknown depth.

## 4. Critical findings

**No finding is rated `critical`.** Of the 22 findings, 1 to 6 are `major`, 7 to 11 are `minor`, and 12 to 22 carry no severity because they concern the paper's methods, text or code.

I would not raise any to `critical`. The closest candidate is finding 8, where one scan is deposited as two files. The two files hold different areas and the session ids show the shared scan, so `minor` is right.
