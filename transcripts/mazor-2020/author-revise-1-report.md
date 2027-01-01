The round 1 revision is done: one outcome changed, and the verifier's other 37 outcomes agree with mine and stay as they were. The final clean run and `check` pass, the conclusions match the new numbers, and nothing is committed. The totals are now 29 reproduced, 4 partially reproduced, 5 not reproduced and 0 blocked.

## Outcome changed
**`switch-against-repeat`: reproduced → partially reproduced.** The verifier was right that the pairing code was wrong: it split "signal present" trials by grating orientation.
- **Result:** with pairs formed by category, FPl gives t(34) = 1.60, p = 0.12 (paper: 2.03, 0.05), and the other four regions show nothing.
- **Readings:** all four readings in the criterion now give the same outcome. It still rests on an assumption, because the paper names no model.
- **Authors' own values:** I also paired the authors' own single-trial values from their repository. None of the pairings gives their printed t, so how they formed pairs stays open.

## Added
- **Missing readings:** the switch test now has the voxel-mean, slice-timing-first and authors'-physiology readings.
- **Runs with an unsettled clock:** every model is refitted without those six runs. No main outcome changes, but the one surviving quadratic cluster disappears, and several near-threshold results move.
- **Field-map direction:** tested in all 42 participants, and the direction used fits best in every one.
- **Other checks requested:**
  - overlays of the worst normalizations
  - overlap with the authors' pre-SMA cluster, and region tests in this entry's own cluster
  - the authors' settings, participants, runs and code lines, printed from their files
- **Attention model:** over 100 more seeds, its yes/no difference is significant in only 58, though always in the same direction.

## Corrected
- Conclusions now say which outcomes depend on the reading, and that two failures (`rtpj-confidence-by-response` and `wholebrain-quadratic-detection-clusters`) may reflect the missing physiological recordings.
- One conclusion reported two significant correlations where the output shows one.
- **New minor finding:** the readout time is missing in 10 runs and inconsistent within 28 participants. I kept the most common value for everyone; the two values differ by 7%.

## Questions for a reader
Both are in `questions/mazor-2020.yaml`:
1. Should the switch criterion say "same stimulus category"?
2. Should note M5 on the event clock change? It holds for only two participants.

## Not done
- **No refit with the other readout time:** nothing in the dataset says which value is right.
- **Cluster regions still come from the authors' maps:** no cluster in the main analysis holds a printed peak. The text now says tests in those regions are not independent of how they were selected.

The clean run took 63 minutes: 18 for the behaviour notebook and 45 for imaging.
