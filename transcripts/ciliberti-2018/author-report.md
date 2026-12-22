The entry is written, locked and checked (0 errors), and both notebooks run clean from a fresh environment. The handover files are in `executed/ciliberti-2018/handover/`. Of the 37 claims, 18 are reproduced, 8 partially reproduced, 4 not reproduced and 7 blocked.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| reference-burst-counts, reference-burst-durations, table1-bursts-per-epoch | reproduced |
| run2-bursts-at-reward | reproduced (only bursts whose start has a tracked position) |
| online-hits-in-bursts, fig2a-detections-after-onset, table2-out-of-burst-rate, run2-false-positives-moving | reproduced |
| content-accuracy, table2-content-accuracy-per-epoch | reproduced |
| fig4cd-detection-latency, latency-replay-bursts, latency-long-bursts, table2-latency-per-epoch | reproduced |
| fig1e-added-latency | reproduced (session 1 only, assumed) |
| fig4b-sensitivity-specificity | reproduced (assumed) |
| figs5-3-window-tradeoff, figs1-3-run1-decoding, figs6-2-mua-sharpness-separation | reproduced |
| replay-fraction, fig2bd-detected-bursts-higher-scores, fig4b-for-fdr, fig4b-unbiased-measures-above-chance, figs5-thresholds-tradeoff, table4-run2-lower-mua | partially reproduced |
| table1-replay-per-epoch, table3-performance-per-epoch, table4-rest-suboptimal, figs5-accuracy-latency-unaffected, figs1-4-few-laps | not reproduced |
| figs1-2-stress-test-scaling | blocked: data_missing |
| fig6a-tetrodes-improve-detection, fig6a-latency-and-nonburst, figs6-1-sensitivity-drives-mcc, fig6bc-run-decoding-weak-predictor | blocked: too_large (about 68 min estimated) |
| fig1c-compression-run-decoding, fig1d-compression-map-changes | blocked: other (compressed decoder not reimplemented) |

**2. Dataset, assumptions, questions**
- **Version:** CRCNS does not version data sets, so I pinned `unversioned`; the notebook headers give the MD5 sums. I read the 140 MB preprocessed archive and the three Falcon archives. I did not read the raw Neuralynx archives (13 to 16 GB each).
- **What matches the paper:**
  - The stored reference bursts match the paper exactly (3506), and bursts recomputed from the spikes come out at 3463.
  - The online hits number exactly 2123.
  - Replaying the online algorithm on the saved online posteriors reproduces the live detections almost one for one.
- **Where results differ:** my replay labels, computed from the stored posteriors, give more replay in REST and fewer joint events than the paper. The not-reproduced and partial claims on content follow from that.
- **Findings:**
  - Session 1 has two undocumented REST runs in its Falcon output; only the second is inside the REST epoch, and the first has no output pulse for arm 3 (minor).
  - The preprocessed REST epochs hold no position or speed (minor).
  - Linear position is missing in about a third of run samples, with no description (minor).
  - The paper's detrending span "7.5 s (750 samples)" is inconsistent: the deposited parameters and the recomputation both point to 750 samples of 1 ms.
- **Assumptions:**
  - A long burst is split when the full burst's bias max score is lower than that of both halves. The other reading changes the median sensitivity from 0.707 to 0.693, just outside tolerance.
  - The Falcon hardware time stamps the first sample of its bin.
  - The arm grid bins of the stored posteriors are taken from the gaps in posterior mass.
  - |r| is the posterior-weighted correlation, not 2000 sampled trajectories.
  - The run decoder is uncompressed.
- **Questions for the paper's authors** (recorded as `methods_unavailable` findings): the split rule and the line-fit normalisation; the arm bins and shuffle of the bias measure; and for Table 4, which live MCC, which N, and one- or two-sided test.
- **Questions to a reader:** none.

**3. Protocol gaps**
1. The time rule names only `too_large` for claims cut by time. For claims not started for lack of time (fig1c, fig1d), I used `other` and explained why in the notes.
2. `docs/archives/crcns.md` describes zip files, but hc-19 holds tar.gz archives. I streamed them with tarfile in stream mode, which has to read up to the member it needs; for the 13 to 16 GB raw archives that is about 20 min each. That is why I used Falcon detection times for sessions 2 and 3 and limited fig1e to session 1.
3. The five-seed rule is costly when one random step (here the replay labels) feeds many claims. I added one cell that re-runs the label-based values under all five seeds; none of those claims' outcomes changed. figs6-2 was run under its own seed only, and its notes say so.
4. The clock check suggests decoding the task variable from shifted labels. With live TTLs available, I instead checked TTLs against Falcon's own detection records, recomputed bursts against stored ones, and speed at burst onset against shifted times.

**4. Runtime and failures**
- The main notebook takes 6.5 min and the decoding notebook 16 min; each full `entry.py all` run took about 23 min.
- Nothing failed in the final run.
- During development, sessions 1 and 3 have online grids of 253 and 252 bins, not 251. Assuming a fixed record size garbled them until I parsed each file's header.
