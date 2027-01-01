No outcome changed in round 2 of `poppenk-2017-01`. The verifier agreed with all 31, and I propose no changes, so a third round is not needed. The count stays at 13 reproduced, 5 partially reproduced, 2 not reproduced and 11 blocked.

The final clean run passed in 46 minutes, and the entry check gives 0 errors. Every claim's results are the same as before, apart from one fourth-decimal rounding.

## Corrected
- **`fig3b-classifier-load`:** the notebook and README now say that two earlier runs gave "reproduced" for this claim. They also say no output can confirm when the later changes were decided.
- **Seed ranges:** the notebook, README and record now say these ranges leave out errors in aligning the functional (EPI) images to the T1w image.
- **Alignment check:** the text now says grey-white contrast is still negative in 6 of 19 participants, and that sub-06 needs the most caution.
- **`fig2b-phase5-one-target-more-accurate`:** the conclusion now says the assumption was adopted after the pooled result had been seen.
- **An error of ours:** we had said each damaged file lost more than a thousand bytes. The fieldmaps lost only about 550 each; the T1w and BOLD files lost far more.
- **Finding 3 (response-time units):** I lowered it from `major` to `minor`, as the verifier suggested. No finding is rated `critical`.
- **Round 1 replies:** I removed the claim that the old alignment was "the main source of the instability", which the outputs do not show.

## Added outputs
- **Damaged files:** all 23 were read whole. None contains the byte 0x20, and all match the archive's checksums.
- **BOLD headers:** all 138 were read for grid, time step and volume count, including those of the damaged files. The sidecars of version 1.0.0 were read too.
- **Mask overlap:** the smallest overlap (Dice) over all pairs of seeds is 0.62 to 0.93 by participant.
- **Contrast at the header positions:** this is now shown for comparison with the alignment used.

## Not done
- **Alignment error is stated, not measured.** Measuring it would need a new analysis, which belongs in a new attempt.
- **`phase5-one-target-faster` stays partial.** Taking medians within each run would make it "reproduced". That question is still open for a reader, and I added the verifier's view to it.
- **No new reader questions.** The verifier found no misreading of the paper that changes a test.
- **The damaged files were not repaired,** because a repair could not be confirmed.

Nothing is committed or pushed.
