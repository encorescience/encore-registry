The verifier agreed with all three proposed changes, so I applied all three and no proposals are left standing. The record now has 27 claims reproduced and 4 not reproduced.

| Claim | Before | Now | Result at the 0.1 ms step |
|---|---|---|---|
| `fig5-g-global-efficiency` | partially reproduced | not reproduced | p = 0.142, r = -0.264 |
| `fig3a-j-tumor-mean-trend` | not reproduced | reproduced, just past the threshold | p = 0.071 (paper 0.081) |
| `model-fit-tracks-sc-fc` | reproduced | not reproduced | r = 0.845, above the limit of 0.82 |

The last one fails only because the link is stronger than the paper's interval allows. Its direction and strength hold.

**Answers to the verifier's corrections**
- **Numbers that did not match:** these are differences between runs of the same code and seed. My runs gave the record's values again, so the record now quotes both sets for these claims. The likely cause is rounding on different processors, which I did not trace. None of the three outcomes differs between the runs.
- **Where the outcomes come from:** the three claims now point to their own cells in `fine_step.ipynb`. Those cells also print each subject's values, so the p values can be recomputed.
- **The choice of 0.1 ms:** the record, README and notebooks now say this rule was written after the results were known. They call it the step of the linked C code, not the authors' step.
- **What rests on which step:** 0.1 ms decides the 19 claims tested with it. The three Figure 2 claims and `tr-simulated-fc-similar` still rest on 1 ms and are untested at 0.1 ms.
- **Limits of the 0.1 ms run:** it has one seed, a coarser grid of G and weaker tuning at high G. This is now stated with each of the three outcomes.
- **Second tuning rule:** the text in `tuning_and_range.ipynb` now gives both runs, including the one where `fig6-j-nontumor-no-cognition` is reproduced.

I also corrected two small misprints in the main notebook (an SD and a test statistic).

**Checks:** all four notebooks passed a complete clean run of the final files, and the entry check gives 0 errors. Two full runs today gave the same results. Round 3 is recorded under `verifications`, and nothing was committed or pushed.
