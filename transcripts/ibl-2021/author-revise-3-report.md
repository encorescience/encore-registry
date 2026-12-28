I changed one outcome, and no proposals are still open.

**Outcome changed**
- `fig2s2-variability-decreases`: from partially reproduced to reproduced. The round-3 verifier agreed with the proposal, so I removed `proposed` from the claim. On reading 2 at days 14 and 39, the mean rises from 80.83% to 85.41% and the s.d. falls from 17.30% to 10.74%. All four values are within tolerance. The match is fragile: only 12 mice remain at day 39, and the day-14 s.d. clears its lower bound by just 0.11. The record, the notebook and the README all say so.

**Proposals still open**
- None. This was the only proposal, and the verifier reviewed no other claim.

**What I updated**
- **Attempt record** (`attempts/ibl-2021-02.yaml`): the outcome and its notes, plus a round-3 entry under `verifications` with the verifier's agreement, its outcome, its reason and my response.
- **Notebook**: the claim's result cell (cell 44) and its row in the Summary (cell 153).
- **README**: the claim's row in the outcome table.
- **Unchanged**: no other outcome, and the README and Summary keep the sentence about failures to reproduce, since other claims are still partially or not reproduced.

**Run**
- `python tools/entry.py all entries/ibl-2021` finished with 0 errors, and the notebook passed in 2534 s (about 42 min).
- The executed output for this claim gives the same numbers as the record.
- Nothing is committed, as instructed.
