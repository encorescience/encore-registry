I've revised the attempt for every point in the round-1 report, re-ran the entry and recorded round 1 under `verifications`. `python tools/entry.py all` passes all three notebooks: about 23, 16 and 12 minutes. `check` reports 0 errors and the handover is built. Nothing is committed.

The record now has 21 reproduced, 8 partially reproduced, 5 not reproduced and 3 blocked, out of 37 claims.

**Outcomes that changed**
- **fig1e-added-latency**: reproduced → partially reproduced. I now read Events.nev for sessions 2 and 3 from the raw archives, streaming each up to that file (about 17 min). Pooled over all 2123 detections, the median is 1.000 ms, which is within tolerance. The 95th percentile is 1.750 ms, below the tolerance. 98.5% of detections are within 2.2 ms.
- **run2-bursts-at-reward**: reproduced → partially reproduced. I placed the 975 bursts with no position using the tracked positions just before and after them. Most are at the central platform, and only 0.497 of all RUN2 bursts are at a reward platform.
- **fig2bd-detected-bursts-higher-scores**: partially reproduced → reproduced. The random model now draws as many bursts as were detected (1632), pooled or per epoch. Under both, all five measures fall below both bands under all five seeds.
- **figs5-thresholds-tradeoff**: partially reproduced → reproduced, resting on an assumption. Under the new main split reading, 16 of 16 correlations have the stated sign. The deciding one, FDR along the MUA sweep in RUN2, is essentially flat (rho -0.021), and the other three readings give 15 of 16.
- **Four Figure 6 claims**: blocked → tested in a new notebook, `subsampling_ciliberti_2018.ipynb`. It covers 579 subsets under five seeds on the full threshold grid. I added numba to the requirements to score the grid fast, and checked it against the existing playback at 286 grid points with no differences.
  - fig6a-tetrodes-improve-detection: partially reproduced. The rise from 10 to 14 tetrodes is smaller than from 1 to 10.
  - fig6a-latency-and-nonburst: reproduced, resting on reading the REST bound as the median per size.
  - figs6-1-sensitivity-drives-mcc: reproduced.
  - fig6bc-run-decoding-weak-predictor: partially reproduced. The correlation between run decoding error and MCC is about -0.65, not below 0.5 as the criterion requires.

**Other fixes and additions**
- **Detection times**: hits are now the TTLs in all sessions. This gives exactly 1854 hits inside bursts and Table 2's latencies to the hundredth.
- **Split rule**: it now compares the bias max itself, as the Methods say. Comparing the score, as the code does, is a variant. Joint fractions under the four readings are 0.140, 0.381, 0.135 and 0.194, none near 0.258.
- **Arm bins**: arms taken from the deposited content nodes change only 5 of 3506 labels, so they don't explain the label mismatch.
- **Archive listings asked for**: no stress-test files in the Falcon archives, and Events.nev is in the preprocessed archive for session 1 only.
- **Burst rates**: also computed over the `info.yaml` epochs (15 of 18 within tolerance). The outcome rests on the recorded-time reading (18 of 18).
- **figs5-3**: added a variant with the MUA SD scaled for 20 ms bins. The results are unchanged.
- **Corrections**: I fixed the misleading reading (b) label for run2-false-positives-moving and updated the split-rule question to the authors. I added one minor finding: sessions 2 and 3's Events.nev is only in the raw archives.

**Disagreements I kept**
- replay-fraction, fig4b-for-fdr, fig4b-unbiased-measures-above-chance and table4-run2-lower-mua stay partially reproduced; the verifier would give not reproduced. Their criteria have no rule for a partial outcome, so I applied the protocol's general "holds only in part".
- figs5-3-window-tradeoff stays reproduced; the verifier would give partially reproduced. The criterion only asks for positive correlations under one reading, and that holds under both SD scalings, though the MCC correlation is weak.

**Not done**
- **fig1c and fig1d**: still blocked. I didn't reimplement the compressed decoder because the time went to the Figure 6 claims.
- **Questions file**: nothing added, since the verifier reported no place where the claims file misreads the paper.
- **`entry.yaml` runtimes**: they read 25, 46 and 13 minutes against about 23, 16 and 12 in the final run. I left them because editing the file after the run would have made the executed copies stale.
