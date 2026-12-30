The round-2 revision is finished. The verifier agreed with all 30 outcomes, and none has changed. One change is proposed for a third round. The entry's checks give 0 errors, and the full notebook ran in 49 minutes.

**Outcomes**
- **Unchanged:** 16 reproduced, 10 partially reproduced, 3 not reproduced, 1 blocked.
- **Proposed:** `supp-dipolar-clustering-similar`, from partially reproduced to reproduced. Under the claim's own seed both windows are now just above 0 (+0.009 and +0.030 dB). The case is weak, because the other four seeds still give partially reproduced. The record says so.

**Found in this revision**
- **EEG results depended on the processor.** Different processors use different linear-algebra routines, and small rounding differences grew through the EEG processing. I fixed the routines, and two runs here then gave identical numbers. All EEG numbers are from the new run.
- **sub-018 explains the stride variability gap.** The verifier questioned my explanation, and it was wrong. This one recording's stored gait events cause the whole difference from the authors' file. Without it, `stride-variability-terrain` would be reproduced. I added a data check and a new finding rated `major`.

**Corrected or added**
- **Wording:** all 14 points on unsupported sentences are fixed in the notebook, record and README. This includes the 38-pair terrain result and the misread supplement passage.
- **Critical findings:** the verifier agreed with both. The gait-clock finding now says that 1.0.0 and 1.0.1 have one affected recording, and the notebook prints this.
- **Pipeline comparison:** pipeline D is now clustered under the claim's own seed, and the outcome is the same. The earlier clustering is still shown; under its first seed the result would be partially reproduced.
- **More fragile results:** some variants moved in the new run. The task effect is now significant in 5 of 12 variants. The interaction test as written is now also significant on the paper's 19 folders.
- **Reader question:** the verifier's remaining point on the claims file (the test level) was already asked. I updated its numbers.

**Not done**
- The IClabel, dipole and clustering steps are still not tested separately against the originals.
- More channels are rejected than in the paper (3.3 against 2 on average), and the cause is still unknown. This feeds every EEG result.
