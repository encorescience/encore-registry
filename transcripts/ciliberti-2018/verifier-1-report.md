**A. Outcomes** (37 claims in the claims file. My outcomes: 16 reproduced, 5 partially reproduced, 9 not reproduced, 7 blocked.)

| claim | outcome | reason |
|---|---|---|
| fig1c-compression-run-decoding | blocked (other) | The compressed KDE was not implemented. The data needed (RUN1 spikes and position) are in PreprocessedDatasets, so the claim is testable. |
| fig1d-compression-map-changes | blocked (other) | Same as fig1c. The stored posteriors and bursts are present. |
| fig1e-added-latency | partially_reproduced | Cell 66: median 1.125 ms and 95th percentile 2.156 ms are within tolerance, but only for session 1 (511 detections). The criterion pools all three sessions; Events.nev for sessions 2 and 3 is said to be only in the 13–15 GB raw tars. |
| figs1-2-stress-test-scaling | blocked (data_missing) | The archive listing (filelist.txt, S3) has only 3 raw tars, 3 video tars, 3 falcon_files tars, PreprocessedDatasets and docs. There are no stress-test files at the top level (see C for the falcon tars). |
| figs1-3-run1-decoding | reproduced | Decoding cell 6: median error 6.2–7.7 cm in RUN1 under both splits and both error readings, and 6.4–7.9 cm in RUN2, all below 10 cm. |
| figs1-4-few-laps | not_reproduced | Decoding cell 8: with at most 5 laps per arm, the best RUN2 in-arm error is 12.08, 15.05 and 12.59 cm, all above 10 cm. |
| reference-burst-counts | reproduced | Cell 18, span of 750 bins: 3463 / 1319 / 2144, all within tolerance. |
| reference-burst-durations | reproduced | Cell 21, span of 750 bins: 9 of 9 within tolerance. |
| table1-bursts-per-epoch | reproduced | Cell 23: 18 of 18, and the RUN2 rate is above the REST rate in every session. |
| run2-bursts-at-reward | partially_reproduced | Cell 26: 0.676 of bursts with known position, but only 0.374 of all bursts. Position is unknown for 975 of 2185 bursts, so the denominator decides the outcome. |
| online-hits-in-bursts | reproduced | Cell 29: 2123 hits, 0.874 inside; REST 755 / 0.921; RUN2 1368 / 0.848. |
| fig2a-detections-after-onset | reproduced | Cell 31: 0.00, 0.00 and 0.15 per ms, against a quarter of the peak of 13.25. |
| table2-out-of-burst-rate | reproduced | Cell 34: 6 of 6 within tolerance, session 3 highest, RUN2 above REST in each session. |
| run2-false-positives-moving | reproduced | Cell 36: 0.812 and 0.737 (reading a). |
| fig2bd-detected-bursts-higher-scores | partially_reproduced | Cell 42: the detected median is above the ignored median for all 5 measures. The random-band test fails for 3 of 5 (5–95% band) and 5 of 5 (99% band), but the random model misreads the paper (problem 1). |
| replay-fraction | not_reproduced | Cell 38: 3 of 5 in every reading. REST is 0.216 against 0.185 ± 0.0185, and the joint fraction is 0.135–0.194 against 0.258. |
| table1-replay-per-epoch | not_reproduced | Cell 40: 5–6 of 12 (9 needed). |
| fig4b-sensitivity-specificity | reproduced (marginal) | Cell 47, main reading: median sensitivity 0.707 against a lower bound of 0.702; specificity 0.701; ranges inside. It fails under the replay_half reading (0.693). The five seeds give 0.707–0.725. |
| fig4b-for-fdr | not_reproduced | Cell 49: 3 of 6 under every reading. Median FOR is 0.151 against 0.11, and REST FOR is about 0.05 against 0.02. |
| table3-performance-per-epoch | not_reproduced | Cell 51: 23–25 of 42 (seeds give up to 28); 34 needed. |
| fig4b-unbiased-measures-above-chance | not_reproduced | Cell 53: all measures are positive (the paper's chance level is 0, a random classifier), but the minimum chi2 is 45.0 (seeds 44–48), below 50, in 3 epochs under every reading. |
| content-accuracy | reproduced | Cell 55, reading (a): median 0.922, REST 0.895, RUN2 0.975, all epochs ≥ 0.769. |
| table2-content-accuracy-per-epoch | reproduced | Cell 57: 6 of 6. |
| fig4cd-detection-latency | reproduced | Cell 61: 49.9 ms and 58.5%. |
| latency-replay-bursts | reproduced | Cell 62: 51.8 ms and 52.0%. |
| latency-long-bursts | reproduced | Cell 63: 60.9 ms / 43.2% for reading (a) and 58.3 ms / 41.4% for reading (b); the ordering condition is met. |
| table2-latency-per-epoch | reproduced | Cell 64, all detected bursts: 12 of 12. Session 1 matches the table to 0.01 ms. |
| figs5-thresholds-tradeoff | partially_reproduced | Cell 73: dataset 2 gives 15 of 16. The RUN2 FDR against θ_mua has rho = 0.003. |
| table4-rest-suboptimal | not_reproduced | Cell 75: 7 of 30 within tolerance. The significance pattern fails under all four readings (dataset 2 REST gain 0.041, p = 0.21). |
| table4-run2-lower-mua | not_reproduced | Cell 77: the optimal θ_sharp is 0.40 / 0.50 / 0.70, so only session 3 is within 0.05 of 0.65. |
| figs5-accuracy-latency-unaffected | not_reproduced | Cell 79: relative latency deviates by more than 10% in both dataset 2 epochs under both readings. |
| figs5-3-window-tradeoff | partially_reproduced | Cell 81: the latency part is robust (rho 0.95–0.97). The MCC part passes only at live thresholds (REST rho 0.334, RUN2 0.035) and fails at best thresholds (REST −0.025). The live-threshold reading is mis-scaled for 20 ms bins (problem 5). |
| fig6a-tetrodes-improve-detection | blocked (other) | Blocked by run time only. The data are present: decoding cell 10 already builds per-tetrode likelihoods for dataset 2 REST and RUN2 over the 579 subsets. |
| fig6a-latency-and-nonburst | blocked (other) | Same as fig6a-tetrodes-improve-detection. |
| figs6-1-sensitivity-drives-mcc | blocked (other) | Same as fig6a-tetrodes-improve-detection. |
| fig6bc-run-decoding-weak-predictor | blocked (other) | Same as fig6a-tetrodes-improve-detection; the RUN1 decoder per subset is also available. |
| figs6-2-mua-sharpness-separation | reproduced | Decoding cell 10, both epochs: SD rho about −0.95; all Hellinger distances and sharpness rise with size (rho ≥ 0.99). |

**B. Problems**

1. [affects a conclusion] Cell 42, `random_band` (fig2bd-detected-bursts-higher-scores). The legend says "randomized detections of reference bursts (matched to the average online detection rate)". The notebook draws as many uniform random times as there are hits across the whole epoch, and only about 5% of epoch time is inside bursts. So only about 100 bursts are selected per draw, weighted by duration, instead of about 47% of bursts (1632 of 3506). The band is too wide and its centre is shifted, so the failed band test does not stand.
2. [affects a conclusion] `classify_burst` (split rule). The paper (Methods, quoted in the claims file) splits when the full event's bias max is lower than the halves'. Both notebook readings ("both" and "replay_half") compare bias max scores, which is the code's rule. Raw bias max of a half is usually higher than the full event's, while its score is usually lower. So the paper's reading would give more splits and joint events. It was never run. It does not change the total replay count, but it bears directly on the failing joint fraction (0.135 against 0.258), the joint counts in table1-replay-per-epoch, and the split-event scoring behind fig4b-for-fdr, table3, fig4b-unbiased and fig4b-sensitivity-specificity.
3. [affects a conclusion] Cells 1–37 note and cell 66 (fig1e-added-latency): one session out of the three the criterion pools. Sessions 2 and 3 are said to need the raw tars, which is not shown (see C).
4. [affects a conclusion] Cell 26 (run2-bursts-at-reward): 45% of RUN2 bursts have no position. Whether those bursts happen at the reward platforms (last known arm position, speed) was not examined, and the outcome flips on the denominator.
5. [affects a conclusion] Cells 69 and 81, `simulate` with k=2: θ_mua is scaled by the mean and SD of the 10 ms RUN1 MUA (`MU[s]`) even for 20 ms bins, where the rate SD is smaller. The live-threshold reading, the only one that passes the MCC part, therefore uses a different effective threshold. The weak RUN2 rho of 0.035 could change sign.
6. [affects a conclusion] Seven claims are blocked for run time or unimplemented code, not for missing data: fig1c, fig1d and the four Figure 6 claims. For the Figure 6 claims, the playback grid takes about 4.7 s per epoch (cell 71), so a coarser grid or fewer subsets would have fit the time limit.
7. [does not affect a conclusion] The replay labels differ from Table 1 in REST (50 against 42, 97 against 68). The cause was not diagnosed. Possible contributors: `arm_slices_offline` takes kernel-tail bins in the inter-arm gaps into the arms (for example 0–65 against content nodes 0–59), and the line fit is inert (the renormalised reading gives identical labels). This drives the label-based failures, but the cause cannot be checked from the outputs.
8. [does not affect a conclusion] `hits`: sessions 2 and 3 use the Falcon bin end, not the TTL (about 1.1 ms earlier). Latencies for those sessions sit about 1 ms low in cell 64, which stays within tolerance.
9. [does not affect a conclusion] Cell 36: the reading (b) value printed (0.737) is RUN2 alone, because REST has no speed (cell 13). The label is misleading.
10. [does not affect a conclusion] Cell 24: burst rates use HDF5 start and stop times, not the info.yaml epochs the criterion names. Stored and recomputed counts agree anyway.
11. [does not affect a conclusion] Cells 7–8: the Falcon hardware timestamp is taken as the start of the bin because the TTL minus Falcon time is never below 10.4 ms. This is plausible, but it is not checked against the Falcon documentation.
12. [does not affect a conclusion] `correlation_measures`: |r| is a posterior-weighted correlation instead of 2000 sampled trajectories (stated as an assumption). For fig2bd it only changes the score scale.

Synthetic checks I ran on the helper module behaved correctly: `detect_bursts` (3 of 3 injected bursts found), `line_fit` (diagonal line found), `bias_measures`, the joint split in `classify_burst`, `metrics` (reproduces the cell 45 values) and `playback`.

**C. What I could not check, and the output that would settle it**

- **fig1e (Events.nev):** that Events.nev for sessions 2 and 3 is absent from PreprocessedDatasets. A printed member list of that tar per session and epoch would settle it.
- **figs1-2 (stress tests):** whether any falcon_files tar holds stress-test output. A printed member list of the three falcon tars would settle it.
- **fig2bd under the paper's random model:** a band from randomly chosen bursts at the online detected fraction per epoch.
- **Split rule:** replay and joint counts, and Table 3, under the paper's raw bias-max comparison.
- **Unknown-position RUN2 bursts:** last known arm position before each gap and speed at burst start.
- **figs5-3:** results with the RUN1 MUA mean and SD recomputed for 20 ms bins.
- **Label mismatch:** a per-burst comparison of labels against any labels stored in the deposited files, to locate where they diverge from Table 1.
