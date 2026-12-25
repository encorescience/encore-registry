# Verifier report, round 2: Rioult-Pedotti et al. 2015, DRYAD:mp5s3 v2823

The claims file has 26 claims. The attempt record has 26 outcomes with matching ids: 21 reproduced and 5 blocked. Cell indices count from 0 in the current notebook.

## 1. Outcomes and assumptions

**I agree with all 26 outcomes.** The 21 reproduced outcomes meet the claims file's criteria on the deposited data. The 5 blocked ones lack data the criteria need: fig2b-latency, text-pka-inhibitor-baseline, fig5a-d2-antagonist, fig5a-…-ltp-d1 and fig5b. Cell 7 now lists every sheet, table and cached link, which supports the blocks. I found no misreading of the paper in the claims file that changes a criterion.

Two outcomes carry `assumed: true`:

- **fig5a-plc-agonist-rescues-ltp-d2 (all 11 columns co-treated).** This is stated, and it is reasonable because the deposited mean, SEM and N equal the paper's. The alternative is run and gives partially reproduced (cell 89).
  - One argument for it is weak. The record and cell 18 say 9 of the 11 columns trace to the workbook captioned "3m3fbs+raclo". Dryad describes that workbook as holding two groups too (my round-1 B6), and neither text says so.
  - In cell 13 the first LTP block (H to K) traces only to that workbook's first block (J to M). The second block (O to S) traces only to its second (S to W). The same split in both files fits two groups as well as one.
- **fig5a-plc-agonist-alone-ltp-unchanged (42 responses before induction).** This is stated and reasonable. One of 8 variants falls outside tolerance and is disclosed. The outcome also holds for the rival group of columns (cell 92).

The Fig 2A and Fig 4B agonist outcomes depend on the file's group labels. This is stated in the conclusions and notes, which is sufficient.

## 2. Sentences the outputs do not support

**Affecting how a conclusion reads**

1. **Fig 2A variants without the shared rats.**
   - Cell 27: "sessions 6 and 7 are significant, which would be partially reproduced" and "no session is significant, which would be not reproduced".
   - The record's note says the same "By the criterion", and so does the README ("would be partially reproduced without the 5 shared PLC agonist rats, and not reproduced without all 8").
   - The criterion accepts Dunnett's test "under one of the named readings", and cell 26 prints these variants with the pooled error only. I rebuilt the residual-error tests from the printed differences and F values. The method returns the printed half width of 8.40 and the printed p-values for the full data.

   | Controls dropped | Residual-error p, sessions 5, 6, 7, 9 | Outcome by the criterion's wording |
   |---|---|---|
   | 5 agonist rats | 0.008, <0.001, 0.001, 0.014 | reproduced |
   | All 8 shared rats | 0.27, 0.13, 0.040, 0.105 | partially reproduced |

   - The stated results hold only if the pooled error alone decides. My round-1 report made the same omission for the 5-rat case. The text should say "with the pooled error" and print the residual variant.

2. **Fig 2B, smallest p.** Cell 39: "the tests by session, where the smallest p is 0.253". The record has "smallest p 0.253". Cell 38 prints 0.240 for the PLC inhibitor in session 1.

3. **Fig 2B, largest difference.** Cell 39: "the largest daily difference is -8.77 points on day 3". Day 1 is +8.94 (cell 38). It is the largest deficit, not the largest difference.

**Smaller errors**

4. **Averaging formula, record finding 9.** "the average is over columns J to S, 8 of 13 recordings". The recordings in J to S are J, K, L, M, N, O, P, R and S, which is 9 of 13 (cell 19). The 8 is the number under the square root in the SEM formula.
5. **Shared rats across experiments.** Cell 9 says "No other pair of experiments", and the record's response says a cell "compares the rows of every pair of experiments". Cell 8 compares Figs 2A, 2B, 4A and 4B. Fig 3A is not included.
6. **Finding 1.** "With only the 4 other controls, no session of Fig 2A differs from control" holds for success with the pooled error. For latency, sessions 3 and 4 still differ (p = 0.002 and 0.007, cell 32).
7. **Copied runs between recordings.** Cell 16 and finding 14 say no such run occurs between different recordings. Cell 15 skips every pair of a deposited amplitude and a cached amplitude, so those are untested.
8. **Marking of copied rows.** Cell 16 says "The files do not mark these rows", and finding 14 says "nothing in the files marks it". No output checks cell formulas in those rows, fill colours or comments.
9. **Shared-rat latencies.** Cell 97: "Their latencies are close too". Cell 11 shows this for six of the seven rats with latencies. Control 7 ranks 6th (r = 0.53), and control 1 is only loosely close (1.57).
10. **Fig 2B rate of learning.** Cell 42: "smaller than its changes between the other days". Cell 41 shows changes only up to day 5.
11. **Finding 13.** "printed and recomputed, are significant in sessions 3, 4 and 6 only" holds for the pooled error. The residual error adds sessions 1 and 2 (cell 32).

All other numbers I checked in the "**Result:**" conclusions, the Summary, the README and the record's notes match the outputs.

**Round-1 reasons.** The record states them faithfully, with agreement and outcomes correct for all 26. It leaves out two points:
- the rebuilt latency tests without the repeated session (B5), which cell 32 now covers;
- the remark that the claims file does not flag Dryad's two-group description (B8).

## 3. Status of round-1 points

| Point | Status |
|---|---|
| B1, shared Fig 2A controls | Resolved as disclosure; the outcome stated for each variant needs item 1 above |
| B2, two groups in the raclopride + agonist LTP file | Disclosed, run and marked as assumed; still open in the data |
| B3, agonist-alone group and baseline | Resolved; time courses and the rival group are shown (cells 86, 92) |
| B4, window for baseline transmission | Resolved (cells 61, 63, 96) |
| B5, repeated first session | Resolved (cells 26, 29, 32, 35) |
| B6, two recordings in two workbooks | Resolved for the duplicates; the two-group description of the amplitude file is not mentioned in the notebook or the findings |
| B7, search for missing data | Resolved (cell 7) |
| B8, claims file remarks | No action needed |
| C1, column treatments | No labels in rows 1 to 9 (cell 17); only the authors can settle it |
| C2, C3, C5, C6 | Resolved (cells 7, 86, 11 and 32, 5) |
| C4, rats reused elsewhere | Resolved except for Fig 3A |
| C7, raw data | Unchanged; I did not open the files |

**What remains that bears on a conclusion**
- The residual-error variants for fig2a-plc-inhibitor-impairs-learning (item 1).
- The smallest p and largest difference in fig2b-acute-plc-inhibitor-impairs-learning (items 2 and 3).
- The column grouping behind fig5a-plc-agonist-rescues-ltp-d2. The two-block match between the workbooks should be stated.

None of these changes a recorded outcome.

## 4. Findings rated critical

Four findings are rated `critical`. Each names a cell that exists. None gives `versions` or `fixed_in`, so there is nothing to check there.

| No. | Shown by the named cell? | Rating |
|---|---|---|
| 1, Fig 2A controls in Fig 4B | Yes, cell 11: 8 of 12 identical, 5 agonist and 3 control, and the closest latency row for six of seven. The sentence on the 4 other controls rests on cell 26 and needs "success rate, pooled error" (item 6). | `critical` is right. The same rats are filed under two experiments and, for five, two treatments, with no note. |
| 2, first session entered twice | Yes, cell 10: 24 of 24 and 23 of 23 rats, and 5 of 5 in both overtraining sheets. Both ANOVAs match. | `critical` is right. One session is deposited as two, and the interaction p moves from 0.0015 to 0.0192. |
| 3, two recordings in two drug groups | Yes, cell 13: D = N and E = O in 143 of 143 responses, and LTP column J follows E. The name PLCinh003 for column J is in cell 19. | `critical` is right. At least one recording is under the wrong group. The effect here is small (ratio 0.995 with or without them, cell 95). |
| 14, copied responses | Yes for the counts, cell 15: 14 of 31, 12 of 29 and 3 of 7 recordings; 12 LTP values with at least 16 of 20 copied; 5 and 22 pre-drug responses in columns G and H. Not shown: that nothing marks the rows, and the claim for all pairs of recordings (items 7 and 8). | `critical` is right, provided the rows are unmarked. Deposited LTP values change by at most 1.98 points (cell 45), but the last-10 PLC inhibitor test moves from p = 0.034 to 0.062 (cell 62). |
