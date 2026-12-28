**Verifier report, round 3: martinez-2022-01**

The claims file and the attempt record each hold 74 claims. One outcome has a `proposed` entry. If it is adopted, the record goes from 51 reproduced, 12 partially reproduced, 7 not reproduced and 4 blocked to 50, 12, 8 and 4. Cell indices are those of the current notebook. In my round 2 report this analysis was cell 86; it is now cell 88.

| Claim id | Proposed outcome | Agree | Your outcome if different | Reason |
|---|---|---|---|---|
| figs2-2-faster-decrease-with-cutoff | not_reproduced | Yes, keeping `assumed: true` | none | Cell 88: in sessions 6 and 7, the claims file's reading (a), the mean area from 2.5 to 5 s is larger with the 5-s limit. It is 1.04 (4 sessions) or 0.94 (6) against 0.63 (3). The criterion asks for a smaller area, so it is not met under either way of counting sessions. |

## Checks

**The numbers derive from the data.**
- Cell 88 computes the areas with `area()` from cell 85. That function reads the waiting times of single 8-lick trials from WT_Histograms.xlsx through `waits()`.
- Every number in the proposed reason that comes from the analysis matches the output of cell 88, including p = 0.11 and 0.095.
- I read the code and the stored outputs and re-ran nothing.

**The choice was not made to reach the result.**
- Reading (a) is the first one in the claims file, and it uses the sessions compared in the legend of Figure 2, figure supplement 2F and G.
- The order of steps, with the peak set first and the area summed without smoothing, was adopted after round 1 because the authors' code does it that way. I did not re-check that code this round.
- The outcome in the record is the one that depended on a later choice. Once the order was corrected, reading (a) failed and the outcome was kept on late sessions.

**The criterion is applied as written, with one difference.**
- The criterion names a 4-bin smoothing span, and the main curve is not smoothed.
- This does not decide the outcome. With the peak set first and the curve then smoothed over 4 bins, the areas are 1.07 or 0.97 against 0.63 (cell 88).
- The criterion has no rule for a partial outcome and does not say what to do when its readings disagree. That is why the outcome should stay marked as assumed.

## Corrections to the proposed reason

None of these changes my agreement.

1. **"Has no basis in the paper" is too strong.** The claims file lists late sessions as reading (b). The paper's sentence cites the whole supplement and says "see below", which may point to Figure 4I and its 21 late sessions. It would be accurate to say that late sessions have less support than sessions 6 and 7, as cell 89 does.
2. **The contrary results are incomplete.** The reason mentions only the 4-bin span. When the curve is smoothed over 3 bins before its peak is set, the area is also smaller with the limit for sessions counted from shaping (1.01 against 1.17). It is slightly larger for sessions counted from the first with the limit (1.20 against 1.17). So three of the ten comparisons for sessions 6 and 7 meet the criterion, all with smoothing first (cell 88).
3. **The count from shaping barely tests the claim.** Cell 85 shows that the 5-s limit starts at session 8 for rat 35, 9 for rat 37 and 7 for rat 41. Only one of the six sessions behind the 0.94 had that limit. The 1.04 is the relevant figure, and the reason should say so.

## Limits on what the outcome means

- **Weak comparison group.** The 0.63 comes from three sessions of rats 11 and 12. The two sessions of rat 12 (0.46 and 0.50) have 8 and 4 trials in their highest bins, at 5.3 and 7.1 s, both beyond the window (cell 88). Their small areas come from a late, poorly defined peak and do not show a fast decrease after 2.5 s.
- **Unequal data.** The file has none of the late trials of rats 35, 37 and 41, and waits in the 2.5 to 5 s sheets end at 5.03 s (cell 22). Their curves cannot peak beyond the limit, while those of the 2.5-s rats can. The proposed reason and cell 89 should mention this. No output shows the comparison with both groups cut at 5 s.
- **Missing sessions.** Waiting times are deposited for only part of the 2.5-s sessions, for example 2 of 6 for rat 11 and 8 of 15 for rat 12 (cell 21).

The outcome therefore means that the deposited data do not meet the criterion in sessions 6 and 7. It is not evidence that the paper's sentence is wrong. The record's question to the paper's authors, about which sessions and what order of steps the sentence rests on, should stay open.

## Claims file

I found no definite misreading. One point is for a reader to check:

- This criterion fixes the comparison group as the five adults with recordings. The criterion of figs2-2fg-learn-upper-limit calls the group for the same panel open.
- The Methods (Subjects) say that the rats of the 2.5 to 5 s experiments supply Figure 2, figure supplement 2, "all except S2f, see below". The text I have does not clearly say which rats panel F shows.
- The printed p = 0.8857 is the exact Mann-Whitney value 31/35, which is possible with 4 against 4 sessions. The deposit gives 2 against 3 for the recorded adults (cell 85), so panel F used sessions that are not among those available here.
- If panel F shows the adults without implants, the comparison cannot be run, because the deposit has no single waiting times for them (cell 21).
