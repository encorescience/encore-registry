All the verifier's round-2 points are fixed. The final `python tools/entry.py all entries/findley-2021` gives 0 errors and the notebook passes in 563 s. I checked every number quoted in the text against the final outputs. Nothing is committed.

**Outcomes:** none changed and nothing is under `proposed`. The verifier agreed with all 41, and the new analyses support every outcome as it stands.

**Why the p-values didn't match:** they were not left over from an old run. Sniff detection gave slightly different results on different CPUs. The 25 ms smoothing used `np.convolve`, which goes through OpenBLAS, and OpenBLAS rounds differently depending on the CPU. That moved peaks near the prominence threshold, about 0.05% of sniffs. I confirmed this by running the same signals under different `OPENBLAS_CORETYPE` settings. My run reproduced the numbers in the notes exactly, while the verifier's copy, run on another machine, did not. `findley.detect_sniffs` now adds up the window in a fixed order, which gives identical detections under every setting I tried. Every sniff number in the notebook and the record now comes from the final run.

**Corrections:**
- **fig3bc and fig3-sampling:** the p-values in the notes, results and round-1 responses are updated.
- **Minimum z:** the stated minimum of 2.12 belongs to the 2070 signal that matches no session's trials. The notebook now also prints the smallest z of the 26 signals actually used, which is 2.56.
- **Gap after errors (cell 33 and fig2c notes):** the median gap after an incorrect trial is longer in seven of nine experiment types, not all of them. It is about equal in mineral-oil and thresholding, and the 25th percentile is longer in all nine.
- **Cell 14:** now says the one copy filed as mouse 2054's interleaved session 3 is kept.
- **Cell 16:** now says mouse 2059 is missing 100:0 sessions 1 to 17, not 1 to 10.
- **Summary:** now says each copied signal matches the earliest session holding it and, apart from one weaker case, no later copy.
- **README, `entry.yaml` and the notebook introduction:** now say the dataset has 1121 files, 123 of which hold a copy of another session's trials table. They no longer say 1121 sessions.
- **Finding 3:** the z range is now 2.6 to 18.0.

**Added:**
- `assumed: true` on fig2c-omission-slower-tortuous, fig2d-duration-tortuosity-80-60 and fig2d-100-0-longer. Their deviations now say they assume `stop_time − start_time` runs from the initiation poke to the reward poke.
- **fig3a at 0.005 and 0.02 V:** the time-course pattern holds in 10 of 11 mice at both.
- **fig3-sampling at 0.005 and 0.02 V:** sniff rate and the fraction of sniffs above 8 Hz are still higher on 0:0 trials, and there is still no difference across gradients in the interleaved sessions. At 0.02 V the sniffs-per-second variant no longer differs (p = 0.80). In the all-folders variant, 1 of 27 gradient tests falls below 0.05. The result text and notes report both.
- **Round 2 under `verifications`:** all 41 claims with the verifier's reasons, and its review of critical findings 2, 3 and 5. It agreed with all three ratings, so they stay `critical`.

**Not done:**
- **`versions` / `fixed_in` on the findings:** they don't apply. The dataset has no other published version, and the draft holds the same files as 0.220125.2004 (cell 4).
- **`questions/findley-2021.yaml`:** I added nothing, because the verifier reported no place where the claims file misreads the paper.
- **One other `np.convolve` call:** it is in the fig2e cell. It averages 0/1 values, so CPU rounding doesn't change what it prints, and I left it.
