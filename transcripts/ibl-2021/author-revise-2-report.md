I worked through every point in the round-2 report. The entry was re-run from scratch with `python tools/entry.py all entries/ibl-2021`: 0 errors, the notebook passed in 56 min, and the record validates against the schema. I did not commit anything.

**Outcomes**
- No outcome changed, as round 2 requires.
- **fig2s2-variability-decreases:** stays partially reproduced, and a change to **reproduced** is now recorded under `proposed`. The verifier was right: the criterion also names days 14 and 39, and reading 2 at those days puts all four values within tolerance. The mean rises from 80.83 to 85.41 and the s.d. falls from 17.30 to 10.74. The match is fragile: only 12 mice remain at day 39, and the day-14 s.d. clears its lower bound by 0.11. The notebook conclusion, notes, measured values, summary and README now say this. A third verification round needs to settle it; the tool that checks for proposals returns `true`.
- **fig3s1bc:** the line saying the verifier would give not reproduced is removed. The round-2 verifier accepts partially reproduced.

**Corrected or added**
- **fig2bc narrowing sentence:** the notebook and the record now give the actual widths (11.4, then 11.7; 11.3 over all later days), so they no longer contradict each other.
- **Run times:** the loading cell now prints how long it took (13.8 min in this run). The README, the loading cell's text, the fig3s3 deviation and `entry.yaml` now give the ranges from the verifier's run and mine: loading 14 to 21 min, the two classifiers 13 to 19 min, the whole notebook 51 to 57 min.
- **Finding 1 (duplicate session):** the cell now prints each neighbouring session's contrasts. CSHL_013's five are all 50% and 100% only, which backs the statement. The severity stays `critical`, as the verifier agreed. It has no `versions` or `fixed_in` because the pinned version is the newest one published, so no later version could be checked.
- **Finding 3:** the statement now says where the counts 113 and 79 are printed.
- **Finding 9 (missing stimulus onset times):** it has its own cell, `finding-stimon-missing`, which prints the by-lab figures. The statement now gives that cell's count, 243,636 of 4,162,616 trials for the paper's 176 mice, plus the whole-dataset total.
- **Mice with a late recomputed P1:** five mice, plus two that start on the dataset's first date, are now shown as variants in the four training-time claims. Leaving them out changes no outcome; for example, the lab test gives p = 0.088 and 0.118.
- **Date gaps:** 17 mice have gaps of 10 to 19 days before P1. Whether sessions are missing there cannot be told from the files, so this is now in the notes as a limitation.
- **Lost filtered values in fig2bc:** the notebook now shows why 12 early threshold values disappear under the code's filter. A missing value on a neighbouring day spreads through the filter.
- **Rolling-median variant:** it now also drops days without a fit. Some numbers in the variants changed, but no outcome did.
- **Round-2 record:** all 39 claims and the review of finding 1 are recorded under `verifications`, with each response.

**Not done**
- No question was added to `questions/ibl-2021.yaml`, because the verifier reported no place where the claims file misreads the paper.
- Whether training days really line up with the paper's 50:50 days still rests on the claims file's answer. The verifier notes this touches only variants or fig2bc, which fails under every reading, so it is left as it is.
