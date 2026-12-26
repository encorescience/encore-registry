# Verifier report, round 2: mccallum-2017-01

I did not rerun the notebook or download the dataset. `docs/protocol.md` was not among my materials, so I could not check its rule for disagreeing readings. The claims file has 30 claims and the attempt record has 30 outcomes: 7 reproduced, 4 partially reproduced, 5 not reproduced and 14 blocked.

## 1. Outcomes and assumptions

**I agree with all 30 stated outcomes.** They follow from the criteria on the leading readings.

| Claim | Agree | Assumption, and remarks |
|---|---|---|
| fig3c-two-groups | yes | Clusters (C1): stated, reasonable. No day passes under T1/T2 × S1/S2, either dead time, or at the starting clusters (cells 11, 14). |
| fig3d-group1-falls | yes | Threshold (T1): stated, reasonable. T2 gives partial (p = 0.12–0.23, cell 20). |
| fig3d-group1-recovers | yes | Threshold and recovery window: stated, reasonable. 11 of 16 readings reproduce (cell 23). |
| fig3d-group1-returns-to-baseline | yes, fragile | Threshold and window are stated. **The rate measure is not stated as an assumption, and the outcome turns on it.** T1 S1 W1 gives p = 0.030 with R1 and 0.058 with R2 (cell 26). |
| fig3d-group2-rises, fig3d-group2-recovers | yes | None needed. All 8 and all 16 readings agree (cells 29, 32). |
| fig3d-group2-above-baseline | yes | Threshold and window are stated. **The unit of clustering is not stated as an assumption, and the outcome turns on it.** T1 R1 W1 gives p = 0.063 with S1 (partial) and 0.023 with S2 (reproduced) (cell 35). |
| fig3-hypoxia-repeatable-days | yes | None needed. Holds on 3 of 3 days in every reading (cell 38). |
| table1-refractory-below-017 | yes | Threshold and clusters: stated, reasonable (cell 41). |
| table2-group1-more-undetected | yes | Threshold and clusters: stated, reasonable (cell 44). |
| table2-few-censored-overlapping | yes | Clusters: stated, reasonable (cell 47). |
| fig4a-pc-stable | yes | Per-day uncentred components, and clusters: stated and well supported by the axes in the supplementary text and by `plot_features`. The alternative (a) gives 6 of 6 and is disclosed (cell 50). |
| fig4b-crosscorrelation-trend | yes, weak | Threshold, clusters and regression test: stated, reasonable (cell 53). |
| fig4cd-refractory-day10 | yes | Clusters: stated, reasonable (cell 56). |
| methods-five-components | yes | None needed (cell 59). |
| snr-above-10db | yes | None needed. The criterion makes one nerve without data partial (cell 62). |
| 14 blocked claims | yes | `data_missing` is right (cell 65, and my round-1 check of the file list). |

**Claims file.** I found no misreading of the paper that affects a test. The quotes match the paper text; the one for fig6-7-no-inflammation is shortened with an ellipsis. The Table 1 and 2 values used for the limits are correct.

## 2. Sentences the outputs do not support

**Contradicted or overstated**

1. **Cell 42:** "The fraction falls as the threshold rises, and at 7 SD all six are below 0.17". The record says the same ("The fraction falls with the threshold").
   - This is broadly true for Group 1 only. Group 2 on day 16 rises: 0.054 (T1), 0.061 (5 SD), 0.081 (6), 0.143 (7), 0.323 (8).
   - At 8 SD only 5 of 6 are below 0.17 (cell 41). The 8 SD result should be stated.
2. **Cell 42:** "Repeat detections explain part of the Group 1 violations".
   - A 1.75 ms dead time removes close intervals mechanically, whatever their cause.
   - With that dead time taken out of the formula, the Group 1 fractions are 0.60, 0.57 and 0.71, against 0.45, 0.71 and 0.70 without it (cell 41). They fall only on day 10.
   - The cell reports these values, but the record's note gives only 0.26, 0.24 and 0.30 with "3 of 6". It should add the corrected 2 of 6.
3. **Cell 15:** "There are too many pairs of detections 1.25 to 1.75 ms apart, most clearly on day 10". The record's fig3c note says the same.
   - Day 7 has 11 + 29 = 40 pairs against about 36 expected, so there is no clear excess in that range.
   - Day 16 has its excess in the first bin only (90 and 32, against 32 each) (cell 13).
4. **Cell 54:** "so the spikes of the two groups avoid each other, as those of one unit would".
   - The dip is real, but on day 10 the outputs also show 341 Group 1 then Group 2 pairs at 1.25–1.75 ms (cell 13). The figure has an isolated peak at −2 ms.
   - The sentence needs that exception.
5. **Cell 51:** "Within each day the larger spikes stay at larger values of the first component".
   - This is true under (a0). Under (b), named in the sentence before, Group 2 has the smaller values (for example −17.27 against 4.23 on day 7, cell 50). The sign there is arbitrary.
6. **README:** "most often the spike threshold". In the record the threshold and the clusters are each named as an assumption for 7 claims, so it is a tie. The README also lists only "Figure 4 and Tables 1 and 2" as resting on the clusters, although fig3c-two-groups does too.

**Incomplete headings**

7. **Cell 27:** "not reproduced, on an assumption about the threshold". The outcome also rests on the recovery window, as the record says, and on the rate measure. With T1 alone, 5 of 8 readings would reproduce it.
8. **Cell 36:** "on an assumption about the threshold and the recovery window". The unit of clustering should be added. The only two significant readings are both S2.

**Relevant results left out**

9. **Cells 30 and 33, and their notes:** at 3 SD, Group 2 neither rises nor recovers significantly (p = 0.13 and 0.50; cells 29, 32).
10. **Cell 24 and its note:** Group 1 recovery is not significant at 3 or 7 SD (p = 0.37 and 0.23; cell 23).
11. **Cell 27 and its note:** only the favourable 4.5 and 5 SD values are quoted. At 3.5 SD p = 0.0029, and at 7 SD the rate is significantly higher after recovery (+1.31, p = 0.012; cell 26).

**Not shown by any output**

- The scikit-learn check of the mixture fit. The record says it was not run in the notebook.
- The SPARC search that found datasets 316, 400 and 522.
- The README's "about three minutes".
- "The readme calls the dataset complete" (finding 1).
- The claim in cell 4 that the source manifest gives the number of events per file.

All other numbers in the Result cells, the Summary, the README and the record's notes match the outputs. The README and Summary tables agree with the record.

**My round-1 reasons.** The record states them faithfully, condensed and close to my wording. `agrees: false` for fig4a-pc-stable is right. One reason is missing there: the supplementary legends say each plot uses that day's data, which favours per-day components. The author uses that argument in the deviations without crediting it to round 1.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, undetected port | **Resolved.** The code now uses `crit >= m`, and seven known fractions are recovered within 0.02 on average (cell 6). My expectation that T2 was too high was wrong: it is now 5.1, 7.1 and 6.8 SD. |
| B2, repeat detections | **Resolved for the outcomes.** Intervals, tail waveform, dead-time variants and the filter's own response are shown (cells 13, 14, 41, 56). No outcome changes. Items 2–4 above remain as wording. |
| B3, dependence on C1 | **Resolved.** Stated in every affected conclusion, the Summary and the README. |
| B4, fig4a centring | **Resolved.** Uncentred scores are added and adopted, and the outcome changed to partial. |
| B5, fig4b weak support | **Resolved.** The shape is described and a 20 s block test is added. |
| B6, seeds; B7, author's choices | No action was needed. |
| C1–C4, missing outputs | **Resolved** (cells 9, 13, 14, 50). |
| C5, raw data; C6, protocol and Figure 3d table | Still not checkable by me. |

**What remains that bears on a conclusion**

1. State the rate measure (R1) as an assumption of fig3d-group1-returns-to-baseline, and the unit of clustering (S1) as one of fig3d-group2-above-baseline.
2. T2 is not sharply determined. On day 7, 6.7 SD matches as well as 5.1, and on day 10 values from 6.5 to 7.1 SD are close (cell 9). This is disclosed, but no claim was run at the alternatives, so p-values quoted "with T2" are for one of several near-equal choices.
3. The threshold and the hand-made clusters remain unknown. Only the authors can settle this, and the record asks them.

None of these changes an outcome.

## 4. Critical findings

**No finding is rated `critical`, and I would not raise any to it.** None gives `versions` or `fixed_in`.

| No. | Finding | Rating given | My view |
|---|---|---|---|
| 1 | Missing data | major | Agree. Cell 65 supports it, except for the readme statement. |
| 2 | Nerve pair named only in a script comment | minor | Agree. Cell 5 shows the comment and matching signals. It does not show that the metadata sheets are silent. |
| 3 | Trigger drops | minor | Agree. Cell 68 shows four of seven recordings, up to 585 ms. |
| 4 | Manifest time and readme | minor | Agree (cell 67). |
| 5 | Duplicate copies | minor | Agree. The copies share name and checksum, so the duplication is evident from the files (cell 66). |
| 6–8 | Methods unavailable | none | These name no cell. The numbers in 6 match cell 9, and the statement in 8 about which reading keeps the groups in place matches cell 50. |
