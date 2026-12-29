The round-1 revision is done: two outcomes changed, both to what the verifier gave, and the other 19 stand. The entry's checks pass with 0 errors. However, `entry.py all` did not complete in one go (see "Not done").

The attempt now has 9 claims reproduced, 8 partially reproduced, 3 not reproduced and 1 blocked.

## Outcomes that changed
| Claim | Before | Now | Why |
|---|---|---|---|
| `fig5-fewer-nonlinear-older` | partially reproduced | **not reproduced** | 5 of 10 comparisons have p < 0.05, and 6 are needed. Over the five seeds the count is 5, 6, 7, 5 and 6. |
| `fig6-lower-bmi-nonlinear` | reproduced | **partially reproduced** | With LAM, p = 0.073; it ranges from 0.0014 to 0.079 over the seeds. |

Both are marked as depending on the random seed, and so are `fig7-det-age` (still reproduced, but fragile) and `fig7-lam-age` (still partial).

## What I corrected or added
- **Wavelet:** the verifier was right. Keylock (2010) specifies the 32-tap filter, so it is now the main run over five seeds. Changing the wavelet reclassifies about as many series as changing the seed, so the difference seen in round 1 is no larger than random variation.
- **Irregular rhythms:** 0505 and 0686, both 70+, have clearly irregular ECGs that the paper would probably have excluded. I kept the selection rule as fixed and show every claim without them. Only `fig7-det-age` changes, to partially reproduced.
- **Other subject selections:** Figures 5–7 are now also run under the segment-rule variants and without the duplicated recordings.
- **LAM along the other axis:** this changes no outcome on Figures 3–4 or Table 2.
- **False positives with DET:** plain IAAFT calls 59.5% of the simulated linear series nonlinear, against 58.0% with the wavelet method. The wavelet step is therefore not the cause.
- **Wording:** I corrected what the notebook said about reference 14 and the distance norm.
- **Second notebook:** `surrogate_variants.ipynb` holds the slow 3 Hz and PWIAAFT runs, which decide no outcome.

## Question for a reader
The claims file sets the Theiler window to 1, but the authors' earlier study used the delay. That would change three outcomes: `fig4-det-few-differences`, `table2-sex-main-effect` and `fig6-lower-bmi-nonlinear`. I kept 1, as the criterion requires, and added the question to `questions/calderon-juarez-2023.yaml`.

## Not done
- **Single `entry.py all` run:** it hit a one-hour shell limit I had failed to raise. The main notebook had finished (48 min). I then ran the second with the tool's own command in the same clean environment (29 min). Both ran from the current files without errors, but there is no clean-run stamp, so the next `run` will execute everything again. A full repeat would have passed the 23:01 cutoff.
- **16-tap wavelet:** run with two seeds instead of five, to save time.
- **3 Hz surrogates:** still stop at 100 iterations; this is disclosed in the second notebook.
- **Original software:** I could not compare against the CRP Toolbox or Keylock's code, because neither is available here.
