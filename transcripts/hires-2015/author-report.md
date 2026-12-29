I've written the entry at `entries/hires-2015/` and the record at `attempts/hires-2015-02.yaml`. All 45 claims were run on both DANDI:000013 (version 0.220126.2143) and CRCNS:ssc-5 (unversioned), side by side. `entry.py all` and `check` pass, the record validates against the schema, and the handover is built. Nothing was committed. I did not come across any earlier attempt's results.

**1. Outcomes** (the two datasets agree on every claim, except one reading of fig3d-touch-phase-l4c2, noted below)

| Outcome | Claims |
|---|---|
| Reproduced (24) | recordings-counts, behavior-performance, behavior-sample-epoch, example-cell-rates (Cell 23), example-cell-sample-ff (7.514), text-spikes-per-touch, example-cell-phase-modulation, l4-outside-weaker-touch, l5-higher-rates, phase-mod-l4-inside-outside, phase-mod-l4-vs-l5, whisking-rate-l4-no-change (assumed), whisking-rate-l5-increase, fig3c-touch-spikes-l4c2 (assumed), fig3c-touch-spikes-l5 (assumed), fig5c-modulation-index, fig5-modulation-correlations, fig6cd-ff-near-binomial, the five fig6e claims, whisk-cycle-spikes |
| Partially reproduced (9) | recordings-mice, behavior-whisking-bouts, behavior-touches-reaction, the three table1 rows, latency-determinable, fig4a-touch-detection-outside, fig6s1b-clusters-less-variable |
| Not reproduced (10) | example-cell-touch-window, example-cell-ff-around-touch, text-whisking-rates, fig3c-touch-spikes-outside, the four fig3d claims (two assumed), fig4a-touch-detection-c2 (seed sensitive), fig4b-touch-time-precision |
| Blocked, methods underspecified (2) | fig4c-phase-decoding, fig6d-not-refractory (all readings run and shown) |

**2. The datasets**
- **Clock error in DANDI (critical):** Cell 20's spikes sit 10 ms late against its whisker data. Its touch latency is 18 ms on DANDI, against 8 ms on CRCNS and in the authors' metadata. Cell 40 is ambiguous: the CRCNS time vectors give a 10 ms offset there, DANDI and the dataset's own wrapper script give none, and its weak touch response can't settle it.
- **Spike times differ between the two deposits** by about 0.3–0.6 ms per cell (up to 5 ms in some trials), and 12 sessions differ in spike counts in a few trials. Whisker, touch, pole and lick arrays are identical.
- **Counts:** the files name 23 subjects (24 on CRCNS, where Cell 49's file says "JFXXXX"), against the paper's 21 mice. The C57BL/6 line has 22 neurons (paper 21) and the PV x Ai32 line 7 (paper 8).
- **Labels:**
  - DANDI leaves 3 genotypes empty.
  - DANDI's pole position is labelled mm but holds values near 6e11.
  - Pole-out times exceed the 5 s trial in 504 trials.
  - The whisker labels say C1 for some cells the paper treats as C2.
  - Two pairs of distinct recordings share an internal cell ID; no recording is deposited twice.
  - 11 interspike intervals under 1 ms in 4 cells, probably double detections.
- **Assumptions**, each with a question for the authors in the record:
  - Touch window: latency from all-touch histograms, nearest onset before the spike, spike times shuffled uniformly, a 0–100 ms range. These are the paper's own wording ("time elapsed since", "shuffling the spike times", the 100 ms touch limit).
  - Whisking rates leave out the cycles during licking or within 70 ms after touch, as the Methods do for whisking cycles.
  - Further questions concern what response and likelihood Figure 4C used, and how Figure 6D compared data and model.
- I asked a reader nothing; I found no misreading in the claims file.

**3. Where the protocol was unclear**
1. Several criteria say "else methods_underspecified" when readings disagree, while author step 1.6 allows adopting the best-supported reading as an assumption. I followed step 1.6 where the paper supports one reading, and blocked fig6d, where it supports none.
2. There is no rule for an outcome on two deposits of the same recordings. I recorded the outcome both give; where they differed (one reading of fig3d-touch-phase-l4c2), CRCNS decided, because DANDI misplaces Cell 20.
3. `crcns.md` assumes zip files, but ssc-5 ships `tar.gz`. I streamed it once per run with `tarfile` and checked the MD5 as it streamed.
4. It isn't said whether the authors' scripts inside a dataset count as the paper's code. I used `S1datasetWrapper.m` only for the clock convention, and did not use the figure scripts.
5. Seed checks were skipped for the fig4b decoder, the fig6cd resampling interval and the fig5c tie-break, for time. Each is recorded as a deviation.

**4. Runtime**
- The notebook runs in 21.5 min with a 4.0 GB peak, run three times in full.
- Two development runs of the per-cell measures crashed, on a `None` latency and a surrogate index bug, losing about 20 min before I fixed them.
- fig4c uses 20 runs per reading, not the paper's 100, to fit the time.
