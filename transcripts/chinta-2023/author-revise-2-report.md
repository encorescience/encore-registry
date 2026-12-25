The round-2 revision of `chinta-2023-01` is finished and no outcome changed. The final clean run passed in 24 minutes, and the entry check gives 0 errors. All 31 notebook conclusions match the record, and the numbers are the same as in the run before.

## Outcomes
- The verifier agreed with all 40, so I propose no changes: 15 are reproduced, 6 partially reproduced, 1 not reproduced and 18 blocked.
- No finding is rated `critical`, and the verifier found no place where the claims file misreads the paper. I therefore added no question for a reader.

## Corrected
- **Whisker trimming (`figs2c`):** the sentence saying fewer trials do not explain the fall was wrong for M38.
  - With trimming from trial 206, 18 of the 23 points come with fewer trials, and the other 4 are within the spread of the draws.
  - From trial 234, 16 points remain.
  - The control is now shown per mouse, for each start and over five seeds.
- **Pause in M38:** it is 96 s, not 110 s.
- **Electrode positions (finding 12):** the finding was wrong, because the `x` column does separate the shanks.
  - It has no usable description, and under the NWB convention it orders M41's shanks opposite to the paper.
  - I rewrote the finding and raised it from minor to major. The verifier has not reviewed that rating.
- **Whisker map (`figs8d`):** the notes now say that both movements tested go caudally, so the paper's rostral and caudal pair was not tested. The result also relies on the paper's shank order; with the order from `x`, neither part would hold.
- **Decoding before movement (`fig6a-chance`):** all ten default runs are reported, and 4 fall outside the range. Both `fig6a` claims now say that they are judged with different readings.
- **Decoding by group (`fig6d`):** seeds are given for each accuracy measure, and four thresholds count as independent support, not five. The failure at threshold 2 depends on one doubtful label in M42; with M42 moved to the first group, the order holds in all five seeds.
- **Smaller fixes:**
  - 19 outcomes rest on the contact index, not 18.
  - The notes for `fig2a`, `fig5b` and `figs5c` are fuller.
  - The notebook now prints the published versions.
  - The stated run time is now 17 to 24 minutes.

## Not done
- **Contact labels:** they are still not validated, because the files hold no video or contact times. This stays a stated assumption.
- **Main figures and Source Data file:** I could not supply them, as they are not among the materials here.

Nothing was committed or pushed.
