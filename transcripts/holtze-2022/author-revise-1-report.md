Round 1 is recorded and the entry is ready for round 2. The verifier agreed with all 22 outcomes, and none changed: 20 reproduced, 1 partially reproduced (`fig2b-group-hyperparameters`) and 1 not reproduced (`fig5-gain-isc-correlate`). The full clean run passed in 48 minutes, `entry.py check` gives 0 errors, and every number from the first run came out the same. Nothing is committed.

**Corrected**
- **Late block markers:** the first version said nine block markers in four Jaeger recordings sat on the last sample. They lie exactly 54 ms after it, which is the Methods' Jaeger delay. I corrected the text and the finding.
- **Delay assumption:** those markers are direct evidence that the archived Jaeger markers already include the delay correction. For the Holtze study only the beep response supports this, so the outcomes that rest on it stay marked `assumed: true`. The two conclusions that depend on it now say so.
- **Other conclusions:**
  - Figure 5 is now called a failure to recover the correlation, not evidence that there is none.
  - Figure 2D says p < 0.001 holds in three of the five seeds.
  - The cap EEG claim says its component count for the other condition is an interpretation.

**Added at the verifier's request**
- **Beep responses:** a plot per study with standard errors.
- **Chance levels:** the code's filter order now has its own, with the same result under all five seeds. The sum-score levels are printed too.
- **Artifactual channels:** the share of bad windows is printed for each flagged channel. Three channels in three participants are flagged in every draw, the same count as in the paper, though the paper does not name its three.
- **Figure 5:** a per-participant table. The change in the correlation between versions is spread over many participants.

**Not done**
- **Octave comparison:** its output is not printed, because Octave is not in the entry's locked environment. The text now says which functions it covered. A new check shows the decoder's correlations match a direct computation to about 1e-12 for all 36 participants.
- **Alignment control:** its limit for 14 participants stays as already disclosed.
- **Main figures:** the text under `paper/` does not include them, so I could not supply them.
- **Reader questions:** none were added, as the verifier found no misreading in the claims file.
- **Critical findings:** no finding is rated `critical`, so round 2 has none to review.
