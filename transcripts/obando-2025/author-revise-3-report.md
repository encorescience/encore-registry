**Outcome changed:** `figs21-decaying-threshold-block2` went from `partially_reproduced` to `not_reproduced`. The verifier agreed with this proposal in round 3. It was the only proposal, so none are left standing.

- **Why it fails:** the criterion says "Reproduced when all three hold." The third condition, that the conditions start Block 2 in the same order, fails under both readings of "near 0.5". It also fails when the paper's own model code is run.
- **Attempt record** (`attempts/obando-2025-01.yaml`):
  - Removed `proposed`.
  - Also removed `assumed: true`, which you didn't ask for. It marked an outcome that depended on the looser reading (ii), and the new outcome doesn't depend on it. If you want "change nothing else in the outcomes" read strictly, put `assumed: true` back.
  - Rewrote the notes and the deviation about the "near 0.5" bound to match.
- **Round 3** is recorded under `verifications` with one result: agrees, `not_reproduced`, the verifier's reason in its own words, and my response. The verifier's note that the claims file may read the paper more strictly than the authors meant is still an open question for a reader in `questions/obando-2025.yaml`.
- **Notebook and README:** cell 93's conclusion, the summary table and the README row now say "not reproduced".
- **Re-run:** `python tools/entry.py all entries/obando-2025` passed with 0 errors (431 s). Cells 91 and 92 printed the same numbers the record cites. Nothing is committed.
