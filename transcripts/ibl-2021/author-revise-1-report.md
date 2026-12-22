I've answered all ten of the verifier's points and changed six outcomes. The entry passes `check`, and a clean run of `python tools/entry.py all entries/ibl-2021` passed in 2408 s (about 40 minutes). Its outputs match my development run exactly, and every conclusion matches the new numbers. Nothing is committed.

**Outcomes changed** (round 1, so changes were allowed):

| Claim | Was | Now | Why |
|---|---|---|---|
| fig3s3-other-classifiers | blocked, too large | reproduced | Logistic Regression and Random Forest now run in about 12 min (four processes, a faster leave-one-out, fewer subsamples). Neither is above chance under any of the five seeds. |
| early-sessions-predict-slow-learners | not reproduced | blocked, methods underspecified | As the verifier read the criterion: one reading gives 0.524 (in tolerance), the others 0.190 to 0.429. |
| fig2g-days-differ-across-labs | partially | not reproduced | p is now 0.0501, so the labs don't differ even at 0.05. |
| fig2bc-threshold-bias-iqr | partially | not reproduced | Under the code's own median filter, at most 4 of 8 bounds match and the threshold range does not narrow. |
| fig3s2a-trial-duration | partially | not reproduced | Median 419 ms (out of tolerance) and lab test p = 0.08. |
| fig2s2-variability-decreases | reproduced | partially reproduced | With the code's day count and filter, the s.d. values fall below tolerance under every reading. |

The new totals are 18 reproduced, 12 partially reproduced, 8 not reproduced and 1 blocked.

**Corrected or added**
- **Paper's mouse selection (point 1):** the two mice outside project ibl_neuropixel_brainwide_01 (SWC_029, SWC_030) are now left out, leaving 176. The notebook prints that the cutoff date and the excluded session don't affect this dataset.
- **Duplicated session (point 9):** it belongs to CSHL_015. It is a full-task session with all contrasts, and CSHL_015 was on that task that week while CSHL_013 was at stage 1. Only the CSHL_013 copy is left out now, and finding 1 says so; it stays rated critical for round 2.
- **Figure 2 method (points 4 and 6):** I read the paper's code at the cited commit. Figure 2 now uses its scipy `medfilt` and its training-day count; the pandas rolling median and recounted days are shown as variants. fig2-abs-bias stays reproduced, but now only under the unfiltered reading the criterion allows; with the code's filter the mean absolute bias is 8.40, out of tolerance.
- **fig3s1bc (point 3):** the 50:50 block is now included, as the code does it. p = 0.034, and 0.024 without it, so that choice doesn't change the outcome.
- **fig3s5 variants (point 5):** all session variants the criterion names now run. Each gives three or four of the seven p values below 0.05, so it stays not reproduced.
- **fig5s1b (point 7):** the per-task contrast filter is shown as a variant; it changes nothing. **S1 drop-outs (point 8):** the two mice are named (CSH_ZAD_011 and SWC_014, which have only full-task sessions on their S1 days).
- **Outputs the verifier asked for:**
  - per-mouse proficiency dates;
  - date gaps before proficiency (17 of 82 mice have a gap over 7 days);
  - mice whose recomputed proficiency falls after their first full-task session (5 complete-history mice, 28 in all);
  - missing stimulus-onset times by lab.
- **New finding 9 (minor):** stimulus-onset times are missing on 6% of trials, unevenly by lab. Within the proficiency sessions, Lab 4 lacks them on 14.9% of trials with a response.
- **Record:** round 1 is under `verifications`, with the verifier's reasons quoted and my response for each claim. Notes, measured values, deviations, the README (outcomes, and runtime now about 45 minutes) and the notebook summary are updated.

**Disagreement kept**
- **fig3s1bc:** I kept partially reproduced; the verifier would give not reproduced. The bias-shift half holds (p = 0.14), so the claim holds in part.

**Not done**
- **No reader questions:** the verifier reported no place where the claims file misreads the paper.
- **Fewer classifier subsamples:** fig3s3 draws 1000 and 100 subsamples under its seed, not the code's 2000, to stay within the time limit. This is recorded as a deviation.
- **50:50 days:** that the basic-task days are the paper's 50:50 days still rests on the claims file's answer; the files can't confirm it.
- **Trial-duration mean:** the mean over mice is 468.6 ms, matching the paper's "468", but the paper's text and code both say median. I noted it and did not raise a question.
