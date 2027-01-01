# Kim et al. 2022, round 2 revision

**Outcomes.** None changed and none are proposed. The verifier agreed with all 25: 6 reproduced, 4 partially reproduced, 14 not reproduced and 1 blocked. The entry re-ran cleanly in 575 s, `entry.py check` gives 0 errors, and I matched the conclusions to the new outputs. Nothing is committed.

**Outputs added**
- **Microsecond background (`fig4eg`, `fig4h`):** I ran the verifier's check with zero set at each dish's outer six ROI.
  - The 50 us ratio becomes 27 to 35% (it was 11 to 27%). The p < 0.01 test still fails.
  - For `fig4h`, the 50 us trend nearly vanishes (32.1 to 34.4%).
  - That check, like the mean of both footprints, would give all three durations under the adopted fit. I proposed no change, because the first is not the paper's method and the second uses a stained footprint. Both are stated in the notebook.
- **`fig5-ns`:** the test without the damaged dish (ratio 0.68, p = 0.119).
- **`fig5-us`:** the bipolar results, including 50 us at 0.8 mm (p = 0.0087), which the conclusion had left out.
- **`fig6ad`:** the fold against each repetition rate.
- **`fig7-bipolar-overshoot`:** all three parts of the criterion for each field.
- **Data checks:** each monolayer file's description is now compared with its name for all 79 dishes. The finding cells read tiles, pixel size and voltage from every file, and the dataset descriptions from the archive.
- **Critical finding:** its cell now shows the 31 to 67% change and compares the whole central region of the image.

**Corrections**
- The Summary sentences the verifier quoted are rewritten.
- The `fig7-charging-time-constant` conclusion says the thin rim passes in only 2 of its 8 fits.
- The `fig6cf-833khz-thirtyfold` code no longer returns a partial grade its criterion lacks.
- `fig5-ns-symmetric-along-aa` and `fig6be-bipolar-khz-less-than-1hz` are marked `assumed: true`.
- Finding 2 (`Fig1F`) goes from `major` to `minor`, as the verifier rated it. The critical rating stays, with the verifier's agreement recorded.
- The four round 1 qualifiers, such as "(fragile)", are restored in the reasons.
- Two of the questions to the paper's authors are extended.

**Small numerical shift.** Some strobe values differ in the last digit from the earlier run (for example p = 0.541 against 0.543), because the outlines of 4 of 48 cells differ slightly. Segmentation repeats exactly on this machine, so the likely cause is the different hardware, which I did not confirm. No outcome is affected, and the notebook says so.

**Not done.** I added no question for a reader, since the verifier found no new misreading. The existing question on the 425 data points is still open.
