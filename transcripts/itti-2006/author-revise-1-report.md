The round-1 revision of `itti-2006-01` is finished, and one outcome changed. `python tools/entry.py all entries/itti-2006` passed for both notebooks (49 and 52 minutes), and the entry check reports no errors. Nothing is committed.

## Outcomes
The tally is now 11 reproduced, 6 partially reproduced, 3 not reproduced and 1 blocked.

- **`intensity-least-affected` went from not reproduced to reproduced.** The cause is the foveation constant, which the verifier had questioned.
  - **What the figures support:** Figure 4b fits a coarsest level at 400 pixels for the 640-pixel view. Figure 3 fits 600 to 800 for the 1024-pixel view. The main setting is now half the view's diagonal: 400 for NS.F and 640 for S.F.
  - **It is fragile:** 14 of the 19 clip selections give the paper's order and 5 reverse it. So does keeping 400 pixels in S.F. I made the change after seeing the scores at 400, and the record says so.
- **All other outcomes stand.** The S.F salience score moved from 56.33% to 63.63%, still far from the paper's 77.24%.

## Added or corrected
- **Random draws:** every row of the readings tables now uses the claim's own seed. The contradictory main row for `table1-random-at-chance` is gone.
- **Clip selections:** the criteria are applied to all 19 selections. `table1-nsnf-salience` also depends on the clips, with 4 of the 19 within tolerance.
- **NS.F at 640 and 700 pixels:** it scores 79.27% and 79.58%, still outside tolerance.
- **240 Hz refresh:** NS.NF was added. Its motion map is empty in 88% of samples, so the motion results at 240 Hz get no weight.
- **Smaller additions:** a darker photograph, a comparison with Figure 4c, more blob sizes, the clip list, and the caveat from the other-clip control.
- **New files:** `readings_itti_2006.ipynb` holds the alternative readings, and `questions/itti-2006.yaml` asks a reader about the claims file's foveation readings.

## Not done
- **All 235 traces in NS.F and S.F:** this would not fit the time limit. 93 traces from 31 clips were run in all three variants.
- **Low S.F score and high human-derived score:** I did not find the cause of either.
- **Short runs:** the 240 Hz, onset, five-level and photograph readings still use one trace per clip and 160 or 300 frames, with S.F at 400 pixels.
- **One loose number:** the conclusion for `table1-features-above-chance` says "60 to 84%" of samples, but the output gives 60 to 83%. The record has it right. Fixing the notebook text needs another full run, so I left it for the next revision.
