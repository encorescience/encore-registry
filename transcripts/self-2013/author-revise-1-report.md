I've revised self-2013-01 for round 1. No outcome changed, and the verifier agreed with every outcome in round 1, so there are no disagreements to record. The final `python tools/entry.py all entries/self-2013` passed with 0 errors; the notebook ran in 786 s, and the record and notebook text match its numbers.

**Outcomes:** unchanged. 10 reproduced, 3 partially reproduced, 9 blocked (7 for missing data, 2 for underspecified methods).

**Fixes and added outputs, by report point:**
- **B1, the CSD latency bug:** fixed. `trace_latency` now times the first crossing of the threshold from below. A second timing rule, `peak_latency`, times the crossing into the trace's maximum. The paper only says "reached 33% of the maximum", so the notebook shows both, lists every crossing, and prints the 1.0 mm trace sample by sample from 90 to 125 ms.
  - At 1.0 mm the trace starts above its threshold and crosses it six times. The first crossing is at 15.9 ms; the crossing into the maximum is at 105.0 ms, which is within tolerance and inside a significant sink cluster.
  - fig5a still stays partially reproduced under both rules. The paper's trial resampling can't be run, and the criterion counts a test on the substitute null as partial. The recorded layer-1 latency is now 105.0 ms.
- **B2, the latency fitter:** all four outputs it asked for are added:
  - fits with Gaussian widths of at least 10 ms, and with Gaussian means of at least 40 ms;
  - each also with poor fits (adjusted r² below 0.5) left out;
  - a recovery test;
  - a figure of eight example fits.

  The recovery test adds a known time course to each trace's own pre-stimulus noise. It recovers the true latency within 10 ms in only 20 of 165 centre traces and 22 of 96 edge traces, under any bounds. These known traces fit with the same median r² (0.3 to 0.4) as the real ones. No variant reproduces the Figure 6C findings, so the three fig6c claims stay blocked, now with this evidence behind the block.
- **B3, the CSD sign:** the notebook now prints the CSD passage of the data descriptor. Its formula text is garbled and it states no sign convention. It also gives the voltage in µV where the paper gives mV. The fig2e notes now say that the sink's polarity follows from the sign assumption, so the data test only its place and time.
- **fig5b:** the early sink is a cluster of 7 samples (statistic 17.9, p = 0.97), below the 10-sample size threshold. Under the assumed sign, the significant cluster in the claim's depth band from 69.6 ms is a source where the paper has a sink; the notes and conclusion now say so.
- **B5 and B6:**
  - The fig2e per-monkey breakdown takes the monkey from the data's monkey column, not a hard-coded penetration cutoff, with a printed check (penetrations 1–32 are S, 33–46 E).
  - fig2c has a variant without the 6 site latencies below 30 ms. It gives F(3, 118.6) = 101.3 with the same pattern.
- **Other files:**
  - I added `pypdf` and `matplotlib` to `requirements.in` and re-locked. No existing package versions changed.
  - I updated three findings (7, 8 and 9, the questions for the paper's authors) and the README, and set the runtime in `entry.yaml` to 14 minutes.
  - Round 1 is recorded under `verifications`, with the verifier's reasons in its own words.

**Not done:**
- No question was added to `questions/self-2013.yaml`, because the verifier found no misreading of the paper in the claims file.
- Three things can't be checked with these data, as the report itself says: the depth alignment (its checkerboard CSD isn't deposited), the 13 extra monkey-S centre sites (383 vs 370), and the trial-resampling null.
- Nothing was committed, as instructed.
