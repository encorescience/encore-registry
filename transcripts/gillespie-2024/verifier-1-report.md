**Materials used.** I read the executed notebook, `neurofeedback.py`, the claims file and the paper. I also read the paper's public code at the two commits it cites, and queried the DANDI API for file lists and metadata. The helper functions were tested on synthetic inputs. No NWB file was opened. `docs/protocol.md` and `docs/archives/` were not in the directory.

**Convention.** Some criteria define only "reproduced". For those I use partially_reproduced when a main part holds and another fails.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| control-cohort-trial-counts | reproduced | 2557, 2663, 2042 and 3081 trials, all within 3% of the paper (cell 15). |
| control-decode-counts | partially_reproduced | jaq fails on epochs (27 vs 24 ± 2.4), 4E trials (2344 vs 2058 ± 206) and 4G trials (1639 vs 1458 ± 146). The other three rats match (cell 17). `gooddecode` is not in the files. |
| fig2s1c-control-prereward-swr-counts | partially_reproduced | jaq has 3143 against 2660 ± 266. The other three are within tolerance (580, 2009, 5226; cell 19). |
| fig1s1c-prereward-dwell-matched | partially_reproduced | Ratios are 0.963, 0.989, 1.1005 and 1.079. bernard misses the 10% limit by 0.0005 (cell 21). Applied strictly, the criterion is not met. |
| fig2s1a-trigger-size-increase | reproduced | r = 0.89, 0.59, 0.84 and 0.80 before the stable period (cell 23). |
| fig2s1b-faster-than-predicted | reproduced | Actual/predicted wait is 0.05–0.08 under reading (a) and 0.11–0.36 under (b), in all rats (cell 25). Reading (ii) could not be run. Only 847 of 2771 remy trials had a valid bin. |
| fig2s1c-swr-size-not-increased | reproduced | Two of four rats are significant, the same two as in the paper. Cohort p = 0.41 and 0.36 (cell 27). |
| fig2s1d-twice-events-all-sizes | partially_reproduced | Fold change exceeds 1 in every bin, but leaves 1.5–2.5 in remy, gus and bernard (up to 4.03; cell 29). |
| fig2c-prereward-rate | reproduced | All six tests hold. The ratio is 2.13 under (a) and 2.03 under (b) (cell 31). |
| fig2s1e-prereward-rate-excluding-suprathreshold | reproduced | All six tests hold; the weakest is delay vs control, p = 0.022 (cell 33). |
| fig2c-postreward-rate | partially_reproduced | gus is not significant (p = 0.36). The other three rats and both cohort models agree with the paper (cell 35). |
| fig2s1f-rate-change-post-minus-pre | reproduced | NF is below delay in all rats, and NF vs control p = 1.4e-6. Delay and control medians are all positive (cell 37). |
| fig2s1f-control-rate-increase | reproduced | Medians are +0.26 to +0.60 Hz and means are positive in all four rats (cell 39). |
| fig2b-control-timecourse | reproduced | The before/after ratio is 0.04–0.46 (cell 41). |
| fig2b-manipulation-timecourse | partially_reproduced | Part 1 holds. Part 2 fails under all four readings: control 0.561 Hz is below delay 0.602 Hz (cell 43). |
| fig2c-combined-rate | partially_reproduced | The ranksums hold, but NF differs from control (p = 0.0015). This stays below 0.05 in every variant (cell 45). |
| fig2d-swr-counts | partially_reproduced | All pre- and post-reward tests hold. The pre plus post NF vs control model gives p = 0.039, where the claim needs no effect (cell 47). |
| fig2e-postreward-dwell | reproduced | All tests hold; inset ratios are 0.41 and 0.50 (cell 49). Depends on the `leaveRW` assumption. |
| fig2s1h-control-dwell-increases | reproduced | r = +0.50, +0.32, +0.65 and +0.52 (cell 51). Depends on the `leaveRW` assumption. |
| fig2s1g-no-refractory | reproduced, only on assumed reading (a) | Reading (a) gives 4 of 4 rats. Reading (b) gives 3 of 4, which would be partially_reproduced (cell 53). |
| fig3a-control-speed | reproduced | Rat medians are 2.3–3.1 cm/s at 0.1 s smoothing and lower at 0.25 s. Unsmoothed speed is 4.7–5.9, but the legend says "smoothed" (cell 55). |
| fig3a-speed-below-immobility | reproduced | All rats are below 4 cm/s when smoothed. NF is slower in all rats, and NF vs control p = 7e-10 (cell 57). |
| fig3bc-speed-matched-rates | reproduced, fragile | fievel gives p = 0.046 with nearly equal medians. It is lost without loud epochs (0.053) and with the last 10 or 7 days (0.6, 0.22; cell 59). |
| trialwise-pre-post-correlation | not_reproduced | r = −0.106, +0.196, +0.132 and −0.051. The signs match, but gus exceeds the 0.143 cap for partial (cell 61). |
| trialwise-rate-dwell-correlation | reproduced | Neither measure has one significant sign in all four rats (cell 63). |
| fig5a-search-efficiency | reproduced | No ranksum is significant. Delay vs control p = 0.023 (higher); NF vs control p = 0.30 (cell 65). |
| fig5s1-control-search-efficiency-increases | reproduced | r = +0.11, +0.31, +0.17 and +0.40; weak, with jaq at p = 0.6 (cell 67). |
| fig5b-redundant-search-balanced | partially_reproduced | gus is biased to NF (13 epochs above 0.5, 2 below, p = 0.007). The other three are balanced (cell 69). |
| fig5c-repeat-accuracy-unchanged | reproduced | No test is below 0.05 (cell 71). |
| fig5d-repeat-errors-balanced | reproduced | Only fievel is below 0.05 (p = 0.011), the paper's own pattern (cell 73). |
| fig4d, fig4e, fig4f, fig4g-control, fig4g-manipulation, fig4s1 (six claims) | blocked (too_large) | See below. |

**Blocked claims, checked on the archive.**
- The two versions hold 114 and 57 assets, all NWB, 25.9 TB in total.
- Neither version's metadata lists units or decoded position. The variables are ElectricalSeries, Position and, for 000629, behavioural events.
- The raw data needed for decoding are therefore present, so the reason is size and not missing data.
- The notebook's own estimate is 6.0 TB and 5.7 hours of reading.
- A part could be tested. gus alone is 0.24 TB, about 14 minutes at the notebook's rate, plus decoding. That could test the within-rat parts of 4d–4g for one rat, but could not decide any claim.

## B. Problems

1. **[affects a conclusion] The gus epochs used for Figure 5** (`stable_start`, `behaviour_fractions`, cells 65–73).
   - The notebook uses 20 gus epochs where the paper has 14, and gus alone fails fig5b.
   - The paper's `plot_task_params.m` (line 40) says "switch variants at end of gus/bern/fiev are not decoded". The epochs at the end of training are thus candidates for removal.
   - The notebook takes exactly the last sessions, and does not mention this comment or test dropping such epochs.
   - With the last 10 days, gus gives p = 0.215, so the fig5b outcome depends on the selection.

2. **[affects a conclusion] The start of the pre-reward period is an unstated choice** (`parse_trials`).
   - `RWstart` is the first beam break of a run of pokes at the same port. The module docstring marks this as an assumption, but no notebook cell does.
   - No alternative, such as the last unbroken poke, was run.
   - fig1s1c misses its limit by 0.0005, so a small change here could flip it.

3. **[affects a conclusion] The immobility filter on SWRs was run at one speed smoothing only** (`load_swrs`, `sp[0.1]`).
   - The claims file calls the smoothing open. It was varied for the speed claims but not for deciding which SWRs count.
   - The filter keeps between 69% (remy) and 98% (fievel) of events (cell 19).
   - It could move the borderline results: the jaq SWR count, gus post-reward rate, and pre plus post counts (p = 0.039).

4. **[affects a conclusion] The exit from the port rests on an assumption** (`leaveRW`; stated in the notebook).
   - With the first beam release, fig2e, fig2s1h, fig2d, fig2s1f-control and fig2s1f-rate-change would not be reproduced as they are now.
   - I find the main reading reasonable. The first release leaves about 0.5–0.8 s of dwell in jaq, and it removes the halved dwell time the paper reports.
   - These outcomes should still be labelled as conditional on it.

5. **[affects a conclusion] The reference for fig2s1g decides the outcome** (cell 53).
   - The notebook states reading (a) as an assumption.
   - Its argument against (b), that only long trials reach late bins, is weak. Delay lengths are drawn from earlier NF latencies, not from that trial's SWRs.

6. **[does not affect a conclusion] Variants are announced but not shown.**
   - The text for fig2b-manipulation-timecourse says the first beam release and the last 10 and 7 days are shown. Cell 43 shows neither.
   - The last-days variants are also announced but missing for fig2s1a and fig2s1b.
   - For fig2b-manipulation, part 1 does not depend on the exit. Part 2 under the first release is unknown, and if it held the outcome would change.

7. **[does not affect a conclusion] The number of tetrodes changes over training in fig2s1a and fig2s1b.**
   - The first five NF days use all CA1 tetrodes, and the rising days use 8.
   - Cell 7 prints tetrode counts only for the stable and control epochs, so this confound is unchecked.
   - The effects are large (for example 3.6 to 10.6 sd), so a reversal is unlikely.

8. **[does not affect a conclusion] The stable period is fitted to the paper's trial counts** (`stable_start`).
   - The claims file prescribes this, and the counts agree within 0.6%.
   - It gives 16 session days for remy and 5 for gus, against the paper's 7–10. The notebook states this.

9. **[does not affect a conclusion] SWR counts for fig2s1c are not compared with the paper.**
   - remy has 15629 NF and 10186 delay SWRs against 13209 and 8716. gus has 3852 and 2105 against 3060 and 1618.
   - These are excesses of 17–30%, and the notebook does not mention them.

10. **[does not affect a conclusion] The control "type 1" port is assumed to be the BEEP port** (`load_behaviour`). This is not stated. The all-control variant in cell 59 gives the same result.

11. **[does not affect a conclusion] Two places where the claims file differs from its sources.**
    - The header calls SWR size "the peak in sd". The Methods define it as the maximum threshold at which the event would be detected, and `detect` follows the Methods.
    - The header's 0.9 phase rule (goal visit unrewarded because the goal changed) can never fire in `label_trial_interval.m`, since any visit to the goal arm is already counted as a success. `phases` matches what the code does.

**Checks that passed.**
- `detect`, `phases` and `head_speed` gave the expected results on synthetic input.
- `lme` matched statsmodels (same coefficient; p = 0.0166 for both).
- I recomputed the two decisive cohort p-values by hand from the printed rat means: 0.0015 for the combined rate and 0.039 for the combined counts.
- `phases`, `timecourse`, `behaviour_fractions` and `speed_quartiles` follow the public code.
- Triggers fall inside offline SWRs on 85–99.7% of NF trials after the delay is removed (cell 9).
- No hard-coded result was found. The paper's trial counts enter only through `stable_start`. No train/test split is involved.
- All claim quotes and p-values that I checked by script are in the paper text.

## C. What I could not check

1. **Which gus epochs cause the fig5b and fig2c-postreward failures.** A per-epoch table for the stable period would settle it, with trials per type, which port is NF, redundant fraction and post-reward rate. It should include a run without any epochs where the NF port is switched.
2. **How far fig1s1c depends on `RWstart`.** Add the median ratios with the last unbroken poke, and the share of trials with more than one poke in the visit.
3. **How far SWR outcomes depend on speed smoothing.** Add the variant table with the immobility filter at 0 and 0.25 s.
4. **fig2b part 2 under the first beam release and the last-days selections.** Add those rows to cell 43.
5. **Tetrode numbers in fig2s1a and fig2s1b.** Print `n_ca1` and `n_used` per baseline and rising epoch, and repeat with 8 tetrodes throughout.
6. **Whether the online threshold is really absent from the files.** The notebook asserts this in cell 12 without showing a search of the logs. A listing of the log's threshold-related lines would settle it.
7. **The error from sampling the background and using one channel per tetrode.** Compare the mean, sd and SWR counts with a full read of one epoch.
