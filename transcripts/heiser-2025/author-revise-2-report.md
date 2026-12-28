The round-2 revision is done. No outcome changed and nothing is proposed for a third round, because the verifier agreed with all 45 outcomes and with the five assumptions. I re-ran `python tools/entry.py all entries/heiser-2025`: it passed in about 45 minutes with 0 check errors. Every number the conclusions and the record cite is the same as before, and the record still matches the schema after my edits.

**Corrections from the report**
- **figs5b-noncoding-synchronous-pairs:** cell 63 and the notes now give "p >= 0.265", where they said 0.27.
- **fig3de-decoder-early-loss:** cell 49 and the notes now say that leaving out the artefact ROIs "moves the p-values by at most 0.0003 and changes no conclusion". They used to say the p-values were unchanged.
- **Cell 0 table:** the firing-rate part of fig1g is now "not tested (no CASCADE output in the files, CASCADE not run)", matching the record.
- **README:** fig3de-decoder-early-loss, fig3de-decoder-recovery-late and figs5b-noncoding-synchronous-pairs are now marked "rests on the post-hoc test", like the notebook summary.
- **Round-1 reasons:** round-1 problems 1 (the lost sessions) and 7 (the statistical simplifications) are now stated in the verifier's words. Problem 1 is under fig3a-outcome-groups and problem 7 under figs2-no-licking-speed-change. I also added problem 6 under fig3a-outcome-groups, since its response cited it.
- **Liberal test:** the deviations of fig5e-spatial-synchrony-decline and fig3de-decoder-recovery-late now say that the test behind reading (b) has no correction for violated sphericity. Its error term is dominated by the 11 Sham mice, so its p-values are far smaller than the paired tests' and the paper's. Each deviation gives those values.

**Round 2 in the record:** I added it under `verifications`, with one result for each of the 45 claims (all `agrees: true`), each with the verifier's reason and my response. No finding is rated `critical`, so the round has no `findings` list. The `reviewed` field notes that the verifier would not raise finding-short-position or finding-zone-width to critical.

**Not done**
- **CASCADE:** I did not run it, so fig1g-performance-neural-correlations stays partially reproduced. This last revision only corrects text and adds outputs the verifier asked for. The record leaves it for a later attempt.
- **New questions for a reader:** none were needed. The verifier reported no new misreading of the paper, and its point about the claims header's zone widths is already in `questions/heiser-2025.yaml`.
- **Open points with the authors:** the verifier's remaining points (the reading (b) dependence, the fig5g readings, and the place cells behind fig5d) are already recorded in the notes and in the record's questions for the authors. I made no change to them.

Nothing is committed.
