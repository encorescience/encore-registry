**Verifier report: Padilla-Coreano et al. 2022 on DANDI:001749, round 1**

The claims file has 46 claims. The notebook tests 5 of them, shows one part of a sixth (ed5c), and blocks the other 40.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1b-dominants-more-rewards | blocked (data_missing) | The unimplanted cohort is not in the archive. All 53 NWB files are implanted mice (ephys, BLA or chrimson) with an ElectricalSeries. |
| fig1c-port-pushing-displacement | blocked (data_missing) | Same reason as fig1b. |
| ed1d-pushing-success | blocked (data_missing) | Same reason as fig1b. |
| ed1g-distance-by-outcome-not-rank | blocked (data_missing) | Same reason as fig1b. |
| fig1e-alphatracker-precision | blocked (data_missing) | The archive holds only 53 NWB files and 52 mp4 videos; there are no annotated evaluation frames. |
| fig1i-hmmglm-decodes-behaviour | blocked (metadata_insufficient) | The raw voltage and the labels are on different clocks (cells 7–11). The inputs are within tolerance: 965 trials (expected 965), 34 labelled files (expected 32 sessions), 14 mice (expected 13) (cell 38). |
| ed5j-six-states | blocked (metadata_insufficient) | Depends on fig1i. |
| ed5k-hmmglm-generalizes-across-rank | blocked (metadata_insufficient) | Depends on fig1i. Trial counts are 487 dom / 478 sub, against the paper's 482 / 478. |
| ed5b-rank1-wins-most | partially_reproduced | Rank 1 has the highest win rate under both tie readings: 83.3% (a), 90.9% (b), next highest 62.5% (cell 26). But competitions per rank are 12/9/11/8 against the expected 12/12/15/14, so ranks 2–4 are outside the 10% tolerance. |
| ed5c-rewards-not-different | partially_reproduced | The rewards part reproduces: paired t p = 0.88, n = 20 competitions (paper 22) (cell 28). The weight correlation is blocked (data_missing): no file and no asset metadata on the API holds a body weight. |
| ed5d-subordinates-slower-latency | not_reproduced | Subordinates are slower in median, but the rank-sum gives p = 0.062–0.30 under all 8 variants, never below 0.05 (cell 30). |
| ed5e-port-occupancy-not-different | reproduced | Paired t p = 0.63, a difference of 2.7 points, n = 20 (paper 31) (cell 32). |
| ed5f-dominants-displace-more | reproduced | Dominants are higher in both windows under both measures, p = 0.0013–0.0051, n = 13 (paper 32/31) (cell 34). |
| ed5g-time-displaced-not-different | reproduced | Paired t p = 0.36, n = 14 (cell 36). |
| fig2a, ed6d, fig2b (both claims), ed6c, ed6b, ed6ef, ed7hij, fig2c (both claims), ed8bc, ed8d, ed8e, fig3a, fig3b, fig3c, fig3d, ed9cd (18 claims) | blocked (metadata_insufficient) | Three findings support the clock problem:<br>• Spike times end at 1/1.5 of the raw recording length, and tones fall after the last spike in all 53 files (cell 7).<br>• With the stored tone times there is no tone response in the spikes or in raw multi-unit activity (0/32, 5/32 and 0/32 channels). At file-specific offsets the response appears (19/32 channels at −27.6 s) (cells 9, 11).<br>• The API asset metadata for BLA1-3-1v3 gives a session end 3965 s after start. That equals the raw duration at 20 kHz (3963.7 s), which supports "spikes ×1.5" and a remaining offset that varies by file.<br>See B1 and B2 for caveats. |
| ed7b-distance-by-trial-type-not-rank | blocked (metadata_insufficient) | No port location is stored, and the pose track is not tied to the subject. Part of it could be tested under stated assumptions (B6). |
| ed7c, ed7de, ed7f | blocked (metadata_insufficient) | These need the neural clock. |
| ed8fgh-absolute-rank | blocked | The alone part is data_missing. The competition parts are metadata_insufficient (the clock), not "no alone sessions" as the notebook says. |
| ed8ij, fig2e, ed9b | blocked (data_missing) | No file is described as an alone session. Any alone tones inside the sessions would still need the neural clock (B7). |
| fig4a, fig4b-phototagged-counts, fig4b-lh-stronger-reward-excitation, ed10c, fig4d, ed10ek | blocked (data_missing) | The archive has no laser or optogenetic series, no ex vivo data and no optogenetic behaviour sessions. Phototagging pulse times are absent; see C for the post-session raw signal. |

### B. Problems

1. **[affects a conclusion]** Cells 0 and 6–11, the clock block on about 25 claims. The dandiset description says there is an offset between the start of the neural recording and the videos. It says this offset is stored in a `video_gap` variable, and that the LED in the videos marks every tone "to verify the correct alignment between neural and behavioral data". The notebook never cites this statement, never reads `video_gap` beyond the "Video starts X s" string, and never tries the LED route. The 52 videos are 0.03–1 GB each, roughly 25 GB in total. So "the files do not give the mapping" is not established. The block may still stand: the observed offsets of about −2 to −52 s are larger than the stated video offsets of 0–6 s. But the blocks may be too_large or a matter of unattempted alignment, rather than metadata_insufficient.
2. **[does not affect a conclusion]** Cell 16. The archive holds 5879 units, all labelled "unsorted", against the paper's 998 curated cells. This alone rules out the paper's cell counts (fig2b 507/490, fig3a 913, ed9cd counts) even if the clocks were aligned. The notebook prints the numbers but does not give them as a block reason.
3. **[does not affect a conclusion]** Cell 26, ed5b. The expected per-rank counts are printed but not compared with the tolerance; ranks 2–4 are outside it. Four chrimson files with port entries but no labels are left out, including the complete pair chrimson2-20191025-2v4. Adding them cannot overturn rank 1 being highest.
4. **[does not affect a conclusion]** Cell 30, ed5d. In the port-entry variant, 69 winning trials with no port entry within 10 s are dropped (15% under "all files"), and their split by rank is not shown. The claims file says latency from tone onset and from delivery "differ by a constant". That is wrong when latencies are clipped at 0 for a mouse already in the port, and the from-delivery reading was not run. The labels variant has no dropped trials and gives p = 0.21, so the outcome stands.
5. **[does not affect a conclusion]** Label mapping and perspective (cells 5, 13). In BLA1-20200122-3v4, the subject's self-in-port labels agree with its own port entries only at chance level (0.51–0.61), and the pair mirror is 0.71. BLA2-20200121-3v4 shows 0.61–0.75 and 0.77. Labels scored from the wrong mouse's side were not checked, for example against the partner's port entries. These competitions feed ed5b, e, f and g, all of which are robust to them.
6. **[does not affect a conclusion]** ed7b. The port location could be estimated from pose during port-entry intervals, and the subject's track identified from the labels or the dye pattern. Pose timestamps start at 0.033 s regardless of the stated 0–6 s video offset, so the pose is on the video clock and needs that shift. A test along these lines would rest on assumptions the author would have to state; blocking is defensible.
7. **[does not affect a conclusion]** Sessions with 31–37 tones, against the paper's 20 or 30 trials, may contain alone trials. This was not examined.
8. **[does not affect a conclusion]** `offset_scan` (padilla.py) uses a fixed ×1.5 factor and a ±120 s window. In the ephys files the last tone is later than the end of the raw recording at 20 kHz (e.g. 1870 s against 1487 s), so their offset may lie outside the scan. The scan is descriptive only. I checked it on synthetic spikes and it recovers an injected offset, with aliasing at multiples of the inter-trial interval when ITIs are regular. `trial_outcome` behaves as Methods 5 describe on synthetic labels (win, lose, switch, port-empty fallback).
9. **[does not affect a conclusion]** Cells 20 and 21. In BLA1-3-2v3 the description's mouse numbers contradict the file name, and the notebook resolves this consistently with the other files. Every delivery falls exactly 0.49 s after tone onset (the paper says 2 s); both readings give identical outcomes.

### C. Not checked, and outputs that would have settled it

- **What the NWB files hold besides the spikes, tones and labels.** A full listing of one file per cohort would settle whether a sync, TTL or DIO channel exists. It should include the HDF5 tree, the ElectricalSeries `starting_time` value, the `video_gap` field, and the contents of `Position`/`SpatialSeries` (the latter could hold a port location for ed7b).
- **The LED route to tone times.** LED-on times detected in one or two videos, compared with the `cs_onsets` times plus `video_gap`, would show whether the documented mapping resolves the clock problem.
- **The dropped latency trials (ed5d).** The 69 dropped trials split by dom and sub.
- **The label perspective.** Agreement of each file's self-in-port labels with the partner's port entries.
- **Alone trials and phototagging.** Whether the extra tones (beyond 30) are alone trials. Whether the raw voltage after the last tone (about 300–400 s in BLA and chrimson files) contains a light-artifact epoch that could locate the phototagging pulses.
