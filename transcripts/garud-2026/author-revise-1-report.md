I've answered every point in the round-1 report and re-run the entry: `python tools/entry.py all entries/garud-2026` passes (536 s, peak memory 0.52 GB). `entry.py check` reports 0 errors and the attempt record validates against its schema. The numbers were identical across the two full runs, and the conclusions, summary, README and record now match the new outputs.

**Outcomes**
- **fig4d-dip-deepens-with-training:** changed from not reproduced (resting on an assumption) to **partially reproduced**, with `assumed` removed. The verifier was right. The criterion takes the tonic measure "with its readings" and counts a result "under one reading", as I already did for fig4c. 8 of 16 readings give a negative slope at p < 0.05 with r out of tolerance, and none reaches p < 0.001. `measured` is now -0.145, the pooled r of the first reading in the criterion's order that meets this.
- All other outcomes are unchanged, and the verifier agreed with them. For the 12 Krausz claims it gave the block reason as "other" where I have `not_runnable`. I kept `not_runnable`, since it is the reason the protocol gives for a public outside file that can't be fetched in the run, and recorded the difference.

**Outputs added for the verifier's requests**
- **Light-off samples:** counted. Two sessions end with about 23 s near 0, and five have 1 to 118 isolated samples. Leaving them out of the dF/F changes nothing material in fig4b or fig4d.
- **fig4b, how much of the dip comes from normalisation:** most of it. Inside the trial windows the mean dF/F is 0.020, and the rest of a long session averages -0.0043. The long-ITI measure (-0.0045) does not differ from that (paired p = 0.30). The long-ITI trace is near zero 3 to 10 s after reward and falls to about -0.005 by 50 s. The conclusion and notes now say so.
- **The 60 sessions that don't peak at the cue or reward:** listed with their response curves. 53 peak at +8 s, the second before the reward, 57 respond positively at the cue, and their residuals are normal. They are consistent with the aligned clock.
- **dLight-ramp2-F4:** the session dates are now printed. Day20 and Day22 are both dated 2024-09-16; in the other mice Day22 is 2024-09-18. Ranking sessions by start time gives the day order in every mouse.
- **fig4d variants** (shown in the notebook; they don't decide the outcome):

  | Variant | p < 0.05 | p < 0.001 |
  |---|---|---|
  | dLight-ramp2 mice alone | 16 of 16 | 10 (4 also with r in tolerance) |
  | Light-off samples excluded | 8 of 16 | none |
  | Session number by start time or calendar day | 8 of 16 | none |
  | Without ramp2-F4 | 6 of 16 | none |
  | Trial-level model | 10 of 16 | 2 (r about -0.05) |

- **Non-converging fits:** the helper now retries them with other optimisers. The FP-only side fit converges with lbfgs (p = 0.81). All 16 fits behind the outcome converged with the default, as before.

**Record and questions**
- Round 1 is recorded under `verifications` for all 18 claims, with the verifier's reasons from its report and my replies.
- The shared-start-time finding now gives the cohort's dates. The `methods_unavailable` finding now also asks the paper's authors whether the Fig. 4D model was fitted per session or per trial, and on all 18 mice.
- New `questions/garud-2026.yaml` asks a reader whether the claims file's "baseline = dF/F of zero" is what the paper means, since that zero is the session mean.

**Not done**
- I added no question about the "alternating across days" wording. That wording is the paper's own, and the claim repeats it faithfully. The mismatch with the data (blocks of 8 sessions, not day-by-day alternation) is already recorded as a finding about the paper.
- I didn't change any claim statement, expected value or criterion.
- I didn't build a handover package, because round 2 reviews the full executed notebook in `executed/garud-2026/`.
- Nothing is committed.
