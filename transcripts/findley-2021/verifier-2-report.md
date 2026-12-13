**Verifier report, round 2: Findley et al. 2021 (eLife 58523) on DANDI:000217 v0.220125.2004**

The claims file has 41 claims and the attempt record has 41 outcomes:
- reproduced: 3
- partially reproduced: 7
- not reproduced: 1
- blocked: 30 (28 data_missing, 2 metadata_insufficient)

Cell indices below are positions in the re-executed notebook, counted from 0.

### 1. Outcomes

I agree with all 41 outcomes.

- **fig2b-exceed-80-within-four, blocked (data_missing).** Agree. Six of the paper's 26 mice can't be counted (cells 35, 38).
- **fig2c-omission-slower-tortuous and fig2d-100-0-longer, partially reproduced.** Agree. Each criterion allows partial when one measure holds.
- **fig2d-duration-tortuosity-80-60, partially reproduced.** Agree, but this is a judgement. The criterion defines only reproduced or not reproduced and has no partial rule. The notes don't claim the criterion as the basis, which is right. The paired signed-rank variant does find a difference (p = 0.018, cell 55), so the absence is weak, as the notes say.
- **fig3a-sniff-time-course, partially reproduced.** Agree. The time-course half of the criterion holds: the peak of 9.83 Hz is above the 8.69 Hz at initiation and the rate then falls (cell 64). The map is untestable.
- **fig3-sampling-omission-changes, partially reproduced.** Agree under the criterion. The absence holds only for gradient, and on 4 mice. Occlusion is untested.
- **fig2c-omission-chance, not reproduced.** Agree (cell 44).

Outcomes marked `assumed: true` are fig3bc, fig3a and fig3-sampling. They rest on the 0.01 V peak prominence. This is stated in the deviations and in finding 12, and it is reasonable.
- fig3bc holds at 0.005 and 0.02 V (cell 61).
- fig3a and fig3-sampling were run only at 0.01 V. fig3a was also run with troughs as onsets.

Three outcomes also rest on reading `stop_time − start_time` as initiation poke to reward poke: fig2c-omission-slower-tortuous, fig2d-duration-tortuosity-80-60 and fig2d-100-0-longer. The files don't define these columns. The reading is stated as a deviation but these outcomes are not marked `assumed`, and I think they should be.

### 2. Text against outputs

These statements are not supported by the printed numbers:

- **Cell 68 and the record notes for fig3-sampling-omission-changes.**
  - Cell 68 and the notes give "p = 4.4e-15", "p = 5.6e-26" and "sniffs per second agree (p = 0.0011…)". Cell 67 prints 4.98e-15, 5.99e-26 and 0.00135.
  - The notes also give "all folders give p = 3.9e-38 and 2.9e-46". Cell 67 prints 4.2e-38 and 2.43e-46.
  - These values are stale from an earlier run.
- **Record notes for fig3bc-shorter-sniffs-in-trials, compared with cell 61.**

  | Stated in the notes | Printed in cell 61 |
  |---|---|
  | main reading, largest p 7.5e-132 (inhalation) | 2.1e-131 |
  | peaks, all pools, "2.3e-131 … 7.5e-54" | 3.1e-131 and 5.9e-54 |
  | troughs, "2.5e-37 and 5.5e-51" | 2.0e-37 and 8.3e-51 |
  | other prominences, "largest p 3.8e-10" | 6.8e-11 (sniff duration, 0.02 V) |

  The verification response repeats "3.8e-10". The notes also say "minimum z 2.12", where cell 26 prints 2.11. That minimum belongs to the unaligned 2070 signal; the smallest z among the signals used is 2.77.
- **Cell 33 and the record notes for fig2c-omission-slower-tortuous.** Both say the gap is "longer after an incorrect trial … in every experiment type". Cell 32 shows otherwise for two types:
  - mineral-oil: median 10.53 s after incorrect against 10.74 s after correct
  - thresholding: 10.72 s against 10.84 s
- **Cell 16.** It says "100:0 sessions 1 to 10 of mouse 2059". Cell 15 prints 1 to 17.
- **Cell 14.** It says "All 128 files are excluded below". Cell 30 keeps one of them, 2054 interleaved session 3.
- **Cell 69 (Summary).** It says the copied signals are "each aligned at most with the earliest session holding it". Cell 26 prints "Copies … aligned: 1" (2073 interleaved session 5).
- **README.** It says the dandiset "holds the trials tables of 1121 sessions". It holds 1121 files, of which 123 hold a copy of another session's table (cell 13).

Every other "**Result:**" sentence, the rest of the Summary, the README table and its counts (27, 3 and 2 claims), and the other notes match the outputs. The verification block states my round-1 reasons in my own words, with problems 2 to 8 and the part C requests attached to the right claims.

### 3. Round-1 points

Resolved:
- **Problem 1:** the sniffing half of fig3-sampling is now tested (cell 67).
- **Problem 2:** the null calculation is added (cell 44: 47.0 sessions expected to be dropped, 61 dropped; 45.11% expected, 46.83% observed).
- **Problem 3:** `label_epochs` is fixed. I checked the code: times after the last stop now fall in neither epoch.
- **Problem 4:** the circularity is stated (cell 27).
- **Problems 5 and 6:** the per-mouse table is added (cell 51) and 2054 session 3 is kept.
- **Problem 7:** the paired variant is added.
- **Problem 8:** the "first held session" variant is now noted as not taking first sessions.
- **Part C:** the mineral-oil table, the timing table, the 0 to 0.4 s values and the Fig 2D table are all added.

Remaining points that bear on a conclusion:
- The stale p-values in the fig3-sampling and fig3bc text. They do not change either outcome.
- The false "every experiment type" statement, which is cited in support of the trial-duration reading.
- The duration outcomes are not marked `assumed`.
- fig3a and fig3-sampling have not been run at the other prominences.

### 4. Critical findings

There are three, findings 2, 3 and 5. None gives `versions` or `fixed_in`.

- **Finding 2: one table in 124 files.** Cell 13 shows it: 124 files, 14 mice, 160 trials, five experiment types, 122 files dated 2021-01-01.
  - The code split of 48/48/48/16 is not printed in cell 13. It is consistent with cell 11, where the 100-0 folder has 3264 trials each of codes 1 and 2, which is 68 × 48.
  - The match to 2054 interleaved session 3 is shown in cells 26 and 28, not in cell 13.
  - `critical` is the right rating: one session is deposited as 124.
- **Finding 3: copied sniff signals.** Cell 26 shows it: 113 of 122 files hold one of 18 signals, with 2 to 33 copies each. Alignment z runs from 2.8 to 17.8, with one weaker aligned copy, and the 2070 signal is aligned with neither file.
  - `critical` is right: signals are filed under the wrong sessions and nothing in the files shows it.
- **Finding 5: two sessions each deposited twice.** Cell 13 shows two tables in two files each, one mouse each, filed as nostril-occlusion and as interleaved, with 191 and 102 trials and the same date (2018-04-23).
  - The mouse and session numbers in the finding (2071 sessions 1 and 9, 2073 sessions 1 and 12) are not printed in cell 13. They are consistent with cells 15, 26 and 51.
  - `critical` is right: one session is deposited as two, under different experiment types.
