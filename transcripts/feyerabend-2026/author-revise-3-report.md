The verifier agreed with both proposed changes in round 3, so two outcomes changed and no proposals remain.

**Outcomes changed:**
- **`table1-exc-rin-rheobase`** went from partially reproduced to not reproduced (still marked as assumed). The median rheobase of V1 excitatory cells is 30 pA, outside the expected 25 ± 2.5, and the criterion has no rule for partial results. The notes now give the verifier's point that the paper's own per-cell values give 25 under the same labels. So the gap comes from the computed rheobase and the 2 unlinked cells, not from the labels.
- **`fig4b-exc-length-rin`** went from partially reproduced to not reproduced (still marked as assumed). Kendall's tau is -0.614 with one input-resistance reading and -0.591 with the other, both outside -0.715 ± 0.0715 under every reading. As the verifier suggested, the notes now say that the 19 cells include the A19W cell. It has no apical dendrite and the paper's 23 cells exclude it. It is kept because the criterion's reading takes all reconstructed excitatory cells.

**Label dependency:** both outcomes still depend on which of the paper's two label sheets is used. With the "Table 1" labels both claims would be reproduced. The record, the notebook and the README say this.

**What was updated:**
- **Attempt record:** both outcomes changed, their `proposed` blocks removed and their notes rewritten. Round 3 is added under `verifications` with both results (agrees: true, not_reproduced, the verifier's reasons and my responses).
- **Notebook:** the two result cells and the summary table.
- **Entry README:** the outcome table.

`python tools/entry.py all entries/feyerabend-2026` passed with 0 errors and the notebook ran in 402 s. The executed outputs still show the numbers quoted above. Nothing is committed.
