I've worked through the round-2 report. No outcome changed, and I did not propose any outcome change for a third round. The entry was re-run with `python tools/entry.py all entries/garud-2026` and passes (0 errors, 5.6 min, 0.51 GB). The conclusions, summary, README, record notes and findings now match the new numbers.

**Outcomes:** they stay as the verifier agreed: 3 reproduced, 2 partially reproduced (fig4b, fig4d), 12 blocked as not_runnable and 1 blocked as methods_underspecified. Round 2 is recorded under `verifications`, with the verifier's reasons in its words and my reply for each claim. The two critical findings are recorded under the round's `findings`. The verifier agreed with both, so both stay critical.

**Outputs added, as the report asked:**
- **ttl1:** it rises once in every one of the 358 sessions, between −0.015 and 0.294 s on the behaviour clock.
- **Clock rates:** the photometry clock and the event clock differ by up to 0.159% (median 0.039%). Over a session that adds up to 5.14 s. The record's finding had said "about 4 s", which was wrong, and I corrected it to 5.1 s.
- **FP time base:** a printed count now shows that 80 FP files store the correct 130 Hz.
- **Codes 1 and 3:** a per-session count shows 37 code-3 events in dLight-ramp2-F4 Day18 and 1 code-1 event in dLight-ramp2-M2 Day22.
- **fig4b, a test that is not circular:** I compared the late part of the long ITI with the early part of the same trials (3 s after reward to the midpoint), with no overlapping bins. The late part is lower in 18 of 18 mice under all 8 readings, by 0.0022 to 0.0046 (p from 1.0e-08 to 6.3e-07). The early part is itself below zero in all 18 mice. The new helper function for this is `early_late` in `floeder.py`.

**Text corrected:**
- **fig4b:** I removed "largely set by the normalisation" from the notebook's conclusion, the summary, the README and the notes. They now say that the session-mean zero sets the level, that the comparison with the rest of the session was partly circular, and that the signal also falls within the ITI. The reader question in `questions/garud-2026.yaml` now includes the early-ITI comparison.
- **Summary, on the trial-level model:** it now says that model comes closer to the paper on p only. Its r is further from −0.29 than the per-session r.
- **1000-fold time base:** the summary and README now say it affects 64 of the 144 FP files, not all of them.
- **README:** the ttl1 wording now matches the printed output.
- **Round-1 response:** "the other 7" is now "the 7 that peak elsewhere".
- **Sessions with no bin:** the notes now say 5 sessions have none under readings aaa and baa, not aaa alone.
- **Finding 2:** it now says "identical 470 nm photometry" and "off by one through Day8".

**Not done:**
- I did not propose a change for fig4b. The early-ITI comparison supports the long-ITI dip, but the criterion as written compares with zero, so the outcome stands until a reader answers the baseline question.
- The verifier's open points on fig4d stay as questions for the paper's authors in the existing findings. They are why the trend comes only from the dLight-ramp2 mice, and the confound between session number and condition blocks. Settling them needs the authors' method, not a new analysis.
- Nothing was committed, as instructed.
