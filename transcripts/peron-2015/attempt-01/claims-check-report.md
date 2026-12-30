I checked the claims file against the paper and made five corrections in four claims. The file is ready for an attempt.

**Checker result:** `claims/peron-2015.yaml: 46 claims, 45 quotes, 18 statistical values, 0 problems`. This is the same before and after my edits.

**Changes, by claim:**
- **figs7-direction-stable:**
  - The tolerance on 97.8% was 2.2. The file justified this as a bound at 100%, but that bound only limits the upper side. I restored the protocol's 10% tolerance (9.8).
  - The paper prints 0.425 right after "the shuffled distribution" without saying whether it is that distribution's 5th percentile or its mean. I renamed the quantity and named both readings.
- **fig4d-sample-epoch-principal:**
  - The trial window ending 2 s after the reward cue came from the file, not the paper. It is now one of two named readings; the other ends the window at the response epoch as the data set marks it.
  - Figure 4C includes L4 axons (n = 3 mice) among the excitatory classes, so I added them where the data set holds them.
- **figs3d-neuropil-correction:** The statement said more neurons count as touch without neuropil correction. The legend gives no direction, so the statement now says that, and the direction stays a reading in the criterion.
- **results-di-magnitude-similar:** The paper doesn't say which touch neurons enter the rank-sum test. The test now uses the Methods' default 95th-percentile threshold, with the 99th percentile from the direction maps as a variant.

Everything else held up: statements, sources, statistics, expected values, the Figure 3 numbers, dataset assignments and coverage of the main findings. No claim comes from anything but this paper.

**Still open (recorded in the check entry):**
- No PDF renderer was available, so the Pearson r and p printed in Figures 8E, 8I and 8K remain unread. The order of the Figure 3D numbers (touch, mixed, whisking) is now confirmed against the Results values.
- Several qualitative claims are judged by decision rules the file sets, because the paper gives none. These are the stereotypy, salt-and-pepper, direction-tuning and anesthetized neuropil cutoffs, the reward-cue windows, the whisking-amplitude measures and the correlation-classifier readings.
- The encoding model's penalty scale, tent knots, kernel lags and fitted frames are not given, and they can change every class fraction. The attempt has to run every reading the file names for them.

I added the check entry dated 2026-12-08 with `ready: true`. Nothing was committed or pushed.
