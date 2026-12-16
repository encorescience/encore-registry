No outcome changed: fig8-human-putative-mc stays partially reproduced and the other 23 claims stay blocked (`data_missing`). The fig8 outcome now rests on different evidence, which round 2 should look at closely. The entry passes its check and its run (`python tools/entry.py all entries/obermayer-2018`, 0 errors). Every conclusion, the README and the attempt record match the numbers from that run. Nothing is committed.

**Fixes for the report's problems**
1. **Postsynaptic spikes:** windows in which the postsynaptic cell fires are now left out of the per-AP measure. H115_cell2 ch0 to ch1 drops from 9.858 mV to 2.750 mV for responses 2 to 5, against 1.490 mV for the first, so it still facilitates.
2. **Loop test:** the control is now eight averages triggered 15 to 50 ms before each AP, judged against their own SD. The H115_cell2 0→1→3 average fails it (z −0.87), so no time-locked IPSP remains anywhere. I added the raw spike-triggered average with the shift-predictor band, and the firing cell's AP times in every sweep.
3. **Interneuron proxy:** kept, and now stated as an assumption, since the same features occur in pyramidal cells.
4. **Cross-file matching:** H115_cell2 is no longer matched across its two files, because its channels disagree.
5. **Train frequency:** every sweep and channel's command is printed: all 1884 pulse epochs are 10 ms × 15, with no per-sweep increments or user lists. The 20 ms intervals come from sweeps where the cell skipped pulses, which rules out 50 Hz.
6. **Step protocol:** the epoch tables confirm epoch 2 is the step. Sag and rebound are now measured on steps down to −250 pA in every cell, the range both protocols share.
7. **`slow_psp`:** the search stops at 845 ms and flags responses cut off there; the dead code is removed.
8. **fig7 context values:** no longer set beside the paper's values or compared with Fig. 7.

**Effect on fig8**
- **Candidates:** 4 under the main thresholds, 6 lenient and 1 strict. None receives a facilitating input, and the lenient H114_cell1 candidate is gone.
- **New all-pairs table:** 13 of 80 pairs are connected and 2 facilitate. One of them drives H115_cell2 ch1 to fire, but that cell has no step recording, so its sag, rebound and accommodation can't be measured.
- **Why it stays partial:** each feature turns up somewhere in the recordings, but no single cell is shown to have all four, and there is no complete loop. The notes say plainly that reading the criterion as one cell carrying all four would give not reproduced.

**Outputs the verifier asked for**
- Example traces for every candidate.
- Per-sweep command and train tables, and the step epoch tables.
- The spike-triggered average plot.
- A per-sweep baseline potential plot and table (`ach-baseline-check`). It shows 14 of 40 cells drifting up by 3 mV or more within a file. Without labels that can't be told apart from a drug wash-in, so the three ACh claims stay blocked, with the reasoning in their notes.

**Record**
- **Round 1:** recorded under `verifications`. The verifier agreed on all 24 claims, and its reasons are given in its own words with my response to each.
- **Findings:** the H116_cell1 finding now also says its two files hold different cells. I added one new minor finding at the end, about the unlabelled baseline shifts.
- **Dependency:** I added matplotlib to `requirements.in` and re-locked.

**Not done**
- The verifier reported no misreading of the claims file, so I added no question to `questions/obermayer-2018.yaml`.
- The spike-triggered average still uses all of the firing cell's APs in a sweep, not only those during the train. The verifier didn't raise this, and the notebook lists the AP times so a reader can see it.
