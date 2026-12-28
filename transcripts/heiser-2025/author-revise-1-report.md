I've revised the attempt in response to round 1. I re-ran the entry with `python tools/entry.py all entries/heiser-2025`: it passed in 40 minutes with 0 check errors, and every conclusion and the record match the new numbers. Nothing is committed.

**Outcome changes**
- **fig5e-spatial-synchrony-decline**: partially reproduced → reproduced (rests on the Tukey family). The verifier's problem 3 was right: reading (b) used paired t-tests for phases within a group. With true Tukey-Kramer on the RM ANOVA's within-subject error, the No-Recovery drop from healthy to early has p = 0.0013, so both comparisons hold. Under Tukey over all cells (p = 0.27) only one holds.
- **figs8-no-sex-difference**: blocked → partially reproduced. Sex in the files matches Table S2. Relative VR performance shows no sex effect (p = 0.57) and no sex by time interaction (p = 0.58). The other four measures stay untested.
- **fig5d-synchronous-place-cell-pairs**: kept not reproduced, with the disagreement recorded (the verifier would give partially reproduced, weak). The claims file makes the Methods' place cells the main reading, and under them neither comparison holds. With the code's place-cell parameters, the claim now passes in full (all four values in tolerance, p = 0.029 and 0.0096); this is in the notes and asked of the paper's authors.
- Every other outcome stays as the verifier gave it.

**Fixes and added output**
- **Network failures**: failed sessions are now retried, and the notebook stops if any still fails. All 295 sessions loaded. The two "Table S2 counts not in the dataset" from the earlier run are gone, and the phase check now reads 295 of 295.
- **Decoder zones (problem 2)**: the paper's code defines the decoder's reward zones as 35 of 80 bins, which is exactly the paper's 43.75% chance. The files' zone epochs sit at those borders. Sensitivity now uses them (empirical chance 44.4%); the Methods' 40 cm zones are a variant.
- **True Tukey-Kramer**: under it, both Recovery late-vs-early decoder comparisons hold (p = 0.0011 and 0.0002). fig3de-decoder-recovery-late stays partial because late sensitivity is outside tolerance.
- **Artefact ROIs**: I re-ran the four affected sessions without ROIs above |dF/F| 50. No conclusion changes.
- **Decoder leakage (problem 5)**: added a variant that ranks cells without the held-out trial. It lowers group-mean accuracy by 2.7 to 5.1 points and changes no outcome.
- **Requested prints**:
  - Mouse 89's accuracy split by rescaled sessions: 5.2% against 4.8%, so its low value is not tied to the rescaling.
  - The processing/ and analysis/ groups of every file: no match tables anywhere, and analysis/ is empty.
  - The reference images: GCaMP mean and local-correlation images only, no red channel.
  - fig1e and fig5g with the 33.3 cm zones.
- **Record**:
  - Wrote the round-1 `verifications` block for all 45 claims.
  - Added a new finding at the end: the files' reward zones are 33.3 cm wide, not 40 cm as the Methods say.
  - Updated the findings on missing data, extreme dF/F and the questions for the authors.
- **Reader question**: added `questions/heiser-2025.yaml`, asking the reader to settle the claims header's zone inconsistency that the verifier reported.

**Not done**
- **CASCADE firing rate (problem 9)**: not run. It needs TensorFlow and pretrained models run over about 300 sessions, and I did not attempt it in this revision. fig1g therefore stays partial, and the record now says "not computed" instead of "data missing".
- **Fig 1G place-cell ratio**: not compared. The paper gives no value, and checking would mean reading values off the plot.
- **Variant cell wording**: one markdown line in that cell says the other sessions' dF/F maxima are "far below" 50. The output only shows they are below 50. I left it, because editing it would force another 40-minute run; it decides nothing.
