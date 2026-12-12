No outcome changed. The record still has 2 reproduced, 3 partially reproduced and 40 blocked. I re-ran the entry with `python tools/entry.py all entries/gonzalez-suarez-2022` and it passes (0 errors, 287 s). Every conclusion matches the new outputs.

**Problem 1 (A = 6 against A = 2) is settled.** The verifier couldn't open the supplement, so I rendered Figure S1A-B and added a cell that prints each PD curve's peak and the velocity where it reaches 0, for both A values and three spatial filters. Read by eye, Figure S1A peaks near 110, 80 and 70 deg/s and reaches 0 near 340, 225 and 175. S1B reaches 0 near 250, 220 and 200. The model with A = 6, and either no filter or the code's filter, gives:
- peaks at 110, 80 and 70;
- PD reaching 0 at 350, 220 and 180, and at 250, 220 and 205.

With A = 2, PD stays above 0 at 500 deg/s for most curves, and the Methods' Gaussian filter puts the peaks at 70, 55 and 45. So the paper's figures used A = 6, and they also show PD at 0 at 500 deg/s. Figure S1D matches this attempt's isolated-point result: varying tau_inh leaves the PD curve unchanged. This supports the partial outcomes and needs no proposed change.

The earlier question for a reader asked whether the figures show PD above 0 at the fast end, and S1A-B now answer that. I rewrote it in `questions/gonzalez-suarez-2022.yaml` to ask whether the criterion misreads "stronger responses to fast PD motion" by testing it at 500 deg/s. I also updated findings 10 and 13: the published code, with A = 2, does not reproduce the figures, and S1A-B show the nearly unfiltered model.

**Fixed the sentences the outputs did not support:**
- **Where PD reaches 0:** now 350, 220 and 180 deg/s for tau_exc and 250, 220 and 205 for tau_inh. Cell 24 prints these, and I corrected them in the conclusions, notes and round-1 responses.
- **fig1d extra zeros:** cell 19 now prints where they lie (460 to 475, 345 to 355 and 275 to 285 deg/s), which replaces "above 280".
- **Autocorrelation spacing:** cell 9 prints it, and cell 10 and finding 6 now say about 130 frames (10 s at 13 Hz), not 260.
- **Finding 2:** cell 13 now shows that both files of all 18 pairs share the session start time, and prints the paths of the same-label pair.
- **Draft version:** the first data-check cell prints each version's asset count and size; the draft and 0.220805.1724 match (1278 assets, 745311363665 bytes).
- **Tm3 cac-RNAi labels:** finding 5 and the figs4-cac-speeds notes now list Tm3_ArcLD_CacRNAi as well.

**One addition to an outcome:** fig1d-pure-delay-peak is now marked `assumed: true`, with a deviation explaining that under A = 6 its 75 ms result depends on taking the centre of the run of zeros. The verifier pointed out it wasn't marked; the outcome stays reproduced. The conclusion, summary and README now say this.

**Recorded:** round 2 is under `verifications` with all 45 claims (the verifier agreed with each) and the two critical findings, 2 and 3. The verifier agreed both are critical, so I kept those ratings. I gave no `versions` or `fixed_in` because no later version of the dandiset exists.

**Not done:** Figure 1J is in the main text, which I only have as text, so I compared against Figure S1A-B, not Figure 1J. Nothing was committed.
