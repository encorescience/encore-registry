The round-2 revision is finished. No outcome changed and none is proposed, because the verifier agreed with all 20. `python tools/entry.py all entries/hartoyo-2020` passed with 0 errors, and the three notebooks took 37, 22 and 37 minutes. The conclusions match the new numbers. Nothing is committed.

**Outputs added**
- **`fig4-no-response` with the authors' penalty:** I ran a second draw of 100 fits per subject. The first draw reproduces the claim (Gamma_e -0.014, limit 0.023) and the second does not (-0.054, limit 0.026). The text now says six outcomes change with that penalty, plus this one in one of two draws. It said seven before.
- **`figd-optimal-lambda`:** the ten subjects previously assumed to be above the limit now have 1000 seeds too, and all stay above it. The median error at lambda 0.5 is still 0.002293, against a limit of 0.002262. In 9.8% of resamples 0.5 would pass, and the text says this is likely an underestimate.
- **Zeros at the end of runs:** two of the runs used, S097R02 and S109R01, have zeros before 60 s. Leaving out the last analysis window changes D_JS by at most 0.003. This replaces the unsupported sentence in finding 1.
- **Subject 89:** the physical range is now printed, and finding 2 gives it in the right unit.

**Text corrected**
- **Ref 33 swarm:** nine outcomes wrongly said this variant was run; they now say it was not. Its size (40 fits per subject, 4 kept) is stated where it was run.
- **`figb-slopes`:** "partial only because of the labels" now applies to the claim's own seed only.
- **`fig2-good-fits`:** the notes no longer say the good-fit part holds.
- **`fig5-pei-most-sensitive`:** seed +1000 is now said to use its second-lowest-cost fit.
- **`gamma-i-identifiable-eyes-open`:** the notes now say the criterion as written would be met with the 2020 swarm. An explanation that no output tested is removed.
- **README, seed wording and run times:** these are corrected. The README gives rounded run times, slightly above what this faster machine took.

**Record**
- Round 2 is under `verifications`, with a result and response for each claim.
- It has no `findings` entry, because no finding is rated critical.
- The open question to a reader about the exchanged gamma and Gamma labels now also gives the result for the other seeds.

**Not done**
- The ref 33 swarm was not run for the nine claims that lacked it. The record now says so.
- The penalty variant for the 82 subjects still has only two draws of 100 fits, so its effect on `fig4-no-response` stays unsettled.
