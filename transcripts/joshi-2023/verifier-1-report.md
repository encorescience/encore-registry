**A. Outcomes**

The claims file has 25 claims. The notebook tests 2 of them and treats the other 23 as blocked.

| Claim | My outcome | Reason |
|---|---|---|
| methods-epochs | not_reproduced | The W-track counts are outside tolerance for rats 2, 3, 4 and in total: 20, 11, 18 and 68 against 17, 14, 12 and 61 (cell 16, "W-track counts all within tolerance: False"). Rats 1 and 5 match (11 and 8). The decode-epoch count of 24 is blocked (data_missing) because the files hold no rat position. The criterion's partial outcome needs the W-track counts to hold, and they don't. The likely cause is the dandiset's contents: Lotus-03 is absent (cell 12) and Monty has 6 extra epochs. |
| ed1-plant-validation | reproduced | Using the Zenodo EDFigure1.mat (cell 18), the medians are 0.008 s for both annotation types, the IQRs are 0.016 s and 0.008 s, and the counts are 114 and 66. All are within tolerance. I recomputed the median and Hazen IQR by hand from the printed offset histograms and got the same values. The plant frames come from the deposit and were not re-detected with method P (see B2). |
| fig1c-stepping-8hz, fig1d-peak-frequency-out-in, ed3-trotting | blocked (data_missing) | There is no forelimb DLC tracking in any of the 22 files (cell 20). |
| ed2-speed-theta-out-gt-in, ed2c-acceleration-theta-none, fig1e-steps-theta-outbound, ed2d-steps-theta-inbound-none, fig1f-steps-theta-out-gt-in, ed2g-speed-control, discussion-steps-speed | blocked (data_missing) | There is no nose position, so no speed, track regions or passes, and no forelimb tracking. The only position series hold video frame indices with steps of 1 (cells 3, 10, 20). |
| fig2b-plants-near-current-position, fig2d-decode-modulation-outbound, ed4c-mua-modulation-outbound, step-parity-none, fig3d-decode-modulation-inbound-none, fig3e-decode-out-gt-in, ed5c-mua-inbound-none, ed5c-mua-out-gt-in | blocked (data_missing) | These need plant times, and the decoder needs position. MUA could be computed from the raw voltage, but with no plants and no passes it cannot be triggered. |
| ed6a-sequence-peaks-similar, ed6a-sequence-length-similar | blocked (data_missing) | The decode-to-animal distance needs position. Theta troughs alone could be derived from the raw voltage, but without the distance trace they don't test the claim. |
| ed6c-phase-precession-similar | blocked (data_missing) | There is no position and no units table. Spike sorting from the raw voltage is possible, but linearised position is still missing. |
| ed7-centre-outbound-most-robust, ed7-tjunction-inbound | blocked (data_missing) | There are no plants and no position. |

I checked the archive's API myself for the blocked claims. Version 0.260915.1202 has 22 assets, and the dandiset- and asset-level `variableMeasured` lists only SpatialSeries, ProcessingModule, Position, BehavioralEvents and ElectricalSeries. There is no related resource that points to tracking data. No part of the blocked claims' criteria can be tested from the raw voltage alone, because each one is conditioned on passes, regions or plants.

**B. Problems**

1. [does not affect a conclusion] `survey_file` / cell 20: the evidence that nothing is missing rests on group names and the position-series `description`. The modules `analog`, `associated_files` and `sample_count` are listed but never opened. In Frank-lab conversions these usually hold headstage IMU channels, text logs and camera counts, not DLC output. It is very unlikely to change the blocked verdicts, but the notebook doesn't show it.
2. [does not affect a conclusion] Cell 18: ED1 uses the deposit's algorithm plant frames, not plants recomputed with method P as the criterion says. The notebook states this, and it is unavoidable because the DLC traces aren't public. The result shows the comparison script reproduces on deposited outputs. It does not independently reproduce plant detection.
3. [does not affect a conclusion] Cell 18 / `plant_offsets`: the notebook assumes the script's `diff<50` is an absolute distance, and the script itself is never printed. The only excluded annotation is +59 frames and the smallest offset is −3, so the median and IQR come out the same either way.
4. [does not affect a conclusion] Cell 16: the "≥15 min" variant is the author's own and is not in the criterion. It changes only Roqui (18, within tolerance) and the total (66). Lotus and Monty still fail.
5. [does not affect a conclusion] Cell 11: W-track epochs are found from the task table. Lotus-01/02 have a separate task called "linear" (8 epochs). Counting those as W-track would put Lotus at 19, still outside tolerance. Their near-zero poke rate (0.05 to 0.07/min, against at least 3.5/min on the W-track) suggests they are not W-track anyway.
6. [does not affect a conclusion] `survey_file` reads only `task_epochs[0]` and `task_name[0]` of each task module. The per-file task counts add up to each file's epoch count (cell 3), so no epoch appears to be missed.
7. [does not affect a conclusion] Helper checks on synthetic inputs: `matlab_iqr` gives 2.0 for [1..4] and 2.5 for [1..5], matching MATLAB. `plant_offsets` breaks ties toward the earlier plant, like MATLAB `min`, and masks distances of 50 frames or more correctly.

There was no training/test split to check for leakage, and no claim states a chance level.

**C. What I could not check**

- What the `analog`, `associated_files` and `sample_count` modules contain. A cell printing their keys, descriptions and shapes for one file would have settled it.
- The text of `validate_plant_times.m`: whether `diff` is absolute, and the nearest-plant rule. The unused helper `zenodo_text` could have printed it.
- Whether the paper's 61 epochs are a subset of the dandiset's 68. For example, which Monty epochs were dropped, or whether some were excluded for tracking quality. The dandiset has no per-epoch inclusion flag. A cell listing each subject's W-track epochs with session dates against the paper's code epoch lists would help, but those lists are blank in the code (the claims file's opening comment, E).
