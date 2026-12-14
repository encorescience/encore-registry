I've revised the attempt for every point in the round-1 report. The final run of `python tools/entry.py all entries/hires-2015` passed in 28.5 min with a 4.0 GB peak, and its outputs match the previous full run exactly. `check` reports 0 errors and the handover is rebuilt. Nothing was committed.

**What changed in the outcomes** (now 21 reproduced, 8 partially reproduced, 3 not reproduced, 13 blocked):
- **Now blocked, methods underspecified, because the readings disagree** (the criteria say to block in that case, as the verifier pointed out): `whisking-rate-l4-no-change`, `fig3c-touch-spikes-l4c2` and `fig4a-touch-detection-c2`. I withdrew the assumptions I had used to pick one reading.
- **`example-cell-ff-around-touch` is now blocked.** I ran the per-group touch reading that had been skipped. Over all pooled touches no cell matches, but one group of Cell 11 matches under 2 of the 4 groupings, on both datasets.
- **Blocked because they depend on a blocked claim** (protocol step 1.5): `fig3c-touch-spikes-outside`, `fig3c-touch-spikes-l5`, all four `fig3d` claims and `fig4a-touch-detection-outside`. Each claim's notes give what every reading produced; several fail under every reading.
- **Kept, with the verifier's disagreement recorded:**
  - `recordings-mice`, `behavior-whisking-bouts` and `latency-determinable` stay partially reproduced, since some of their expected values match and the criteria give no rule for that.
  - `fig4c-phase-decoding` stays blocked, since its criterion says "else methods_underspecified".

**Fixes, and the outputs the verifier asked for:**
- **Phase window (problem 2):** each spike is now indexed to the preferred phase of its own whisk cycle. The notebook counts the spikes that fall outside every cycle (148 to 152 in L4 C2; the old rule had counted 2 to 4 of them).
- **Figure 4A detector (problem 4):** the time point is now chosen on the training half, with 50 repetitions per population size.
- **Figure 4C decoder (problem 3):** it now trains and tests on separate halves of each neuron's whisk cycles, with 100 runs. No reading then reaches 76% correct at any phase difference; the best is 0.56 to 0.59.
- **Touch groups (problem 5):** group size is now 20% rounded down. The fifth group still always fails, because it holds the leftover touches.
- **Refractory model (problem 6):** the per-group reading of `fig6d-not-refractory` now runs. It holds under 8 of 8 combinations on DANDI and 6 of 8 on CRCNS, but the pooled reading stays mixed, so the claim stays blocked.
- **Minimum ISI (problem 7):** also shown without intervals under 1 ms. This does not explain the gap: the L5 median becomes 1.6 or 1.5 ms, against the paper's 2.7.
- **Phase modulation depth (problem 1):** each cell's depth is now shown beside that of an untuned cell with the same spikes, plus two bias-corrected tests. `phase-mod-l4-vs-l5` stays reproduced on the criterion, but with the main phase mask the corrected tests fail; with the looser mask the cells with at least 30 spikes hold. The notes say this.
- **Other added outputs:**
  - a check of whether each event variable marks onsets or durations;
  - which cells lack a modulation depth, touch groups or a baseline rate;
  - the example cell's spikes per touch under every window reading.
- **Corrected text:** the intro table entry for fig4c, the trialRange description, all stale section descriptions, the conclusions, the summary and the README.

**Other additions:**
- I created `questions/hires-2015.yaml` with three questions for a reader: the cutoff rule, the touch-group size, and the latency search window.
- I added two findings asking the paper's authors about Figure 4A and Figure 6B, at the end of the list so the existing numbers still point at the same findings.
- Round 1 is recorded under `verifications`.

**What I did not do:** I did not correct the 10 ms spike shift of DANDI Cell 20 (problem 8). The files are tested as deposited, the CRCNS results beside them show the effect, and finding 1 reports it. The two short seed checks noted in the record were not added.
