There was one question, about the median split. The reader's answer changed none of the outcomes. I re-ran the three affected claims under the amended claims file and updated the notebook and the attempt record. Lock, check (0 errors), the full run (118 s) and handover all passed. Nothing is committed or pushed, and I did not verify my own work.

**Question: on which side of the split does an Ospan of 68 fall?** The claims file had said high Ospan is 68 or more. The paper prints only the median (68) and the group sizes, 13 high and 12 low.

**What the answer changed:** the reader amended M4 so that the printed sizes decide. High is 68 or more, or above 68, whichever gives 13 and 12. The other split is shown but does not decide. The claims' statements, expected values and criteria are the same as before.

**What the data show:** high as above 68 gives 13 and 12, while 68 or more gives 15 and 10. This is the split I had already used, so no number moved. The median of 68 is that of all 27 people. Of the 14 who score 68 or less, two are the excluded outliers, which leaves 12.

| Affected claim | Earlier outcome | Outcome now | What changed |
|---|---|---|---|
| `fig2a-no-drug-difference-by-group` | reproduced | reproduced | The split is no longer listed as a deviation. Smallest p is .061 under reading (a). |
| `fig2b-crossover-means` | reproduced, on an assumption | reproduced, on an assumption | The split is no longer assumed. The outcome still rests on which session was the drug. |
| `fig2b-group-tests-not-significant` | not reproduced, on an assumption | not reproduced | It no longer rests on an assumption. The high group differs between drugs, p = .035 (a), .025 (b) and .007 (c). |

With high as 68 or more, `fig2b-crossover-means` would be partially reproduced. `fig2b-group-tests-not-significant` would be reproduced under reading (a) only. Both results are in the notebook as variants.

**Other edits**
- **Notebook:** it now picks the split from the group sizes in code and labels each table as deciding or shown only. The conclusions and summary are updated to match.
- **Claim notes:** each of the three claims says what the answer changed.
- **Finding on the median:** I changed its kind from `paper_inconsistency` to `methods_unavailable`, because the paper leaves the detail out and does not contradict itself. It is now a question for the paper's authors and points to the cell that shows the counts.

The totals are unchanged: 24 claims reproduced, 3 partially reproduced, 6 not reproduced and none blocked. The handover files for the verifier are in `executed/broadway-2018/handover/`.
