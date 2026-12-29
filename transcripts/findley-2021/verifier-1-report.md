**Verifier report: Findley et al. 2021 (eLife 58523) on DANDI:000217 v0.220125.2004, round 1**

The claims file has 41 claims. The notebook tests 11 of them, fully or in part, and treats 30 as blocked.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig2b-first-session-above-chance | partially_reproduced | Mean is 74.38% and SD is 9.20 (ddof 0) or 9.44 (ddof 1), both within tolerance (cell 29). The count is 19 of 20 mice, against 24 ± 2.4. Only 20 of the paper's 25–26 mice have session 1 in the data, so the count can't be compared; the fraction (0.95) is close to the paper's 24/25 (0.96). Chance level is 0.5, as in the paper. |
| fig2b-exceed-80-within-four | blocked (data_missing) | 16 mice (reading a), against 19 ± 1.9 (cell 31). Six of the paper's 26 mice have no session 1 here: one mouse is absent from the dandiset and five have only placeholder files. The 16 of the 20 mice that have session 1 (80%) are consistent with 19/26 (73%), but the count itself can't be tested. |
| fig2s1-80-20-learning | partially_reproduced | First-session mean is 62.58%, within 60 ± 6. The count is 13 or 14 mice, against 17 ± 1.7, but only 18–20 of the paper's 24 mice have data (cell 33). |
| fig2c-omission-chance | not_reproduced | Under the main reading (Methods selection, 19 mice, 3,110 trials pooled), 0:0 trials are 52.77% correct, one-sided binomial p = 0.0011 (cell 35). That is above chance, and the criterion says this is not reproduced. The code-exclusion variant matches the paper's p (0.9997), but that variant selects on the outcome (problem 2). |
| fig2c-omission-slower-tortuous | partially_reproduced | Duration is longer on 0:0 trials: median 2.142 s against 2.009 s, p = 2e-54 (cell 37). Tortuosity is blocked (data_missing, no tracking). |
| fig2d-performance-drops-with-ratio | reproduced | Order is 75.8 > 70.4 > 54.8%, and all pairs have p < 0.05 (0.018, 9e-5, 3e-7). The code variant also holds (cell 39). The analysis has n = 18 mice, against the paper's 15 (problem 5). |
| fig2d-duration-tortuosity-80-60 | partially_reproduced | 80:20 against 60:40 duration: p = 0.41 (Methods selection) and 0.93 (code selection) (cell 41). Tortuosity is blocked (data_missing). |
| fig2d-100-0-longer | partially_reproduced | Duration on 100:0 is longer than on 80:20 (p = 0.004) and on 60:40 (p = 0.003), and the code variant agrees. Tortuosity is blocked (data_missing). |
| fig2e-constant-gradient-equal | reproduced | Pooled trials: p = 0.525. First 20 trials per condition: p = 0.272. Per-mouse variant: p = 0.465, the paper's value exactly (cell 43). |
| fig3bc-shorter-sniffs-in-trials | reproduced | All 11 mice, both measures, every polarity, percentile pool and prominence reading: p < 1e-9, and within-trial medians are shorter (cell 45). |
| fig3a-sniff-time-course | partially_reproduced | Time course: grand mean 8.69 Hz at initiation, peak 9.83 Hz at 0.44 s, then 6.77 Hz at 1–2 s (cell 47). The sniff-rate map is blocked (data_missing, no tracking). |
| fig3-sampling-omission-changes | partially testable; not tested | The sniff-rate half needs only sniffs and trials, which the data hold (problem 1). Head turns and occlusion are blocked (data_missing / metadata_insufficient). |
| fig1e-thermistor-latency, fig1s1-video-lag, fig1d-odor-gradients, fig1s2-discriminability-maps | blocked (data_missing) | No pressure-cannula, oscilloscope or PID data. Confirmed from the archive (see below). |
| fig2s2a-vanillin-generalizes | blocked (metadata_insufficient) | The odor of each session isn't recorded. Unresolved: the `mineral-oil` folder has 3 mice and the paper's vanillin test is n = 3 (part C). |
| fig2f-naris-occlusion | blocked (metadata_insufficient) | The `nostril-occlusion` folder (14 mice, 156 sessions) has no stitch, sham or no-stitch label. |
| fig3f; fig5a, fig5-iti, fig5bc, fig5s2; fig6f, fig6-map, fig6d, fig6e, fig6s2; fig7a, fig7b, fig7cd, fig7e, fig7f; fig8e, fig8d; fig9a, fig9-switch; fig10c, fig10g, fig10hi, fig10s1 | blocked (data_missing) | All need nose, head and body tracking, or AR-HMM motifs fit to it. |

**Archive check of the blocked claims.** I queried the DANDI API myself. It lists 1,121 assets for 25 subjects. 999 files are 177–198 KB, which is enough for a trials table only. 122 files are about 16 MB each, which matches about 2M float64 sniff samples. That leaves no room for tracking, PID or calibration data, and every file path is a session. Cell 7 adds that the only objects in any file are `intervals/trials` and `acquisition/sniff_signal`. The only blocked claim with a testable part is fig3-sampling-omission-changes.

### B. Problems

1. **[affects a conclusion]** fig3-sampling-omission-changes, cell 0 table. It is marked fully blocked, but the 26 aligned sniff signals include interleaved sessions (4 mice) and 80-20 and 100-0 sessions, all of which contain 0:0 trials. So two things could be tested: "0:0 trials have a higher within-trial sniff rate or a larger fraction of sniffs above 8 Hz than 80:20 trials," and "no difference across gradient conditions." Head turns and occlusion are truly blocked.
2. **[affects a conclusion]** fig2c-omission-chance, cell 35, `select(rule="code")`. The code's "contamination" rule drops sessions where 0:0 performance is 60% or more, which is selection on the very outcome being tested. With about 15.5 0:0 trials per session, a mouse at exactly 50% exceeds 60% in about 30% of sessions (P(X ≥ 9 | n = 15) = 0.30). That matches the 61 of 201 sessions dropped. The variant's 46.8% and p = 0.9997 are therefore produced by the exclusion. The paper's p = 0.9989 likely comes from the same rule, so the variant can't count as reproduction. The notebook doesn't point this out.
3. **[does not affect a conclusion]** `findley.label_epochs`, used in fig3bc. Times after the last trial's stop are labelled as ITI (`nxt = inf`); in a synthetic test, t = 100 s after the last trial came back as ITI. The criterion defines ITI as trial end to the next initiation. This adds the post-session tail (median 66 s, cell 6) to the ITI pool. The effects are far larger than this could shift.
4. **[does not affect a conclusion]** Cells 22–25. A copied signal is assigned to a session by testing whether sniff rate is higher within trials, which is the same direction fig3bc tests, so there is some circularity. Only one of 27 distinct signals was dropped (2070 100-0 s4), and that mouse still contributes two signals.
5. **[does not affect a conclusion]** Cells 39 and 41. The Fig 2D analysis has 18 mice (Methods selection) or 17 (code selection), against the paper's 15, and the notebook doesn't explain the difference. The conclusions hold under both selections.
6. **[does not affect a conclusion]** Cells 14 and 24. The notebook identifies the 124-file shared table as 2054 interleaved session 3, but still drops that session from the Figure 2 analyses with the copies.
7. **[does not affect a conclusion]** Cell 41. The duration absence for 80:20 against 60:40 uses an unpaired rank-sum across mice, as the criterion prescribes. 80:20 is longer in 15 of 18 mice, so a paired test would probably find a difference. The absence is weak evidence, not a contradiction.
8. **[does not affect a conclusion]** Cell 29. The "first held session" variant takes session 18 for mouse 2059 and session 10 for 2061, which aren't first sessions, so it adds little.

Helper checks on synthetic input: `detect_sniffs` recovered an 8 Hz sawtooth (158 sniffs over 20 s, median 125 ms; peak times shifted by under 5 ms), and the trough polarity also worked. `exclude_sniffs` kept 90 of 100 values. `label_epochs` was correct apart from problem 3. The method choices otherwise follow the criteria, and the open readings (polarity, percentile pool, prominence, one- or two-sided, first-20 definition) were all run.

### C. What I could not check

- **Trial duration.** Whether `stop_time` is reward-poke entry (the duration definition) isn't documented in the files. A table of each `stop_time` against the next `start_time`, with the ITI distribution per experiment type compared to the paper's ITI description, would help.
- **Fig 2D mouse count.** Why there are 18 mice and not 15. A per-mouse table of sessions kept and dropped, and why, would let me check it.
- **`mineral-oil` folder and vanillin.** Whether this folder (3 mice, about 50% at every level) is the vanillin experiment or a no-odor control. Its mouse IDs, session dates and per-session performance, set against the mice's last pinene 80:20 session, would help.
- **fig3a pause after initiation.** The "long exhalation or pause" after initiation isn't printed. The grand-mean values from 0 to 0.4 s would show it.
- **Sniff-rate half of fig3-sampling-omission-changes.** Per-mouse within-trial sniff rate and the fraction of sniffs above 8 Hz by trial condition (0:0, 80:20, 60:40, 100:0), from the aligned signals, would settle what problem 1 raises.
