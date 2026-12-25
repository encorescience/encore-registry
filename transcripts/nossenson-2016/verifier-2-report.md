Cell numbers are 0-based positions in the re-executed notebook, counting markdown cells. By the claims file and the attempt record there are 25 claims, with 16 stated as reproduced, 6 partially reproduced and 3 not reproduced. 10 outcomes are marked `assumed: true`.

**Main result: the text and the outputs come from different runs.** The conclusions, Summary, README and record quote detector numbers that the re-executed outputs do not show, and three stated outcomes fail on the printed numbers.
- The clearest case is the file 5 fit. The text says the other start's log likelihood is 35 lower. Cell 12 prints a difference of -0.00, with all four searches at the same value.
- That shared solution behaves like the one the text calls inferior: its PD at 1.178E-4 is 0.
- The likely cause is that the search ends in a different local maximum from run to run. The outputs cannot prove this. The record's response says the old search "differed between runs"; the new one appears to as well.

## 1. Outcomes and assumptions

| Claim | Stated | Agree? | Reason |
|---|---|---|---|
| outliers-in-13-of-20-files | not reproduced | yes | 19 of 20 (cell 15) |
| fig4-wider-histogram-during-stimulus | reproduced | yes | 20 of 20, four readings (cell 18) |
| fig4-gaussian-shape | reproduced, assumed | yes | Overlap at least 0.912 (cell 21). The 90% limit is stated and lenient, and now described so. |
| mean-response-near-zero | reproduced | yes | 20 of 20 by SD (cell 24) |
| fig5-variance-peak-and-plateau | reproduced | yes | 20 of 20 (cell 27) |
| fig5-variance-undershoot-after-offset | partial | yes | 12 of 20 in the data (cell 30) |
| fig5-model-fits-variance | partial | yes | The same 12 of 20 (cell 33) |
| fig6-energy-noise-falls-with-memory | reproduced, assumed | yes | 0.428 > 0.221 > 0.117 under (b) (cell 37). The criterion allows (b). |
| fig6-likelihood-ratio-flat-baseline | reproduced | yes | 0.025 against at least 0.071 under (b) (cell 40) |
| fig6b-shapes-after-onset | reproduced | yes | Cell 43 |
| fig6b-likelihood-ratio-drops-at-offset | reproduced | yes | Cell 46 |
| fig7a-model-detector-90-percent | reproduced, assumed | yes | 0 false alarm samples in parts a and b, from both starts (cell 49) |
| fig7a-energy-detector-90-percent | reproduced | yes | Ts/8 is first, at 0.0075 and 0.0077 (cell 52) |
| fig7-energy-near-optimal-from-one-percent | partial, assumed | yes | 0.0441 and 0.0443 against 0.044 (cell 55). The criterion defines no partial outcome, so the label is a judgment. It is fair for so small a miss. |
| fig7-long-memory-lags | reproduced | yes | 0.197 in part a (cell 58) |
| fig8-outlier-saturates-model-detector | reproduced | yes | 411 against 257 ms (cell 61) |
| fig9a-energy-better-with-outliers | reproduced | yes | Cell 64 |
| energy-detector-less-affected-by-outliers | reproduced, assumed | yes | Holds in file 5 (0.94 against at most 0.58). The median disagrees with the paper's gains (cell 67). |
| **fig9b-model-better-after-removal** | reproduced, assumed | **no: not reproduced** | With the main gains it is False in both parts and both ranges. Up to PFA 0.015 the model falls as much as 0.52 (a) and 0.60 (b) below Ts/8 (cell 71). Only the code's gains, the authors' pipeline and the `wide` check pass. |
| fig9b-detection-at-low-false-alarm | not reproduced, assumed | yes, but not on its numbers | The model PD is 0.0 in every part, not 0.596 (cell 74) |
| outlier-removal-restores-roc | not reproduced, assumed | yes | 8 of 19 (a) and 9 of 19 (b) (cell 77) |
| **model-better-in-19-of-20** | partial, assumed | **no: not reproduced** | The best main count is 10 of 20 (cell 80). Partial needs "most recordings", and 10 is not most. The code's gains give 12 of 17, which would be partial. |
| **gap-large-only-at-low-false-alarm** | partial, assumed | **no: not reproduced** | 9 of 20, where 19 are needed (cell 83). In part a the median lead at 1.178E-4 is -0.009, so the half about very low PFA fails. The criterion defines no partial outcome, which is the ground the author used for `outlier-removal-restores-roc`. |
| recording-1-mixed-result | partial | yes | Crossing at 0.63 (a) and 0.58 (b) with Ts/2 (cell 86) |
| recording-1-lower-performance | reproduced | yes | Cell 89 |

My tally on the printed outputs is 15 reproduced, 4 partially reproduced and 6 not reproduced.

**Assumptions**
- **Kalman gains:** stated and reasonable. The Methods come before the code, and the choice is applied to every claim.
- **Register range and prior from the code:** reasonable, and M6 allows it. Cell 9 says every claim on the model based detector uses it, but the record labels it ASSUMPTION for some of those claims and not for others.
- **Fit of highest likelihood:** stated and reasonable as a rule. The printed run does not bear it out for file 5, because the record itself reports a solution 35 higher.
- **PFA range 0 to 0.015, and file 5 as the recording meant:** both stated, and both allowed by the criteria.

**Claims file:** I found no misreading of the paper that changes an outcome. The limit of 0.044 comes from a value read off Figure 7a, so a miss of 0.0001 carries little weight.

## 2. Sentences the outputs do not support

**Conclusions and other notebook text.** The attempt record's notes repeat the "**Result:" errors except where marked.

| Cell | Quote | Printed |
|---|---|---|
| 13 (notebook only) | "the second stage moves it off that bound in all but file 11" | Files 5 and 11 both end at 0.01 (cell 12) |
| 13 (notebook only) | "file 19 ends with a large gradient" | File 19 ends at 19.9. The large ones are file 9 (2,961,062) and file 6 (180,114). |
| 41 | "with the code's gains it is 0.050" | 0.047 (cell 40) |
| 50 | "the PFA is 0.0015 (1506 samples, all but 10 of them in one event" | 0.0014, 1410 samples, all but 9 (cell 49) |
| 50 | "gives 10 false alarm samples, a PFA of 1.0E-5" | 6 samples, 6.0E-6 (a); 11 samples, 1.35E-5 (b) |
| 50 | "The authors' full pipeline gives 2.2E-5 (22 samples)" | 5.7E-4 (568 samples), about 26 times higher |
| 56 | "With the code's gains the largest difference is 0.031" | 0.032 (a), 0.031 (b) (cell 55) |
| 62 | "to 2666", "410 ms", "399 and 203 ms" | 2707, 411 ms, 398 and 203 ms (cell 61). Minor. |
| 65 | "by up to 0.62 and 0.63" | 0.62 and 0.62 (a), 0.64 and 0.64 (b) (cell 64). Minor. |
| 68 | "up to 0.95"; "0.09 for the model"; "0.44" | 0.94; 0.08; 0.45 (cell 67). Minor. |
| **72** | "above all three energy detectors at every PFA up to 0.015 ... by at least 0.012" | False in parts a and b (cell 71) |
| **72** | "Over all PFA it is also above everywhere when the part after the first 10 stimuli is scored"; "falls below Ts/32 by 0.0001 at PFA between 0.61 and 0.65" | Part b is False, by up to 0.60. In part a the deficit is 0.46 to Ts/32, below PFA 0.003. |
| **72** | "from the other start, whose log likelihood is 35 lower, the order is reversed" | Difference -0.00 (cell 12). Both starts are reversed. |
| **75** | "finds 0.596 ... over the whole recording they are 0.617 and 0.157"; "far above the energy detectors" | Model 0.0 in all parts, below Ts/32 (0.157 and 0.198) (cell 74) |
| 75 | "2099 of the 2119 false alarm samples ... begin 6 ms after" | 2903 of 2908, beginning 7 ms after |
| 75 | "gives 0.883 and 0.196"; "give 0.924 and 0.198" | 0.890 and 0.196; 0.928 and 0.198 |
| 78 | "in 9 of the 19 ... (10 after the first 10 stimuli)" | 8 and 9 (cell 77) |
| 78 | "restores the order in files 5, 7 and 17" | Files 7 and 17 only |
| 81 | "The highest count ... is 11 of 20"; the list of failing files | 10 of 20; file 5 also fails (cell 80) |
| 81 | "Over the whole recording the counts are 9 and 10"; "up to 0.75" | 9 and 9; 0.74 |
| 84 | "in 10 of 20 recordings, for both parts" | 9 of 20 in both (cell 83) |
| **84** | "the median lead is 0.063 (0.23 after the first 10 stimuli), and in 9 recordings the energy detector is ahead" | -0.009 (0.056); 10 recordings |
| 87 | "The code's gains put the last crossing with Ts/2 at 0.62 and 0.58" | 0.61 to 0.62, and 0.57 (cell 86). Minor. |
| 90 | "medians of 0.43"; "two other recordings share the zero" | 0.42; three others (cell 89) |

- The notes to `fig9b-detection-at-low-false-alarm` should add that the authors' full pipeline gives only 0.74 to 0.76 (cell 74), which is outside the tolerance.
- The record's `measured` values 0.5959 (fig9b) and 11 (19 of 20) are wrong; they are 0.0 and 10.
- The record's gap note says "no recording has more than 0.08 at 0.1" without a limit. The notebook prints this for part a only.

**Summary (cell 91)**
- "16 claims are reproduced, 6 partially and 3 are not" matches the record but not the outputs (section 1).
- In the gains table, the paper's-model column is wrong for four claims: `fig9b-model-better` "reproduced", "0.596 and 0.198", "9 of 19" as the part a count, and "at most 11 of 20". "10 of 20" for the gap is also wrong. The code's column has small errors (0.0015, 0.031, 0.924).
- "In file 5 they matter: the fit from the other start gives a worse detector" is not shown. Both starts give the same detector in this run.

**README**
- "After removal, model detector better at every PFA: Reproduced" is not supported. The labels for 19 of 20 and for the gap follow section 1.
- "two other claims would be reproduced" with the code's gains is incomplete. On the outputs `fig9b-model-better-after-removal` is a third.
- "about 47 minutes" is not printed. Cell 11 prints 31 minutes up to the end of the detector passes.
- The dataset checks listed are supported by cells 3 to 8 and 12.

**Record: responses and findings**
- These responses repeat the superseded numbers: likelihood ratio baseline, fig8 (410 ms), `fig9b-model-better`, `fig9b-detection`, restores, 19 of 20, gap and `recording-1-lower-performance`.
- The `fig9b-model-better` response says "With the converged fit the claim also holds with the exact gains". Cell 71 shows the opposite.
- Finding 7: "file 5 detects 0.60" should be 0. Its 0.92 and 0.0015 should be 0.93 and 0.0014.
- Finding 8: "holds for one of the two parts scored" should be neither.
- Finding 16: "6 ms" and "0.883" should be 7 ms and 0.890.
- Finding 12: the stop bands and the energy memories for files 10 and 16 are not printed by any cell.

**My round-1 reasons**
- 21 of 25 are verbatim, and one more differs only in punctuation (`recording-1-mixed-result`). The other three add text from my problem list.
- In `fig7a-model-detector-90-percent` the added text drops a sentence, so "Neither choice reproduces all of them" has no referent. It should restore "Exact gains reproduce fig7a-model but break both fig9b claims and the gap claim" and "I scored every claim on the code's gains".
- The two recorded disagreements are correct for round 1.

## 3. Round-1 points

**Resolved**
- **B2:** the cause is shown. 2903 of 2908 false alarm samples in file 5 follow removed outliers (cell 74).
- **B3, the file 20 fit:** it now gains 5978. The mismatch between text and output is back, in cell 13.
- **B4:** the 150-iteration cap is gone, and the longest search took 103 steps.
- **B6:** the paper's gains now run on all 20 files. The code's gains still omit files 10 to 12, which is disclosed.
- **B7 to B11:** resolved.

**Partly resolved**
- **B1:** the gains are chosen on principle and the dependence is tabulated, but the table does not match the outputs.
- **B5:** the choices are listed in `mua.py`, except the second stage's own limits on the rates (R0 at least 0.01). Files 5, 11 and 17 end at R0 = 0.01.

**Remaining, and bearing on a conclusion**
1. The text and record must be regenerated from the outputs, or the outputs from the run described. This decides `fig9b-model-better-after-removal` and affects 19 of 20, the gap, restores and `fig9b-detection`.
2. The fit is not shown to be repeatable. In files 4 and 15 only one of four searches reached the best value (cell 12). More starts, or fixed and saved fit parameters, would settle it.
3. "Converged" only means that steps stopped gaining. Files 6 and 9 end with very large gradients, so a maximum is not shown there.
4. The gap outcome with the code's gains stays conditional on files 10 to 12.

## 4. Critical findings

No finding is rated `critical`, so there is none to check. The six dataset findings are rated `major` (1 to 3) or `minor` (4 to 6), and the outputs of the cells they name show what they state (cells 5 to 8). I saw nothing in the outputs that calls for a `critical` rating. I would rate finding 2 (missing electrode channels) `minor`: it is evident from the files, and the paper's analysis uses one channel per recording.
