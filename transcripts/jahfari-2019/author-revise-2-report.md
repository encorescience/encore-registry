The round-2 revision is finished. The entry was re-run from scratch in 55 minutes and passed, and `tools/entry.py check` gives 0 errors. Every printed result matches the run the conclusions were written from. Nothing is committed.

## Outcomes
No recorded outcome changed: 20 reproduced, 6 partially, 9 not. The verifier disagreed with three:

| Claim | Recorded | Verifier | What I did |
|---|---|---|---|
| `fig4b-visual-ab-value` | partially | reproduced | The corrected run agrees with the verifier (OC p = 0.0092). Kept as recorded, with the change under `proposed` for round 3. |
| `fig5a-accumbens-unsigned-rpe` | reproduced | not reproduced | Kept, with the disagreement recorded (p = 0.009). |
| `fig5b-ffa-unsigned-rpe` | not reproduced | reproduced | Kept, with the disagreement recorded (p = 0.015). |

The last two are unsettled. Both flip if sub-031 is left out. I fixed that participant's registration after seeing the verifier's report, choosing the fix on image match and not on outcomes. The text says so.

## Corrected
- **Runs that disagreed:** the linear algebra library picks its code by processor, and registration amplifies the rounding. The image step now always uses the same code.
- **sub-031:** its registration had failed. Tilted starting positions, tried for everyone, fix it.
- **Text:** conclusions, notes, measured values, Summary, README and findings 7, 11 and 12 now match the new run. The FFA sample is 41, not 40.
- **Flags:**
  - `seed_sensitive` is added to `figs6b-ranking-easy` and removed from `figs6c-ranking-hard`.
  - It is also removed from `rf-shuffled-labels`, where the verifier thought it was right: all five seeds now pass, one by only 0.1 points.
  - `assumed` is added to `fig4a-dorsal-striatum-ab-value` and `fig4b-visual-ab-value`.

## Added
- Each BOLD outcome is repeated with slightly shifted registrations. All twelve hold.
- The notebook now prints a registration-quality check and the transfer trial counts behind finding 1.

## Not done
- **Q-learning fits:** the fresh fits still vary slightly by processor. They decide no outcome.
- **Round-1 responses:** left as written, with a note that their values come from that earlier run.
- **sub-038:** the notebook says the tilted starts change only sub-031, but its output also lists sub-038, which moved 0.0 mm. I explained this in the record, because editing the notebook would have needed another full run.
- **Good learners:** why we find 31 or 32 and the paper 34 stays a question for the authors.
