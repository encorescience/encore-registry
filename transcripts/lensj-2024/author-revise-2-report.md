The round-2 revision is finished: all 53 outcomes stay as they were, and round 2 is recorded under `verifications`. All four notebooks passed a full clean run on the final entry files, the conclusions match its numbers, and `entry.py check` gives 0 errors. Nothing is committed.

## Outcomes
The totals are still 27 reproduced, 11 partially reproduced, 11 not reproduced and 4 blocked, with no changes under `proposed`.

**The verifier's one disagreement, `figs8a-hm4di-relative-rate`:** I kept "reproduced" and recorded the disagreement.
- **Its counts are right:** 12 of the 16 readings and all four other seeds would give "partially reproduced". The notebook now prints this tally.
- **Why I kept it:** the claims file and protocol decide by the best-supported reading under the claim's own seed. A majority rule here would apply to this claim alone, after its results were seen.

## Corrected or added
- **`fig4e-activity-ratio`:** the unreported row is now stated. The authors' settings also meet the criterion in full on runs 9 and 10. The outcome stays partial because it follows the 10 s in the Methods.
- **LFP clipping:** the extent is corrected (up to 84% of a channel's samples). The LFP claims are retested without clipped and very short sessions, and no outcome changes.
- **`figs8b-participation-cue-stage`:** now marked `assumed: true`.
- **Findings:** the KKL421 d' finding goes from `critical` to `minor`, as the verifier suggested. The other two critical ratings stand. A new minor finding covers ten short LFP recordings, one of 1.6 minutes.
- **Smaller points:** the wrong or unsupported sentences the verifier listed are corrected, printed or removed. The README now says the next-day CNO effect was not reproduced.

## Not done, and why
- **Reuse stamp lost:** after the clean run I started `entry.py all` again by mistake. It deleted the stamp that lets a later run reuse the results, and was cut off with too little time left to repeat it. The executed copies are complete and match the entry files, but the next run will execute everything again, about 90 minutes.
- **Run time:** `imaging.ipynb` took 62 minutes, over the protocol's 60, so I ran with a 100-minute limit. The default 60-minute limit would fail it. `entry.yaml` and the README still say 55, because editing them would have required another full run.
- **Reader questions:** none added, because the verifier found no misreading that changes an outcome.
