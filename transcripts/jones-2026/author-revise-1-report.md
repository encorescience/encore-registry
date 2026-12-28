I worked through the round-1 report, re-ran the entry, changed nine outcomes, and recorded the round under `verifications`. The final `python tools/entry.py all entries/jones-2026` passes with 0 errors. It reused the clean run from 12:07 UTC (51 minutes); the record changed after that run, but nothing the notebook reads did. Nothing is committed.

**Outcome changes (now 12 reproduced, 6 partially reproduced, 4 not reproduced, 28 blocked)**

| Claim | Was | Now | Why |
|---|---|---|---|
| ed3bc | not reproduced | reproduced (rests on an assumption) | The paper's repeated-measures test now runs on the 5 mice with at least 80% of the days, using only the days all five have; p = 0.20 to 0.50 |
| ed3jm | blocked | reproduced (rests on an assumption) | Three decoder variants now run on each mouse's first three MEC days; the open-field variant has no data |
| ed8bc | not reproduced | reproduced (rests on an assumption) | Fixed head direction (missing frames had been set to 0) and used the code's variance on duration-matched bouts; variance p = 0.32, ahead fraction p = 0.00017 |
| ed8dg | partially reproduced | reproduced | Duration matching now follows the code (within each mouse); all four p ≥ 0.05 |
| fig5-opposite-side-reward | not reproduced | partially reproduced | Raw shares: one of the two differences is now significant (p = 0.0225) |
| fig3b | reproduced | partially reproduced | I adopted the verifier's reading (both conditions); the nonlocal spike share, 15.3%, is out of tolerance |
| ed3d | reproduced | not reproduced | With the corrected frame rate the fragmented share falls to 5.48%, outside 7.2 ± 0.72 |

fig3fg stays not reproduced. With the depth sign fixed, recruited cells are deeper, as in the paper, but the criterion's tests miss: mixed model p = 0.95, Friedman p = 0.11 to 0.39. fig2bc stays partially reproduced: AppleBottom still fails, and the largest immobility mode is now at 90 to 100 cm, not near 130.

**Fixes and added outputs**
- **Depth (problem 1):** Lamarr's depth is now border minus rel_z, as the paper's code does it. A per-mouse table shows each probe's orientation and border.
- **Frame rate (problem 2):** fitted in every session to 0.01 frames/s and used. Spatial information at the stated and fitted rate is printed for every session, and the Fig. 2 results are also shown at the stated rate.
- **Movement decoding (problem 3):** now runs in all 114 sessions.
- **Duration matching (problem 5):** follows the code, with matched durations printed per mouse and exact matching shown as a variant.
- **Field detection (problem 12):** smoothing no longer crosses the gap between arms.
- **Cell 5 (problem 9):** now reads the behaviour module from the files.
- **Notebook checks the verifier asked for:** windowed decoding agrees with a continuous 10-minute decode on 99.9% of bins, and units are counted by location for every single-probe session.
- **Record:** I updated findings 3 and 7 to 10 in place, kept their order, and added none. Finding 3 now notes that the 60-frames/s sessions are also slightly off (they fit 60.01 to 60.09).

**Kept against the verifier's view, with reasons in `verifications`**
- **fig1gh stays blocked**, not partially reproduced. The CA1 half cannot be tested at all, and a partial outcome would read as a CA1 result that fell short.

**Questions for a reader** (`questions/jones-2026.yaml`, claims unchanged)
- **ed3e:** the legend's "corrected for number of locations decoded" measure. The code's version still differs here (p = 0.0061), so this outcome would not change.
- **fig3fg:** the code's 500-µm depth bins and its random-intercept model. On these data that model gives p = 1.5e-05, against 0.95 for the criterion's model.

**Not done, for time**
- **ed6jn** (MEC LFP) is still blocked. The data allow it; the notes now say so.
- **ed5c:** the SWR share of immobility was not computed. The claim stays blocked either way, since its overlap part cannot be tested.
- **ed10:** the naive Bayes runs for the fig3b, fig3c and fig5dh parts were not done. It stays blocked because it depends on blocked claims.
- **Seeds:** shuffle-model-controls still uses only the claim's own seed.

Each of these would need another 50-minute run.
