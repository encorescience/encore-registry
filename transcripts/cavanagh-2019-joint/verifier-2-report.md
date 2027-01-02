**Verifier report, round 2: Cavanagh et al. 2019, ds005114 1.0.0**

**Main result.** The EEG text does not describe the outputs in this notebook. The conclusions, attempt record and finding notes quote numbers from a different execution. The seeds are fixed, but the same seeds now give different values, and some outcomes flip at the claim's own seed:

| At the claim's seed | Text | Printed output |
|---|---|---|
| fig4ac, reading (a), largest difference | 3.95 Hz (partial) | 6.88 Hz (reproduced), cell 66 |
| fig4eg, reading (a), cluster p | 0.048 (partial) | 0.054 (not reproduced), cell 69 |
| suppfig7, reading (b), left / right r | -0.11 / -0.12 (not reproduced) | -0.128 / -0.100 (**reproduced**), cell 92 |
| suppfig11, FCz-C6, reading (b), p | 0.063 | 0.040, cell 98 |

- **Cause:** I have not established it. The draws are seeded and the ICA has no random start. The ICA is fitted in float32 with a tolerance of 1e-3, so numerical differences between machines are a plausible source.
- **What I could not see:** `docs/protocol.md` was not among my materials. I used the rule the notebook states: the claim's seed decides, and reading (b) is adopted where the O1 readings (blink components) differ. In round 1 I used the majority of the ten runs.

## 1. Outcomes

The claims file has 33 claims. The record has 16 reproduced, 3 partially reproduced, 6 not reproduced and 8 blocked. The README and Summary tables match the record.

**I disagree with one outcome.**
- **suppfig7-recovery-by-hemisphere** is recorded as not_reproduced. Under the notebook's own rule, cell 92 gives **reproduced**, with `assumed: true` and seed-sensitive. Cell 101 also prints "reproduced" for (b), +0.
- The result is fragile: the margin is 0.03 in r, and 5 of 10 runs meet the criterion. The record should say so.

**I agree with these outcomes, but the basis must change.**
- **fig4ac, partially_reproduced:** holds only under reading (b), because (a) gives reproduced. It needs `assumed: true`. The runs split 5 to 5.
- **fig4eg, not_reproduced:** both readings now fail at the claim's seed, so the assumption is no longer needed. Six of ten runs are partial or better, so my round-1 majority rule would not give this outcome.
- **table3-left-synchrony, partially_reproduced:** holds at the claim's seed under both readings, but in only 3 of 10 runs. The majority rule would give not_reproduced.
- **table3-eeg-reliability, partially_reproduced:** under (b) at the claim's seed it passes by a hair. mTBI bilateral ICC is 0.130 against power 0.132, and by alpha it fails.
- **suppfig11, reproduced:** holds for the adopted sites CP3/CP4 only. Read literally, the criterion is now unmet under both O1 readings.

**I agree with the other 27 as stated.**
- This includes fig4d (8 of 10 runs; p = 0.041 to 0.042 at +3000), fig4h, right synchrony, fig5, suppfig6, all questionnaire and behavior claims, suppfig8 clusters (last step only) and the 8 blocked claims.
- `table3-no-control-specific-deficit` stays fragile, and the text now says so.

**Assumptions**

| Assumption | Stated | Reasonable |
|---|---|---|
| table2, which entries are motor vehicles | yes | yes |
| suppfig11, CP3/CP4 | yes | yes, from the authors' revision script |
| O1 reading (b) | yes | acceptable but arbitrary |

"Matches the deposited synchrony slightly better" holds for averaged draws (0.81 against 0.78). With one draw, (a) is better (0.78 against 0.75, cell 61).

I found no place where the claims file misreads the paper. Its header is still out of date on two scripts.

## 2. Sentences the outputs do not support

Cells 18 to 56, 104 and 107 are supported. The problems are in the EEG conclusions.

| Text cell | Quoted | Printed |
|---|---|---|
| 64 | one draw "0.54 and 0.56"; exact cosine "0.18"; no interpolation "0.51" | 0.54 and 0.57; 0.19; 0.52 (61, 63) |
| 67 | "3.95 Hz and 460 ms, under both readings" | (a) 6.88 Hz, 330 ms (66) |
| 70 | "p = 0.198"; "Reading (a) has one (p = 0.048)" | 0.200; 0.054, so none (69) |
| 70 | "0.012 with p = 0.040 under (a)" | 0.011, p = 0.047 |
| 70 | "in all five seeds under (a)" | three of five |
| 70 | "synchrony is largest at 520 ms" | 470 ms (a), 510 ms (b) |
| 75 | group "0.25 (a)"; session 1 "0.86"; "p = 0.039 under both" | 0.257; 0.833; 0.042 and 0.041 (74) |
| 75 | without 3026 "0.44 and 0.39"; dominant trials out "0.061 and 0.071" | 0.465 and 0.396; 0.061 and 0.065 |
| 78 | group "0.24 to 0.29"; interaction "0.076 to 0.084" | 0.272 to 0.287; 0.076 to 0.105 (77) |
| 78 | session continuous "0.048 (a) and 0.047 (b)"; clock "0.034" | 0.057 and 0.042, so (a) is no longer below 0.05; 0.030 |
| 78 | AF8 three-way "0.027 and 0.023", "0.069 and 0.060" | 0.028 and 0.024; 0.067 and 0.058 |
| 81 | interaction "0.029 under (a)"; group "0.73 and 0.84" | 0.021; 0.75 and 0.75 (80) |
| 81 | "four of the ten runs, those of the claim's seed and of +2000" | three; (a) +2000 has p = 0.054 |
| 81 | 55 draws "0.24 and 0.12"; clock "0.052 and 0.015" | 0.245 and 0.126; 0.034 and 0.012, both significant |
| 84 | "0.83 (a) and 0.72 (b)", "0.94 and 0.76"; smallest "0.080" | 0.91 and 0.85; 0.93 and 0.73; 0.100 (83) |
| 84 | AF8 "no term has p below 0.14" | 0.112 under (b) |
| 87 | alpha exception is "(b) with seed +4000" | (b) with seed **+0**, the claim's seed (86) |
| 90 | "r = -0.20 (a) and -0.18 (b)", "p = 0.27 and 0.32" | -0.18 and -0.20; 0.33 and 0.28 (89) |
| 90 | range "-0.02 to -0.32"; "p = 0.070"; controls "0.41 and 0.95" | -0.01 to -0.33; 0.064; 0.42 and 0.99 |
| 93 | "neither reading meets the criterion"; "-0.11 … -0.12"; "none under (b)" | (b) meets it; -0.128 and -0.100; two of five (92) |
| 93 | 55 draws "-0.27 and -0.03, -0.18 and -0.15" | -0.25 and -0.05; -0.20 and -0.16 |
| 96 | controls "2.5 at session 2 … two of ten runs", "10 at session 3"; mTBI "7.5 to 10" | 3, one run, 10.5; 8.5 to 10 (95) |
| 99 | smallest "0.19", "0.093"; C6 "0.022", "not under O1 (b) (0.063)" | 0.232; 0.098; 0.017; 0.040, significant (98) |
| 99 | C6 "four of ten runs"; "met … under O1 (b)" | five; met under neither |
| 108, Summary | "matched at 0.18"; suppfig7 row | 0.19; see section 1 |

- **Summary:** "six change outcome with the draw" is supported by cell 101.
- **Omitted result:** with AF8, group by laterality is also significant under (b) (p = 0.0497 and 0.039, cell 77). Neither the conclusion nor the finding says so.

**README**
- "About 15 minutes" is wrong. Cell 106 prints 37.8 minutes, of which 33.5 are EEG (cell 59).
- The suppfig7 row needs changing, and the fig4ac and fig4eg rows need their assumption marks changed. The rest is supported.

**Attempt record**
- The notes of all eleven EEG claims carry the same stale numbers, including the seed lists and the `measured` values: eeg-reliability should be 0.194 and 0.132, and fig5 should be -0.196.
- The EEG deviation "0.77 and 0.74 with one draw" should be 0.78 and 0.75.
- The ICA check "smallest r 0.9998" should be 0.9969 (participant 3074, reading (a), cell 59).
- The suppfig11 finding says "four of ten runs"; it is five. The s6b finding has the old p values.
- The responses on fig4ac, fig4eg, fig4d, fig4h, left and right synchrony, eeg-reliability, fig5, suppfig7, suppfig6 and suppfig11 repeat these numbers.

**My round-1 reasons** are stated faithfully, condensed from my wording. One point is missing: the epoch-rejection rule can miss a large artifact on a single channel.

## 3. Round-1 points

**Resolved**
- **B1, poor match:** the cause was the interpolation formula. Cell 63 shows r rising from 0.19 to 0.81.
- **B3:** the difference between the cluster claim and fig6d, the column-wise z-scores and the mask geometry are explained.
- **B4:** the TOPF result now has proper weight and its own finding.
- **B5:** models were rerun without the extreme recordings.
- **B6:** the BAD list is stated as a limitation that cannot be fixed.
- **B7, B8, B9, B10, B11, B12:** all addressed.
- **Section C:** channel order, the F5 column, the ICA comparison and `MEGA_FA_SYNCH_corr.mat` are now printed.

**Partly resolved**
- **B2:** the run-by-run table is a good addition, but one reading at one seed still decides suppfig7 and fig4ac.
- **B13:** acknowledged, file unchanged. It affects no conclusion.

**What remains and bears on a conclusion**
1. Rewrite every EEG conclusion, note, finding and response from the outputs in this notebook.
2. Correct suppfig7, and the `assumed` marks on fig4ac and fig4eg.
3. Same-seed results are not stable between executions. Make the fit stable (for example float64 and a tighter tolerance) and show that two runs agree, or state the instability as a limitation. `seed_sensitive` does not cover it.
4. State that eeg-reliability passes by 0.002 under (b), and fails there by alpha.

## 4. Findings rated `critical`

Two findings are rated critical. Neither gives `versions` or `fixed_in`.

**Finding 1, one recording stored as sub-036 and sub-037.**
- Cell 6 shows it: same checksum, identical events (1113 rows), zero difference over 4 s, both Original_ID 3013, and two URSIs.
- The count of 91 folders against 90 participants is in cell 3.
- `critical` is right.

**Finding 2, `trial_type` labels in events.tsv.**
- Cell 11 shows the counts: 1954 + 7636 = 9590 B cues, 2522 bX probes labelled `Probe_bY_onset`, and 3876 labelled `STATUS`.
- It does not print that `CueBOnset` covers "codes 7 to 12 only"; a table of B cue code by label would.
- The finding should also say that its counts leave out sub-036 and the two recordings with unusable triggers.
- `critical` is right because bX probes are filed as bY. The unlabelled B cues alone would be `major`, since the low count is noticeable.

## 5. Plots

I opened all 35 images. All are readable, and every plot agrees with the printed numbers of its own run.

**Plots that contradict the text beside them**
- **Cell 69:** no significant cluster in the window under (a), where cell 70 claims one.
- **Cell 92:** a reading (b) point lies inside the shaded "claim holds" area, where cell 93 says none does.
- **Cell 101:** suppfig7 is "R" in the boxed (b) +0 column.

**Minor problems**
- **Cell 11:** does not plot what finding 2 states. It shows probe counts by code, not labels by code. It marks 63 as bY in events.tsv but not 57, which has the same wrong label.
- **Cell 86:** patient 3026 at -27.8 dB squeezes the left panel, and the two panels have different scales.
- **Cell 98:** shows reading (b) only, with no p values, so the FCz-C6 effect is easy to miss.
- **Cell 74:** the axis is cut at -11 dB, but the outlier is marked and labelled, so it does not mislead.

**Missing plots**
- The exchanged-row reliabilities (cell 55) have no plot; only the labelling of Table 3 is drawn.
- The missing diffusion data (cell 13) has none, and the notebook gives a fair reason.
- No other tested claim, and no other critical or major finding, lacks a plot.
