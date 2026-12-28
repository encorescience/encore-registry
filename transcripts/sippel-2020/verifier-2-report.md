**Verifier report, round 2: sippel-2020-01**

The claims file has 34 claims and the attempt record has 34 outcomes. I count 20 reproduced, 2 partially reproduced, 12 not reproduced and 0 blocked. Compared with round 1, mwm-learning-within-group went from partial to reproduced, and fig5a-learning-so went from reproduced to not reproduced. Cell indices below refer to the re-executed notebook, which is numbered differently from round 1.

**1. Outcomes and assumptions**

I agree with all 34 stated outcomes.

Five outcomes are marked `assumed: true`. The record states each assumption, and I find each one reasonable:

- **mwm-learning-within-group: reproduced, assuming the drop position.** The drop position is taken as the median first tracked point of each day's trials.
  - The Methods support this. They say the start "was kept constant during the day" (paper line 63).
  - It matches the table's route efficiency best: r = 0.9994, largest difference 6.17, against 7.95 for each trial's first tracked point (cell 11).
  - The result is at the threshold: WT p = 0.049 after Greenhouse-Geisser (cell 37). The table's route efficiency gives 0.043 and the wall reading 0.022. Only the first-tracked-point reading fails, at 0.054.
  - The wall reading is a weak support. It gives route efficiencies above 100% (107.8 and 100.3, cell 11).
  - The criterion's p < 0.05 is looser than the paper's p < 0.001. That is the claims file's choice, not a misreading.
- **fig4e, arousal-index-learning, fig5e, fig5f, fig5g: the claims file's reading of an arousal.** This is reasonable and stated. No definition reproduces the table (r ≤ 0.84, cell 9). As in round 1, I would also accept blocked for these.
- **fig5d-learning-pac-unchanged: assuming EEG2.** Reasonable. EEG2 with the length-weighted mean reproduces the table's MI at r = 1.000 (cell 26). EEG1 shows a KO change (p = 0.029 and 0.049, cell 100), and the record says so.
- **no-other-sleep-mwm-correlations.** Reasonable. The outcome rests on the claims file's parameter set, as the criterion says.

Places where the claims file misreads the paper, reported and not corrected:

- **Test unit for the water maze group tests (carried over from round 1).** The criteria for mwm-day1, fig3a, fig3d and suppfig1b test mouse means. The paper's p-values come from tests over trials:
  - Route efficiency: 0.214, 0.045, 0.033 against the paper's 0.212, 0.045, 0.033 (cells 34, 40).
  - Strategy: 0.333, 0.055, 0.011, identical to the paper (cell 43).
- **SO and spindle detection.** The claims file treats the linked code as a variant. The code reproduces the deposited counts on EEG2:
  - SO counts, with the histogram edges in volts ("code_volts"): r = 1.000, median ratio 1.009.
  - Spindle counts: r = 1.000, median ratio 1.011 (cell 26).
  - The code_volts SO thresholds never fall below −80 µV (cell 27). The Methods' description of the thresholds does not fit them either.

**2. Text against the printed outputs**

Almost every number in the Result cells, the Summary, the README and the record's notes matches the outputs. These do not:

- **Cell 135 (Summary) and the record's mwm-learning deviation.** Both say the trial-level p-values "(0.214, 0.045, 0.033) … equal the paper's". Cell 34 prints 0.214 for day 1 and the paper gives 0.212, so day 1 is close but not equal.
- **Record, finding 7 (paper_inconsistency, test unit).**
  - It says "route efficiency 0.212, 0.044, 0.031 against the paper's 0.212, 0.045, 0.033". This notebook does not print 0.212, 0.044 or 0.031; those are round-1 first-tracked-point values. Cells 34 and 40 print 0.214, 0.045 and 0.033.
  - Its mouse-mean values "p = 0.092, 0.216" are the first-tracked-point variant. The main reading in cell 40 gives 0.093 and 0.211.
- **Record notes for suppfig2-daily-sleep.** They say "This is the only Methods reading that shows the pattern." Cell 132 shows another one: EEG2 per-recording density over all NREM gives day 1 p = 0.045 (0.27 after Bonferroni ×6) and day 2 p = 0.0076 (0.046 after ×6). This does not change the outcome.
- **Record fig3a notes and cell 41.** They say "The drop position cannot change these tests". This holds exactly only for a drop position fixed per day (the wall reading gives the same p, cell 40). The first-tracked-point reading moves the p-values slightly (0.092 and 0.216). Wording only.
- **Rounding.** Cell 106 gives "p ≥ 0.081" where the minimum is 0.0806. The record's fig5c-baseline note gives "p ≥ 0.085" where the minimum is 0.0846. Trivial.

The README's outcome table matches the record.

**My round-1 reasons in the record.** The record gives them in my own words, with my problem numbers added. One omission: Problem 4 (arousal definition) is attached to fig4e and arousal-index-learning but not to fig5e, fig5f and fig5g, which round 1 said it also affects.

**3. Round-1 points**

Resolved:

- **Problem 3 (SO gap).** The fixed −80/120 µV variant is now run (cell 82) and the per-recording thresholds are printed (cell 27). code_volts explains the gap with the table's SO counts (cell 26).
- **Problem 5 (drop position).** Nominal and fixed drop positions are tried, and the 48 trials that differ from the table by more than 2 points are listed (cell 11).
- **Problem 6 (strategy script).** The script is ported with platform N. It agrees with the table's points in 240 of 360 trials and its seven-class shares are shown as a variant (cells 14, 46).
- **Problem 9 (daylight saving time).** Checking it found a larger error. The scoring clock runs without daylight saving time, so round 1 misaligned the last four hours of four KO baselines. Plain wall time aligns them: delta contrast 1.55 to 1.79 against −0.28 to 0.11 when read as local time (cell 23). This correctly turned fig5a to not reproduced (cell 91).
- **All C items.** Lowest delta contrast is gk-1682 baseline at 0.08 (cell 23). The phac padding matches its source (cell 21). Thresholds and drop positions are covered above.

Remaining points that bear on a conclusion:

- **Problem 1 (test unit).** This decides fig3a, fig3d and suppfig1b. The authors have been asked; the outcomes are not reproduced under the claims file's criterion.
- **Problems 2 and 3 (Methods against code detection).** These decide fig5ab, fig5a, fig5b, fig5c-learning and fig7b. Under the code's detection on EEG2 all five meet their criteria (cells 82, 91, 94, 97, 126).
- **Problem 4 (arousal definition).** This decides fig4e, arousal-index-learning, fig5e, fig5f and fig5g.
- **Fragile outcomes:**
  - mwm-learning rests on p = 0.049.
  - fig5c-baseline (an absence claim) rests on p = 0.0545 (cell 85).
  - suppfig2 rests on the EEG2 per-recording density readings (cell 132).
  - fig5d-learning rests on EEG2.
- **New: file source.** The files were read from the storage bucket that the v1 record names, not from the versioned endpoint. Only names, count and sizes were compared (630 files, 17.31 GB; cells 1–2), so the content was not compared directly with v1. The exact match of the scoring files to the table (cell 4) supports that they are the same files.

**4. Critical findings**

No finding in the attempt record is rated `critical`. I see none that should be:

- **Finding 2 (scoring clock).** Scoring and EDF are on the same naive wall clock: the plain difference aligns them, with an EDF start offset of 0 s (cell 18) and the contrasts in cell 23. The misalignment came from the analysis reading the times as local time. gk-3977's unscored hour shows as a 3604 s step (cell 7). Minor is right.
  - Its `output` tag points to cell 7. The alignment evidence is in cell 23.
- **Finding 3 (EDF patient field).** Minor is acceptable. Tracks, table and folder ids agree (cells 2, 11), scoring aligns with each folder's EEG (cell 23), and no recording is duplicated (cell 18). The mouse's identity rests on the folder names and cannot be checked further.
- **Finding 4 (strategy script).** I would rate this `major` instead of minor. The seven-class analysis of Fig. 3C cannot be done from the deposit, which blocks a main analysis.
