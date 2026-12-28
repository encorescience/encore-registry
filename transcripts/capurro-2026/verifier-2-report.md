# Round 2 verification report, capurro-2026-01

I counted from the claims file and the attempt record: 57 claims, 8 reproduced, 3 partially reproduced, 1 not reproduced, 45 blocked. Every claim has an outcome. Cell numbers are zero-based positions in the notebook.

I recomputed some dataset 2 (ds2) values from the per-recording numbers printed in cell 35. They are marked "my recomputation". My code returns the notebook's own results for the cleaner channel, C3 and C4.

## 1. Outcomes and assumptions

| Claim | Recorded | Agree? |
|---|---|---|
| ds3-isolated-higher | partially reproduced, assumed | Yes (cell 17) |
| ds3-shorter-trains | reproduced, assumed | Yes (cell 20) |
| ds3-threshold-robust | reproduced | Yes (cell 23) |
| ds3-density-group-effect | reproduced, assumed | Yes (cell 26) |
| ds3-density-group-interaction | reproduced, assumed | Yes, fragile as stated (cell 29) |
| ds3-density-matched-epochs | reproduced | Yes (cell 32) |
| ds2-isolated-higher | reproduced, assumed | Yes under the assumed channel, but it depends on the channel (below) |
| ds2-shorter-trains | not reproduced, assumed | **No** |
| ds2-threshold-robust | reproduced | Yes (cell 43) |
| ds2-density-regression | partially reproduced, not marked assumed | Follows from the three channel readings, but **it should be marked `assumed: true`** |
| ds2-density-matched-epochs | reproduced, assumed | Yes under the assumed channel. The margin at 3 SOs is 0.003 (cell 49) |
| isolated-consecutive-morphology | partially reproduced | Yes (cell 52) |
| ds1-* (5) and the other pooled claims (40) | blocked, dataset missing | Yes |

**Night assumption (second night).** It is stated and reasonable. Support is stronger than the notebook says. With lengths 2 to 11, the T2 coefficients for lengths 3 to 8 (2.32, 1.97, 1.18, 0.75, 0.81, 0.73) are close to Table S8 (2.436, 1.993, 1.213, 0.759, 0.799, 0.724).

**Channel assumption (cleaner channel).** It is stated, but the paper's own Table S7 speaks against it, and the notebook does not say so. In round 1 I called this channel the closest to the paper's method. The coefficients change my view.

| Length | Table S7 β1 | Cleaner | C3 | C3, with C4 where C3 is noisy |
|---|---|---|---|---|
| 2 | 0.576 | -0.14 | 0.45 | 0.47 |
| 3 | 2.144 | 1.13 | 2.03 | 1.96 |
| 4 | 1.496 | 1.08 | 1.65 | 1.51 |
| 5 | 1.396 | 0.78 | 1.39 | 1.28 |
| 6 | 0.904 | 0.44 | 0.91 | 0.86 |
| 7 | 0.706 | 0.32 | 0.66 | 0.59 |

These are the cell 40 values with lengths 2 to 11.

- The cleaner channel has the opposite sign at length 2 and about half the size at lengths 3, 5, 6 and 7.
- The last column is a per-recording choice the notebook already runs as a variant. Its young means (0.691, 0.189, 0.063, 0.032, 0.014, 0.006) are also nearer Table S7 (0.685, 0.194, 0.062, 0.033, 0.014, 0.007) than the cleaner channel's (0.707, 0.172, 0.068, 0.029, 0.012, 0.006).

Under that variant the dataset 2 grades would be:

- **ds2-shorter-trains:** partially reproduced. Length 2 has p = 0.028 and 0.020, and length 7 fails (cell 40).
- **ds2-density-regression:** reproduced. My recomputation gives 0.093, 0.115 and -0.023 with interaction p = 0.033. The paper has 0.094, 0.11 and -0.023 with p = 0.029.
- **ds2-isolated-higher:** partially reproduced. My recomputation gives 0.577 and 0.843, and the upper limit is 0.84.
- **ds2-density-matched-epochs:** partial when averaged over epochs (about -0.013 at 3 SOs) and reproduced when averaged over subjects first. This is my recomputation from rounded values.

The variant was made after seeing the data, and Table S7 does not prove which channels were used. Still, dataset 3 uses the match to Table S8 to choose the night, while dataset 2 ignores the match to Table S7.

My grade for ds2-shorter-trains is partially reproduced, on a C3-based channel assumption. By the letter of the claims file it is reproduced, with C3 for all.

**Claims file.** I found no misreading of the paper in the tested claims. Its list of channel readings (O12) has only C3 for all and C4 for all, so the deciding cleaner-channel reading is the author's addition. The record says this.

## 2. Sentences checked against the outputs

The numbers in the "Result" cells match the printed outputs. These sentences are unsupported, incomplete or misleading:

1. **README, ds2-shorter-trains row:** "the means agree, the test of length 2 fails". Cell 40 prints `[False, True]`. The young mean of 0.707 is outside its tolerance.
2. **Cell 47:** "no reading has all three values within tolerance and all three tests significant", under the heading "partially reproduced under every reading". This is true of the three channel readings only. Cell 46 also prints a cleaner-channel variant (10 µV positive peak) with 0.096, 0.104, -0.023 and p = 0.044, which meets every criterion. The text does not mention it. The record's "all give the same outcome" has the same gap.
3. **Cells 34 and 41:** the cleaner channel is called "the closest of the three readings to what the paper did". Cell 40's coefficients do not support this for the result, as shown above. Neither cell gives the Table S7 coefficients.
4. **Cell 0:** "The SHA-256 of every file read is checked against the version's `SHA256SUMS.txt` and printed". `SC-subjects.xls` is checked but does not appear in cell 59.
5. **README:** "SHA-256 of every file read". For ds005555, cell 59 lists only the EEG files. `sodyn.py` checks the scoring files by git SHA-1 and does not check `participants.tsv`.
6. **Cell 18, the Summary (cell 60) and the README row for ds3-isolated-higher** do not say that the outcome rests on an assumption, although the record has `assumed: true`. Cell 18 does explain the choice of night in its text.
7. **Finding 11:** "No claim on dataset 1 or on the pooled data can be tested without them". This contradicts the partial grade of isolated-consecutive-morphology (cell 52). Finding 11 is an older copy of finding 9, and it omits the supplementary data of studies 1 and 2.

**Direction of T2.** At length 2 the coefficient is positive in dataset 3 (1.62) and with C3 (0.17 and 0.45), as in the paper, although the young mean is lower. The claims file judges direction on the means, so no grade changes. Cell 41 says this in general terms. Cell 21 should say it too, since the p-value there does not itself test the claimed direction.

**My round-1 reasons.** They are stated faithfully, close to my wording, for all 57 claims, and the numbers match my report. The `agrees: true` for ds2-shorter-trains refers to the round-1 grade of reproduced and does not cover the present outcome.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Reading rule differs between datasets | Resolved in form: one rule per dataset, with deviations stated. The evidence is still used unevenly (section 1). |
| 2. ds2-shorter-trains rests on noisy C3 | Tested and answered. Noise explains the trains of over 11 SOs in sub-3 and the length 7 result, but not length 2. The new outcome goes too far the other way. |
| 3. Morphology blocked too broadly | Resolved |
| 4. SC458 run | Resolved. The trace in cell 9 supports an artifact. |
| 5. Repeated people | Resolved (cell 37) |
| 6. Wrong confidence interval label | Resolved (cell 49) |
| 7. SC4121 lights-off time | Resolved, recorded as a finding |
| 8. Pooled mismatches | Partly explained and otherwise listed as unexplained. No outcome depends on them. |
| 9. Forcato 2020 statement | Resolved in cell 0, `missing_datasets` and finding 9. Not resolved in finding 11 or in the notes of the five ds1 claims. |

My requests for installed versions, per-subject values, a C3 run without noisy recordings and the raw trace are met.

**What remains that bears on a conclusion**

1. Compare the channel readings with Table S7 in the notebook. Then either adopt a C3-based per-recording rule for all dataset 2 claims, or keep the cleaner channel and state next to each outcome that Table S7 disagrees with it.
2. Change ds2-shorter-trains from not reproduced, or justify keeping it against that evidence.
3. Mark ds2-density-regression as assumed, and report the C3-with-C4 variant for it, for ds2-isolated-higher and for ds2-density-matched-epochs.

T1 and T2 are still not checked against glmmTMB and DirichletReg. The record says so.

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to it. None gives `versions` or `fixed_in`. The two rated findings are:

- **Finding 1 (SC4121 lights-off, minor):** cell 6 shows it, with 47.0 minutes of sleep, 0.0 minutes to lights off, and stage 2 in the next 10 epochs. Minor is right. The table lists only recordings with at least 10 minutes of sleep before lights off, so "the other recordings checked" means those three.
- **Finding 2 (SC4582 run, major):** major is right. An unmarked run changes a main result, but the artifact is inferred, affects one recording and is plain in the trace. The named cell (8) shows the 205 of 412 SOs, the 1.08 s interval and that no other recording is like it. The spectrum and the Pz-Oz and EOG comparison are in cell 9, and the means of 0.866 and 0.849 are in cell 17. The finding should name those cells too.

Finding 10 is unrated. Cell 7 shows its counts, but its last sentence, on one recording per person, rests on cell 37.
