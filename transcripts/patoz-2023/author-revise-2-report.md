The round-2 revision of `patoz-2023-01` is done. The verifier agreed with all 23 outcomes, so none changed (22 reproduced, 1 partially reproduced) and nothing is proposed for a third round. The notebook was re-run in full (82 s), and the entry's checks give 0 errors.

**Corrected**
- **Coefficient of variation (CV), both claims.** The notebook, README, record and the question for the authors now give the paper's full wording, "the average between their left and right values". They say it favours a CV per foot, while the paper's printed CVs are nearer to pooling the two feet. Pooling stays as the stated assumption.
- **"None of the six" temporal CVs per foot.** This is now limited to the main sample. With the 39 controls the paper probably used, two of the six differ per foot, which would also be a partial reproduction.
- **Smaller wording.**
  - The timed up and go difference is now 0.79.
  - An earlier toe-off brings the times "closer to" the paper's values, with the printed numbers given.
  - The README no longer states a run time.
- **Finding 1 (critical, verifier agreed).** It now says "most" of the study's other first walks are this long, and its cell prints their lengths.
- **Finding 7.** It now cites `demographics.html`, which explains the group and sex codes. That file also labels the height column as meters, which is wrong for the Ju study.

**Added outputs**
- **Force-curve tests (SPM).** Both were run over all 31 settings of the turn rule, and none crosses the threshold.
- **Symmetry indices.** The second way of computing them was run over the same settings. The asymmetry claims hold in all 31.
- **Cadence.** The difference is 1.81 to 1.90 over those settings.
- **Second Ga walk.** It now has a row in the table of CV counts.

**Record**
- Round 2 is entered for all 23 claims and for finding 1.
- I added to the round-1 reasons the two points the verifier said were missing.

**Not done, and why**
- I added no question for a reader, because the verifier found no misreading in the claims file that changes an outcome.
- Finding 1 gives no other versions, because 1.0.0 is the only one published.
- Nothing was committed or pushed.
