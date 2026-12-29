Round 3 for `heller-2024-01` is applied. The run from a clean environment passed (432 s), and the entry check reports 0 errors. Nothing is committed.

**Outcome changed (1)**
- `fig3c-a1-distractor-smaller-than-target` goes from partially reproduced to **not reproduced**, because the verifier agreed with the proposal. The gain is smaller for distractor pairs, as in the paper. With z-scored responses, the adopted assumption, the test gives p = 0.0539, so p < 0.05 fails. The criterion defines no partial outcome.
- `proposed` is removed, and the outcome stays marked `assumed` and `seed_sensitive`.

**Proposals still standing:** none. This was the only one.

The totals are now 18 reproduced, 2 partially reproduced, 10 not reproduced and 1 blocked.

**Text updated to match**
- **Notebook conclusion and attempt notes:**
  - They now call the failure very narrow and inconclusive, not evidence against the paper. 0.0539 is the next value the exact test can give above 0.0483, which rounds to the paper's 0.048.
  - They now give the variant the verifier found missing. With hit and correct reject trials only, p = 0.0013 z-scored and 0.0093 with spike counts, so the claim's criterion is met there.
  - They show that the authors' own settings do not pass reliably either. Spike counts with the catch uncorrected for pupil have a median p of 0.0539 over five seeds, and the authors' cached results give 0.0665.
- **Deviations:** the one explaining the partial outcome is replaced by one on the choice of trials.
- **Notebook summary and entry README:** the outcome, the totals in the summary and the remarks on this claim are updated.
- **`verifications`:** round 3 is recorded with one result, holding the verifier's agreement, outcome and reason, and my response.
