# Verification report, round 2: Rouy et al. 2023 (ds004367 / ds004368, both 1.0.2)

`docs/protocol.md` was not in my directory, so I followed your message. I read the printed outputs, the code and all 33 plots. I did not re-run anything or download data.

## 1. Outcomes and assumptions

**I agree with all 29 outcomes in the attempt record:** 19 reproduced, 7 partially reproduced, 1 not reproduced and 2 blocked.

Three of them need a comment:

- **`fig4-late-interaction` (partially reproduced, `assumed: true`).**
  - The assumption is stated in the record and in cell 106, and the literal alternative (not reproduced) is given. It is reasonable, because the paper's sentence describes the 484 to 688 ms cluster.
  - Support in cell 105: the slope is steeper in SSD at 8 of 8 samples in the run and 26 of 27 in the paper's period. H-a ratios are 6.2 to 9.7.
  - It stays weak. The two `measured` values (0.253 SSD, 0.258 controls) do not show a larger effect in SSD; only the slope and the window averages do.
  - The window averages do not differ between groups either (Welch p = 0.907 and 0.630, cell 105). The conclusion gives only the slope p-values and should add these.
- **`fig3-confidence-no-group-effect` (reproduced, `seed_sensitive`).** In the outputs I have, all five seeds exceed 3 (3.06 to 3.27, cell 92). The flag is still prudent, but its stated evidence is not in this notebook (see section 2).
- **`onset-electrodes` (reproduced).** It depends on rounding confidence, which is stated. The rounding line of `load_data.R` is now printed in cell 7.

**Claims file.** I again found no misreading of the paper. The late-interaction criterion remains ambiguous about where "direction" is measured.

## 2. Sentences the outputs do not support

### a. Bayesian values come from a different run than the printed outputs

The text was not updated to this execution. No outcome changes, but these numbers do not match. The record's notes and responses repeat most of them.

| Cell | Text | Printed |
|---|---|---|
| 55 | T-b "Bayes factor of 0.45" | 0.439 (cell 54) |
| 58 | interaction "evidence ratio 28 to 999" | 26 to 499 (cell 57) |
| 61 | "evidence ratios of 20 and 18" (M-a, M-b) | 17.0 and 20.4 (cell 60) |
| 61 | T-b triple "4.4 and 6.7" | 4.0 and 6.7 |
| 64 | "0.195 to 0.218", "-0.003 to 0.007", "5.5 to 6.6" | 0.196 to 0.216, -0.004 to 0.006, 5.3 to 6.7 (cell 63) |
| 71 | each run alone "82 and 23"; unrounded "120" | 99 and 29; 137 (cell 70) |
| 74 | "0.014", "BF01 of 50 (five seeds 50 to 54)" | 0.015, 51.4 (50.8 to 55.1) (cell 73) |
| 77 | "BF01 of 10.8"; runs "10.4 and 10.9" | 11.3; 11.1 and 10.7 (cell 76) |
| 87 | "evidence ratio of 18 … 14 for the code's variant"; runs "28 and 5.0" | 17.3, 15.3; 25.5 and 4.7 (cell 86) |
| 90 | "BF01 of 7.3"; code "13"; runs "6.3 and 8.0"; unrounded "5.3" | 7.6; 14.4; 5.9 and 8.6; 5.7 (cell 89) |
| 93 | see below | see below |
| 100 | "210 (Y-a) and 307 to 332 (Y-b)"; runs "570, 5.5, 5.3 and 8.3" | 332; 443 and 285; 799, 5.7, 5.8, 8.2 (cell 99) |
| 103 | "10.6 (Y-a) and 43 to 44 (Y-b)" | 10.9; 58.7 and 49.0 (cell 102) |
| 106 | "6.0 to 8.7 under every reading" | 6.2 to 8.4, and 9.7 for the code's variant (cell 105) |
| 109 | "11 to 18 under every reading"; unrounded "21" | 10.4 to 17.3; 19.2 (cell 108) |
| 118 | second run alone "BF01 of 2.6" | 2.7 (cell 92) |

**The one that matters is cell 93.**
- It says "the outcome depends on the seed" and "The five seeds give 3.00 (2.995, under the threshold), 3.06, 3.14, 3.16 and 3.28".
- Cell 92 prints 3.193, 3.271, 3.136, 3.061 and 3.079, "5 of 5" above 3.
- The record's "one of five falls under the threshold" and its response to me have the same problem.
- Either commit the execution the text describes, or say that the value below 3 came from another machine.

### b. Other sentences

- **Cell 93:** "the data barely narrow the prior". The prior SD is 1 and the posterior SD about 0.32 (cell 27), a threefold narrowing. "Weak evidence" is fair; "barely narrow" is not.
- **Cell 28:** "(7.7)" and "between 1.3 and 2.8". Cell 27 prints 7.8, and 1.2 to 2.9. Cell 77 and the record also give 2.8 for 2.879.
- **Cell 97:** "This is not the combination that returns the paper's lists for correctness and confidence (S-a)". No combination returns the confidence list (cell 83, `exact` is never True).
- **Cell 97 and record:** "without rounding, C4 is found as well under every combination, so no combination is exact". Cell 96 shows this for baseline B-a only; B-b was not run without rounding.
- **Cell 118:** rounding decides the onset electrodes "and no other outcome". The M-ratio was never fitted without rounding (cell 24 has no such job), so this is untested for `fig1b-mratio-similar`.
- **Record, deviation on 50 Hz noise:** "neither decides the outcome".
  - For `fig4-onset-effect`, cell 19 gives -164 to 672 ms after the low-pass, with the peak at 133 ms. Start, end (742 ± 75) and peak are then all within tolerance. Only the size and evidence ratio after filtering are missing, so the outcome could become reproduced.
  - For `fig4-late-interaction`, the filtered runs span 492 to 680 ms and the bridged ones 477 to 680 ms, so both limits would also be met.
  - Cell 100 does not mention the filtered result. It should.
- **README:** "The partial outcomes agree with the paper in the direction and size of the effects, and differ in the time of a peak or the end of a significant period."
  - This is not true of `confidence-electrodes`, which differs by extra electrodes.
  - It is not true of `fig3-confidence-effect`, whose size at the peak is 0.113 against 0.41 µV (cell 86).
- **README:** "50 Hz noise … breaks up these periods". After filtering, correctness and the second interaction still have two runs each (cell 19).
- **README:** "about 32 minutes". The timings printed in the notebook add up to about 19 minutes.
- **Record, finding 4:** "trials removed during EEG cleaning (1729 of 11580 …)". By the table in cell 5, 1040 of these were early onsets, 181 late responses and 487 EEG artefacts. Most were removed by the timing limits, not by EEG cleaning.
- **Record, finding 9:** the README's "20 … and 22" is a typed string, not read from the file. The counts 17/23 and 17/22 are printed in cell 5, not in the cell the finding names.
- **Record, finding 11:** that the repository's figures mark the same peaks is not shown in the notebook. The paper's Discussion also relies on 266 ms ("later (266 ms) than typical ERN"), which should be mentioned beside the suggested interchange.

All other sentences of the conclusions, Summary, README and record notes agree with the outputs.

### c. My round-1 reasons in the record

They are faithful and in my words, sometimes condensed or joined with my numbered problems. Three omissions:
- For `fig4-late-interaction`, that the "within the run" peak is the author's addition to the criterion.
- For `fig2-correctness-effect`, that my 50 to 60% figure came from synthetic data and was only indicative.
- In `reviewed`, that I called the late-interaction criterion ambiguous.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, late interaction direction | Resolved. Cell 106 states the literal reading, the assumption and the weakness. Cell 105 prints every sample. |
| B2, 6 s limit and denominator | Resolved. The late limit is bounded and shares of presented trials are shown. The corrected list matches the raw times in 33 of 33 participants (cell 32). |
| B3, mixed-model check | Resolved (cell 8): six samples, exact df and p, null rates of 0.051 to 0.057. |
| B4, p-values too small | Resolved (cells 20 to 22, Summary, finding). |
| B5, joined runs | Resolved; each run alone is fitted. |
| B6, rounding | Resolved, except the M-ratio and onset baseline B-b. |
| B7, priors | Resolved (cells 26 to 28). |
| B8, channel labels | Resolved for the claims' electrodes (cell 12). |
| C, authors' code | Resolved for the cited lines (cell 7), including left and right. |
| C, ports against brms, JAGS, EEGLAB | Open, and stated in the Summary. |
| C, reading T-a | Cannot be resolved from these data; stated. |

**What remains that bears on a conclusion:**
1. Cell 93 and the `seed_sensitive` note cite a value below 3 that the notebook does not print.
2. The filtered data could change the `fig4-onset-effect` outcome, and the record says otherwise.
3. The Bayesian numbers in the text need to be synchronised with the outputs.

## 4. Critical findings

None gives `versions` or `fixed_in`. Only 1.0.2 was examined, so nothing can be said of other versions.

1. **Finding 1, S25 stored twice.** Shown in cell 10: same size, 0 µV difference, same trial table, no other second session. `critical` is right.
2. **Finding 2, S16 behaviour from other trials.**
   - Shown in cell 11: r = -0.177 as stored and 1.000 at -34, median difference 2 ms, signal match 0.80 to 0.84 with the same trial number.
   - The clause that the epochs "are aligned to movement onsets of other trials" is an inference from the authors' code. Cell 6 leaves S16 out of its time-zero range and prints no value for it.
   - `critical` is right.
3. **Finding 3, channel labels of the 17 patients.**
   - Shown in cell 12: channel 35 follows the right temporal electrodes in 17 of 17, channel 43 the frontal ones in 13 of 17. For S25 and S37 the channel 35 correlations are weak (0.21 and 0.14).
   - The finding is incomplete. It says the channel 63 differences are ds004367's fault, but S26 has channel 63 labelled AFz in ds004368, where the other 16 patients have TP7. With channel 35 labelled TP7 in S26, that AFz label is probably wrong too. No signal check of channel 63 is shown.
   - `critical` is right.

**Other ratings.**
- Finding 4 (`major`) is right, as two claims are blocked.
- Finding 5, mains noise (`minor`), could be `major`. It changes the periods of a main analysis, and filtering brings the end of the onset effect within tolerance (cell 19).

## 5. Plots

I opened all 33. None contradicts the printed numbers, and all can be read. Points to improve:

- **Cell 12** (critical finding 3): only channel 35 is plotted. Channel 43, with its 13 and 4 split, has no plot.
- **Cell 13** (major finding 4): no plot, with a reason given. A bar of kept and removed trials per participant, by cause, would show the problem.
- **Cell 60:** the posterior shown is M-b, while the record's measured values are M-a.
- **Cell 96:** the map shows single significant samples. The match rests on runs over 50 ms, which are not marked.
- **Cell 108:** shows only -log10 q, so neither the sign nor the size of the confidence effect is visible. The run found here is not marked, and B-b hides B-a.
- **Cell 35:** the two panels have different vertical scales for the same unit.
- **Cell 102:** the period bars appear only under the controls panel.
- **Cell 105:** clear and matches the table. It does not show short minus long, where the groups are nearly equal.

Cut axes in the participant dot plots (cells 30, 39, 42, 45 and 79) do not mislead, as they show points with the paper's band.
