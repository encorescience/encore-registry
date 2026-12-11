The checker's result line: `claims/joshi-2023.yaml: 25 claims, 25 quotes, 25 statistical values, 0 problems`. It passed before and after my edits.

**Changes, by claim**
- **ed1-plant-validation**: the statement gives the two IQRs (0.016 s and 0.008 s), but `expected` didn't list them. I added them with the same one-frame tolerance, and the criterion now requires them.
- **fig1c-stepping-8hz**: the 7 to 9 Hz window for the theta peak had no source. It comes from the Discussion, paragraph 2; using it as a test is now marked as chosen.
- **ed2c-acceleration-theta-none**: this is a claim of absence, so it must be judged on one reading. It now uses the Methods reading (F2, Fa). I also noted that the Results sentence says "running speed and acceleration" while the ED2c legend is about theta frequency and acceleration.
- **ed2d-steps-theta-inbound-none**: it was judged under whichever reading made fig1e reproduce, which could be several. It now uses the Methods reading (F2, Fa), with the others shown.
- **discussion-steps-speed**: added the paper's "roughly linearly" to the statement. Noted that the Discussion cites Fig. 1e, while the stepping-speed plots are in ED2e.
- **ed3-trotting**: the ED3c legend doesn't say whether it plots peak and trough values or their lags. That is now named as open, and the zero-lag test is marked as a chosen proxy.
- **fig1e-steps-theta-outbound, fig2d-decode-modulation-outbound**: the per-rat thresholds (four of five, three of four rats) are not the paper's, which reports every rat significant. They are now marked as chosen.
- **ed4c-mua-modulation-outbound**: noted that "three of five rats" is the legend's own count of adjusted P below 0.05.
- **ed6c-phase-precession-similar**: this absence claim was judged "under the readings used". It now names one reading as an assumption: circular-linear correlation, with the dataset's cell-type label, or else a firing rate below 5 Hz. The 5 Hz cut is marked as a standard choice, not from the paper.
- **ed7-tjunction-inbound**: the paper doesn't state epoch counts for the ED7 T-junction tests, so the recorded n of 24 and 61 epochs were inferred. The n fields now give the rats only and say the epoch count is not stated.

All quotes, sources and p-values matched the paper. Every main finding has a claim, and nothing comes from outside this paper.

**Still open**
- The near-zero mean z-scores (0.27 and −0.13) have the protocol's default 10% tolerances (0.027 and 0.013). These may be tighter than the run-to-run spread of the shuffle null. I left them unchanged.
- I did not re-read the code repository. The code-derived methods in the opening comment are taken as the first writer reported them.
- Phase precession (ED6b,c) and step parity have no code and only partial Methods, so their criteria rest on stated assumptions.

**Ready**: yes. The checks entry is appended with `ready: true`. Nothing was committed or pushed.
