I changed one outcome. The verifier's round-3 report reviewed only the proposal on **fig3efg-dee-reproduces-behavior** and agreed with it, so that claim now stands as **not reproduced** where it was partially reproduced. No proposals remain.

The record now counts 30 reproduced, 1 partially reproduced and 2 not reproduced.

- **Attempt record** (`attempts/teng-2026-01.yaml`):
  - The claim's outcome is `not_reproduced` and the `proposed` block is gone. It had no `blocked_by`.
  - Its notes now explain why the outcome is not partial: the criterion has no rule for a partial result, and the quantitative agreement fails (20 of 34 means, 58.8% against 80%) on the moments the paper's sentence names.
  - Round 3 is recorded under `verifications` with one result for this claim: it agreed, its outcome is `not_reproduced`, its reason is in its own words, and my response says what I changed.
- **Notebook:** the result cell (Cell 81) and the Summary table now say not reproduced, and the text about a pending proposal is gone.
- **Entry README:** the outcome table row now says "Not reproduced (deposited simulations)".
- **Run:** `python tools/entry.py all entries/teng-2026` passed with 0 errors. The notebook ran in 120 s.

Nothing is committed or pushed.
