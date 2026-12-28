The round-1 revision of `semenov-2025-06` is finished, and one outcome changed. The final notebook ran clean in 293 s and `entry.py check` gives 0 errors. All 36 outcomes the notebook prints match the record; the other 8 claims are blocked. Nothing is committed.

## Outcomes
- **Changed:** `fig3-extrapolated-threshold` goes from blocked to **not reproduced**. The verifier was right that the data allow a test. The threshold is 11.4 V/cm from bracketed neurons and 9.2 V/cm from every neuron, against 7 ± 0.7, and every reading agrees.
- **Totals:** 11 reproduced, 10 partially reproduced, 15 not reproduced and 8 blocked, of 44. The verifier agreed with the other 43 outcomes.

## Added or corrected
- **Delivered field:** new tables show how much of the stated voltage would have to reach the cells for the thresholds to match. That is 58 to 65% for bracketed neurons and 72 to 81% for every neuron. No single correction between 20 and 2 kHz brings all four ratios into range.
- **Camera level:** every strobe reading was repeated with the camera's dark level subtracted. This would turn `fig6b`, `fig6c` and `fig4-no-pole-difference` into reproduced. I kept the unsubtracted values, because the paper mentions no subtraction, and the conclusions say so.
- **Reversibility:** with a bleaching correction for dataset 001030, 11 of 14 recover (79%), so it is still not reproduced.
- **Other checks the verifier asked for:** these cover vehicle changes, a reference region, centroid radius, all 22 sets, the 40 V rows and the original neuron names. None changes an outcome. With the original names, 15 of 17 neurons fired at 20 kHz, not the verifier's 16 of 18.
- **Departures and assumptions:** the whole-frame choice, the fallback for sustained depolarization and the 20 µs fit limit are now declared. Five more claims are marked as resting on an assumption, and the Summary has a table of outcomes that hang on one choice.
- **Record:** I added finding 29, that dataset 001274 holds fewer repeats than the Figure 5 legend states. Round 1 is recorded with a response for all 44 claims.

## Not done
- **`fig5-sine-asymmetry-c7` and `figs3-sine-asymmetry-c8` stay blocked.** All nine cells are now shown at full size, and `6_20240523` looks like Figure S3A by eye. The claims file requires dataset labels, which are missing.
- **The thresholds are not corrected for delivered field**, because the calibration factors are not in the data.
- **There is no question file**, because the verifier found no misreading of the paper that changes an outcome.
- **I did not build the round-2 handover.**
