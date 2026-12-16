I worked through every point in the round-1 report and re-ran the entry: it passes `tools/entry.py all` (1730 s) and `check` shows 0 errors. Two outcomes changed, so the totals are now 20 reproduced, 1 partially reproduced, 13 not reproduced and 0 blocked. Nothing is committed.

**Outcome changes**
- **mwm-learning-within-group: partially reproduced → reproduced, marked as assumed.** Route efficiency now measures from one fixed drop position per day, because the Methods say the start position was "kept constant during the day". I estimate that position as the median first tracked point of the day's trials.
  - This reading matches the table's values best (r = 0.9994). With it, the trial-level p-values (0.214, 0.045, 0.033) and the Fig. 7A correlations (0.936, -0.036) equal the paper's.
  - The outcome sits right at the threshold: the WT ANOVA gives p = 0.049. With each trial's first tracked point it is 0.054, with a drop point at the compass position on the pool wall 0.022, and with the table's values 0.043.
- **fig5a-learning-so: reproduced → not reproduced.** Checking the daylight-saving point (problem 9) turned up a bigger error in my round-1 code.
  - The scoring files' clock does not switch to summer time. Reading them as local time put the last four hours of the four baselines recorded over 2016-03-27 an hour off the EEG. In those hours the sleep/wake contrast was inverted, with delta contrast between -0.28 and 0.11.
  - Read as plain wall time, all four line up (1.55 to 1.79). gk-3977 skips 02:00 to 03:00, so that hour of its EEG is simply unscored.
  - After the fix, the readings that passed in round 1 give a KO p of about 0.17 to 0.23, and no reading meets the criterion.

**Added or corrected**
- **SO detection gap (problem 3) is explained.** The linked SODetection.m reads its percentile thresholds from histograms whose bin edges are written in volts. Run that way on EEG2, it reproduces the table's SO counts (r = 1.000).
  - I also added the fixed -80/120 µV variant the claims file lists, and printed each recording's thresholds next to -80/120 µV.
  - Under the claims file these are variants, so fig5ab stays not reproduced. The code's version would reproduce fig5ab, fig5a and the spindle claims.
- **Strategy script (problem 6).** I ported the deposited script with platform N. It matches the table's points in only 66.7% of trials and never assigns direct swimming, so it is not what produced the table. Its seven-class shares are shown only as a variant under fig3c.
- **"Could not check" items now have outputs.** There is a sorted per-recording clock listing (the lowest delta contrast is gk-1682 baseline, 0.08) and a list of the 48 trials that differ from the table by more than 2 points. A new cell also confirms the phac-python filter padding (`padtype='constant', method='pad'`) against its source.
- **Questions for a reader** in `questions/sippel-2020.yaml`:
  - whether the water maze tests should allow trials as units (problem 1);
  - whether the code's spindle detection, which uses 200 samples where the Methods say 200 ms, should be a reading (problem 2).
- **Record.** Findings 2, 4, 5 and 6 are updated, the round is recorded under `verifications`, and all conclusions, the summary and the README match the new numbers.
- **Data access.** The EBRAINS endpoint for v1 returned 504 for the whole session. The helper now tries it first, then falls back to the storage bucket that the v1 record names. That bucket holds the same 630 files and 17.31 GB, and the notebook prints which source it read.

**Not done**
- **Arousal-index claims (problem 4).** I kept these as not reproduced. The verifier said the criterion gives that outcome, and the claims file fixes the reading.
- **No question for problems 3 and 4.** They concern method details the paper leaves open, not a misreading by the claims file, so I added no reader question.
- **Strategy points still come from the table**, because the port does not reproduce them.
