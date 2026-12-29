I've worked through the round-1 report. One outcome changed: fig6a is still blocked, but now as `data_missing` instead of `other`, as the verifier gave it. The verifier agreed with every other outcome, and none moved after the re-run. The entry passes its checks and its full run (155 s, no errors), and the round is recorded under `verifications` with the verifier's reasons and my responses.

**What changed in the analysis**
- **fig4 (EPSC facilitation and depression):** The verifier was right that stimulus detection picked the artefact's trailing edge. That put base reading (a) inside the artefact, and it is where the earlier passing ranking under (a) came from. Detection now finds the leading edge; it sits 13 samples after the protocol's train epoch in every file, and a synthetic test in the notebook checks it.
  - The responses arrive 3.5 to 8.1 ms after each stimulus. At 200 Hz the stimuli are 5 ms apart, so the fixed window gave each response to the next stimulus. I added a second window centred on each cell's response.
  - All four readings (two windows, two bases) give partially reproduced, with the ranking failing under each.
  - "Strong" facilitation is not supported. Under the 3 SD signal-to-noise rule the verifier asked for, facilitation fails at 200 Hz with base (a). That rule is shown as a variant only, since the paper names no exclusion.
  - With correct onsets, Subject06 turns out to hold real EPSCs of 25 to 60 pA, so it stays in.
- **eFEL:** the missing half-widths came from passing it the whole sweep instead of the 2 s step. With that fixed the half-width is 0.80 ms, still outside 0.98 ± 0.14. The eFEL version (5.7.34) and its reason for each missing value are now printed.
- **ISI peaks:** adjacent bumps from bin noise are no longer counted as separate peaks. The 7-cell subset is labelled as not counting towards the outcome.
- **supp-table45:** values are now counted within a single reading, not pooled across readings. The best is still 6 of 9.

**Output added at the verifier's request**
- Passive properties: the averaged transients with both fits, a 30 ms charge window and the end-of-pulse steady state, all still 1 of 4 within tolerance. Also the amplifier settings stored in each IV file: no capacitance or series-resistance compensation is recorded, so whether it was on cannot be told from the files.
- Spike counts at -20 mV, -30 mV and by rate of rise. The -20 mV rule misses no spike in the cells used.
- The holding command of each gap-free file.
- For each EPSC train: a plot with its windows, the first EPSC against the noise level, and Subject14's holding currents with its first train alone.
- The whole data descriptor, and the ModelDB 2018019 file list read at the pinned commit.

**New in the record**
- A minor finding: Subject04's spikes shrink from about +5 mV to about -21 mV, a minute before its EPSP sweep, and nothing in the files marks this. This degraded recording is why the -30 mV threshold was needed for fig6b.
- A question for the paper's authors on how EPSC peaks were assigned to stimuli at 200 Hz.
- ModelDB is listed under `inputs`.
- The verifier's note that the claims file misreads the Figure 6B legend (it describes one example cell) is now a question for a reader in `questions/rizza-2021.yaml`. The claim itself is unchanged.

**Not done**
- I did not run the single ModelDB model for model-matches-fi. The criterion compares the mean of the paper's four models with the recordings, and nothing says this one model is among the four.
- The seven morphology and circuit claims stay blocked as `other`, not `data_missing` as the verifier gave. The claims file marks them as data held elsewhere, and the registry's check does not allow `data_missing` on such claims. This disagreement is recorded.

Nothing is committed, as instructed.
