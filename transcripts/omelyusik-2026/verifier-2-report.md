# Verifier report, round 2: omelyusik-2026

**Basis**
- The claims file has 56 claims, and the attempt record has the same 56 ids. The record gives 25 reproduced, 16 partially reproduced, 11 not reproduced and 4 blocked.
- I compared the conclusions, record notes, summary and tagged outputs by script and by reading.
    - All 52 "Result" conclusions match the record's notes word for word.
    - The summary table matches the record.
    - Every `output` name in the record exists in the notebook, and no cell has an error.
- `docs/protocol.md` was not in my materials. I therefore take the "claim's own seed decides" rule from the record and could not check it.
- I did not download the recordings or re-run the notebook.

## 1. Outcomes

I agree with 54 of the 56 outcomes, including the 4 blocked ones. The two disagreements both depend on the seed rule.

| Claim | Record | Mine | Reason |
|---|---|---|---|
| figs10-pbc-other-rois | reproduced | partially reproduced | Cell 174: with all 32768 sign flips, which leaves nothing to random draws, the within-LMTG cluster has p = 0.058. It also fails in the other four seeds and at quantile 0.975. |
| figs9-pbc-bottom-up-performance | not reproduced | reproduced, fragile | Cell 171: the claim holds in 93 of 100 splits with the 400–600 ms baseline. Averaged over splits, with one value per pair, p = 0.011. It holds in only 27 of 100 with the other baseline. |

If the seed rule is as the record quotes it, both recorded outcomes follow it. Both are marked `seed_sensitive`, and the evidence against them is disclosed.

**Changed since round 1**
- **fig3c-rmtg-beta-burst-rate:** I now agree with partially reproduced. The encoding cluster has p = 0.0535 with 10,000 flips (cell 59).
- **fig4b-rmtg-beta-period:** the record now gives the outcome I gave.

**Assumptions (`assumed: true`, 6 claims).** All are stated, and I find all reasonable.

| Claim | Assumption | Comment |
|---|---|---|
| fig5a-dpli-correct, fig5a-dpli-incorrect | wrapped phase difference | It is the definition the paper cites. The record says the paper's code gives the opposite outcome. |
| figs7a-rmfg-lmtg-raw-rate | GLME coding | Six of seven codings give the outcome. |
| figs12-mutual-information | GLME coding and estimator | This is the weakest one. The outcome holds in 6 of 9 and 2 of 9 codings, and neither estimator is the paper's. The conclusion says so. |
| figs8b-parallel-dynamics | measure of likeness | Set by the claims file. |
| figs11-top-pbc-performance | ranking and baseline | All four combinations are shown. |

**Claims file.** I found no misreading of the paper that changes an outcome.

## 2. Sentences the numbers do not support

**Bearing on a conclusion**

1. **Attempt record, deviations of 13 claims.** Each says of the toolbox's edge rule: "Its rule is shown as the variant 'toolbox edges'". No such variant is printed for these claims:

   | Claim | Cell |
   |---|---|
   | fig2b-single-trial-bursts | 41 |
   | figs5-short-window-correlations | 97 |
   | figs8b-parallel-dynamics | 100 |
   | fig4b-lmfg-period-averages | 122 |
   | fig4b-rmtg-beta-period | 125 |
   | figs7a-raw-rate-performance | 128 |
   | figs7a-rmfg-lmtg-raw-rate | 131 |
   | figs3-trial-by-trial-glme | 134 |
   | figs9-pbc-performance | 168 |
   | figs9-pbc-bottom-up-performance | 171 |
   | figs11-top-pbc-performance | 177 |
   | figs12-mutual-information | 182 |
   | figs14c-rmtg-beta-rate-cohorts | 195 |

   Several of these have p values near 0.05, for example 0.055 and 0.060 in cell 134 and 0.040 in cell 128. Their dependence on edge handling is untested.

2. **Finding 18: "Four outcomes depend on it."**
   - The count covers only the claims where the variant was run (see point 1).
   - fig5c-pbc-bottom-up does not change with the edge rule alone. Its cluster stays under "toolbox edges" and goes only when order 6 is added (cell 154).
   - figs6d-lmtg-anticorrelation does change with the edge rule alone, to partially reproduced (cell 83). Neither its conclusion nor the finding says so.

3. **Cell 204 and finding 7: "Seven claims that are not or only partly reproduced ... are reproduced" with the code's null.** The outputs show nine. The two missing ones, both with the 400–600 ms baseline, are:
   - figs9-pbc-bottom-up-performance, where N-b gives -[900-1300] and -[1300-1700] (cell 171);
   - figs11-top-pbc-performance, where N-b gives a positive delay cluster in all three comparisons, including +[2500-2800] within RMTG (cell 177).

4. **README: "The reproduced PBC results repeat the paper's numbers ... PBC rises in the delay, and is higher in correct trials, just as much when phase and bursts come from different trials."**
   - This is too general. It holds for LMFG phase with RMTG bursts (cells 151, 158, 168).
   - For figs10, which is recorded as reproduced, the mismatched reference has no cluster against fixation (cell 174).
   - Most of the PBC claims have no printed PBC value in the paper to repeat.

5. **Cell 180, figs11.** The conclusion says the within-LMTG comparison has "a delay cluster with correct above incorrect".
   - That is true only after baseline subtraction. Raw delay PBC within LMTG is lower in correct trials, 0.2153 against 0.2339 (cell 177).
   - Observed less mismatched PBC within LMTG has negative clusters late in the delay (cell 179).
   - The conclusion mentions neither. The criterion asks for the size of the effect, and the conclusion does not give it.

**Minor**

6. **Cell 87, figs15c-missouri-lmfg.** "r is -0.018 to -0.036 ... still outside tolerance in every reading". The value -0.0359 is within 0.005 of -0.04. It is the channel count (10 or 6 against 9) that fails (cell 86).
7. **Cell 152, fig5c-pbc-top-down.** The spans, including 1300–1900 ms, are said to hold "under every null, variant and seed". The 1300–1900 ms cluster is absent at N-a, quantile 0.975 (cell 151). The outcome is not affected.
8. **Cell 135, figs3-trial-by-trial-glme.** "Two post hoc comparisons hold" is true only when bursts across a border are left out. When they are counted, fixation to delay has p = 0.196 and 0.451, and period is not significant under the adopted coding (cell 134). The outcome is the same, but different parts carry it.
9. **Cell 6.** "Channel, pair and subject counts equal the paper's" conflicts with cell 8 and finding 1, since MU7 is missing.
10. **Cell 6 and README.** The weak stimulus response is assigned to P4, MU1 and MU5. MU4 is as weak during the first stimulus (1.17 and 1.30 over 1100–1500 ms, cell 5).
11. **README table.** Toolbox dependence is marked for fig2d, figs4d and figs15c-missouri-lmfg, but not for fig5c-pbc-bottom-up, which also changes.

I found no other sentence in the conclusions, summary, README or notes that the outputs contradict.

**My round-1 reasons.** The record states them in my words, and the `agrees` values are right. The only changes are qualifiers moved from my outcome column, which leaves fragments such as "(weak). Both differences...". "Same." and "As above." have lost the row they referred to.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. fig4b-rmtg-beta-period rule | Resolved (cell 125). The cell still prints a first "OUTCOME ... reproduced" line before the final one. |
| 2. Burst edges | Resolved for the four claims I named (cells 74, 77, 86, 95, 154). Section 2, points 1 and 2 remain. |
| 3. dPLI wrapping | Resolved (cells 138 to 145). |
| 4. Mismatched-trial reference | Resolved in the notebook (cells 158, 168, 171, 174, 179). The README wording remains. |
| 5. figs11 selection and dependence | Resolved (cells 177 to 179), except for the raw within-LMTG values. |
| 6. figs12 codings and estimators | Resolved (cell 183). |
| 7. Seeds and permutations | Resolved by exact or 10,000-flip tests and 100 splits. Two disagreements remain. |
| 8. Choice of GLME coding | Resolved. The same coding stays closest when the tested values are left out (cell 19). |
| 9. scipy unwrapping axis | Resolved (cell 138: 0.0% of steps in frequency, 87.0% in time). |
| 10. Time-shift reference | Resolved. |
| 11. Number of partitions | Resolved (cell 168, finding 19). |
| 12. Opposite-hemisphere channels | Resolved (cell 201), with the limit below. |
| 13. Reading (a) and the partial branch | Resolved (cells 23 and 29). |

My round-1 question on why figs1 fails is also answered. Edge transients do not explain the zeros (cell 33).

**What remains and bears on a conclusion**
- The outcomes of figs10-pbc-other-rois and figs9-pbc-bottom-up-performance.
- The toolbox variant that 13 records say is shown and is not. The GLME claims matter most.
- The count of claims that depend on the code's null, nine and not seven.
- The within-LMTG raw values in figs11.
- Cell 201 removes 3 of 30 Utah and 4 of 12 Missouri RMTG channels. No reference removes the same number of other channels, so a changed outcome may reflect fewer channels and not wrong labels. The conclusions that cite this cell should say so.

## 4. Findings

**No finding is rated `critical`.** The six findings about the data are rated major (1, 2, 6) or minor (3, 4, 5). The 13 about the paper have no severity. I would not raise any to critical.

- **Finding 1 (major), cell 8:** shown for both versions. Rating right.
- **Finding 2 (major), cell 9:**
    - The counts, the 7 channels and the P3 pair are shown.
    - Major is right. If the labels are the wrong part, this would be data filed under the wrong area. However, the coordinates in the files contradict the labels, so a user can see the problem.
    - "Seven claims on RMTG have another outcome" comes from cell 201, not cell 9. For fig4b-rmtg-beta-period and figs3-trial-by-trial-glme it holds only under the adopted coding. Cell 204 says this and the finding does not.
- **Finding 3 (minor), cell 10:** shown. Rating right.
- **Finding 4 (minor), cell 11:** shown. The sentence on gaps in `trial_idx` can apply only to 1.0.1, because 1.0.0 has no trialids tables (cell 13).
- **Finding 5 (minor), cell 12:** shown for P1 and MU3, the only recordings printed. The MU3 trialids mismatch also cannot exist in 1.0.0, although the finding lists both versions.
- **Finding 6 (major, 1.0.0, fixed in 1.0.1), cell 13:** the 14 trialids tables are only in 1.0.1, and every EDF is the same file in both. The output supports both the problem and the fix. Rating right.
