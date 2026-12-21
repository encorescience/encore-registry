The reader's answer changed nothing in the claims file, so every outcome is the same as before. Each affected claim was re-run as the file has it, the entry passed `check` and a clean `all` run (568 s), and the handover is written to `executed/wickramasuriya-2019/handover/`. Nothing was committed or pushed.

**The question** (claim `table2-time-constants`): should the claims header say the paper uses p below 1 for its lp penalty, instead of calling p = 1 "the l1 case the paper cites"?

**The answer:** no change. The paper never says p is below 1. It also calls the u step "a sparse recovery problem with a constrained convex optimization formulation" (Methods 1.2.2), which only holds for p of 1 or more. So p = 1 stays an assumption, p = 0.5 may still be shown as a second reading, and the Table 2 and Figure 4 outcomes are marked as resting on the choice of p.

**What I updated:**
- **Helper and attempt record:** both now cite the Methods 1.2.2 passage as support for the assumed p = 1.
- **Notebook:** the header, the deconvolution section, the three Table 2 conclusions and the summary now state the answer and say that the outcomes rest on p.
- **Claim notes:** each affected claim's notes say what the answer changed (nothing) and that the re-run gives the same numbers.

| claim | outcome now | earlier |
|---|---|---|
| table2-time-constants | not reproduced, assumed p = 1 (2 of 12 values within 10%; p = 0.5 gives the same) | not reproduced |
| table2-impulse-counts | partially reproduced, assumed p = 1 (counts 121, 113, 73, 64, 314, 167; ranking holds at p = 1 with resampling a and fails at p = 0.5) | partially reproduced |
| table2-goodness-of-fit | reproduced, assumed p = 1 (R2 0.9963 to 1.0; p = 0.5 gives the same) | reproduced |
| fig4-participant1 to 6, fig4-cognitive-above-emotional, fig4-state-follows-hai | blocked, too_large; notes now say the outcome will rest on p once tested | blocked, too_large |

Two other things came up:
- **PhysioNet errors:** the first two runs failed because PhysioNet sometimes answered with HTTP 502. I added a retry on server errors to the helper's file reads and wfdb calls. File checksums are still checked, so the data read is unchanged.
- **Corrected numbers:** the earlier notes gave the squared-error spread over the 10 starts as 2.6 (participant 6) and 111.5 (participant 5, resampling b). No saved output shows those values. Two runs here both print 1.77 and 133.2 at p = 1, and I corrected the conclusion and record to these. The best fits and every recorded measured value are unchanged.

Not done, as before: the four extra seeds, Table 3 and Figure 4 were outside the scope of this answers run.
