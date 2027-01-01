**Round 3 verification: doi:10.1016/j.neuroimage.2021.118565, ds003764 v1.0.5**

The claims file has 39 claims and the attempt record has 39 outcomes: 18 reproduced, 11 partially reproduced and 10 not reproduced. One outcome carries a `proposed` change, and I reviewed only that one. Cell numbers are 0-based indices in the current notebook.

| Claim | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| `fig4c-ii-correlation-grows` | reproduced (now partially reproduced) | Yes | – | In the reading used for the other two Figure 4C claims, r is higher for blocks 5-6 than for blocks 1-2 in both regions: L.STG 0.125→0.472, L.IFGtri 0.303→0.411 (cells 135, 138 and 139). The criterion asks for nothing more. |

## Checks

**1. The numbers derive from the data.**
- The fits come from this entry's own searchlight and ROI results (cell 126). Accuracy comes from the behaviour table (cell 133). No deposited fit or correlation is used.
- Blocks 1-2 and 5-6 are matched to the correct fit windows and accuracy columns in cells 138 and 139.
- I parsed the printed correlations of cell 135. All 48 readings match cell 138.
- My recount gives the same totals as cell 139: r grows in both regions in 34 of 48 readings, in L.STG in 47 and in L.IFGtri in 34.
- It also grows in both regions in all four readings with the deposited clusters, log RDM and Pearson's r, and in all 16 with whole AAL2 regions.
- I read the bootstrap code and found no error. I could not re-run it, because the participant-level values are not printed.

**2. The choice was not made to reach this result.**
- The reading was fixed in round 1 for `fig4c-ii-brain-behaviour`, because it meets that claim's criterion. It was then applied to `fig4c-rb-no-brain-behaviour`, where it goes against the paper. This proposal extends it to the third claim.
- The choice was not blind, since the growth values were already printed. It is also not fully independent, because that criterion favours readings with a high r in blocks 5-6.
- The result does not hang on this one reading. At the printed precision, 24 of the 48 readings meet the partial criterion of `fig4c-ii-brain-behaviour`, and r grows in both regions in 23 of them. The exception is 9 mm spheres, mean over spheres, raw RDM, same blocks, Pearson (L.IFGtri 0.404→0.377).
- With one RDM per region, and the other choices unchanged, r also grows in both regions. In L.IFGtri the growth is negligible (0.076→0.085).
- The deposited clusters were selected on these participants for the group-by-block interaction. The whole AAL2 regions were not, and they give growth in both regions in every reading.

**3. The criterion is applied as written.**
- It takes "the correlations of fig4c-ii-brain-behaviour" and asks only that r be higher for blocks 5-6 than for blocks 1-2 in both regions. It asks for no test and no steady rise.
- Its partial grade is for growth in one region, not for disagreement between readings. The current partial outcome therefore uses a rule that the criterion does not contain.
- The criterion does not say which reading to use when they disagree. Using the same one for all three linked claims is the most consistent choice, and `assumed: true` should stay.
- I found no misreading of the paper here. The paper says the correlations "increase over training blocks" and gives no test. Its own L.IFGtri values are 0.27, 0.62 and 0.44, as the criterion notes.

**Change from my earlier rounds.** I accepted partially reproduced in rounds 1 and 2, and in round 2 called it "a defensible, cautious choice". I also noted then that the shared reading would give reproduced. I now prefer reproduced, because the criterion gives no basis for the mixed rule.

## Limits to keep in the conclusion

- **The growth is not statistically established.** In the adopted reading the bootstrap 95% interval of the change is -0.11 to +0.75 in L.STG and -0.31 to +0.47 in L.IFGtri (cell 139). "Reproduced" means that the direction matches, not that an increase was shown.
- **L.IFGtri depends on the reading.** r falls there in 14 of 48 readings. One of them is the adopted reading with Spearman's in place of Pearson's r (0.368→0.314).

## Text to update if the change is accepted

- Cell 140, the Summary (cell 166), the README table and its note on the third round, and the record's `outcome` and `notes` still give the partial outcome.
- The record's third deviation says this claim is not judged on the shared reading. That would no longer be true.

## Not checked

The proposal cites the protocol ("Author, step 1.6") for adopting one reading as an assumption. `docs/protocol.md` was not among my materials, so I could not confirm the citation. My agreement rests on the criterion and the outputs, not on that step.
