The round-2 revision of `bender-2026-01` is finished and nothing is committed. The entry runs clean (28 s, 0 errors) and the repository tests pass (301 passed, 1 skipped).

## Outcomes
No outcome changed and none is proposed for change, so no third round is needed. The verifier agreed with all 20: 9 reproduced, 5 partially reproduced and 6 blocked. It found the three assumptions reasonable, and no finding is rated critical.

## Corrected
- **fig8-no-significant-differences:** every p is above 0.5 under readings i and ii only with the continuity correction. Without it, the lowest is 0.48. I made the same distinction for fig7-gain5-gain10-similar.
- **fig3-bidirectional-single-electrode:** Bimodal06-set02-trial02-gain05 switches back one second before its own sweep ends. Counting it gives 6 of 27, so part (3) still fails.
- **README and header:**
  - The two-source statement now covers Figures 5 to 8 only.
  - The two findings of no difference are stated to hold under every reading.
- **Smaller fixes:** with the controller on, stimulation reaches 12 Hz at most, not 30 Hz. The remark on even multiples of 0.1 mA now says it does not settle peak or peak-to-peak.
- **Round-1 record:** two details of the verifier's reasons that had been left out are restored.

## Added
- **The early 30 Hz ramp in Bimodal04-set01-trial02-gain05:** I read it as a stopped start of the trial. The perturbation begins 125.5 s after the ramp starts, the same delay as in the trial itself.
- **New minor finding (number 16):** six recordings hold earlier output of the control electrode that `performances.xlsx` does not list. Two of them look like stopped starts; the outputs do not settle the other four.
- **Printed evidence:** the notebook now shows the readme's ages, a search of both readmes for current units, the calibration count and the run time.
- **Basis for the unit assumption:** the readme gives the block calibration in "bpm/mAp-p". This supports reading the current as peak-to-peak but does not prove it.

## Not done
- **Questions only the authors can settle:** the meaning of "mAp", the first rat's current in mA, and which calibrations Figure 4 uses. They stay in the record as questions.
- **No reader question filed:** the verifier found no misreading in the claims file that changes an outcome.
