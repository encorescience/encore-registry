**Verification report: Aery Jones et al. 2026 (doi:10.1038/s41593-026-02232-0) on DANDI:001701 0.260120.0303, round 1**

The claims file holds 50 claims. The notebook tests 22 of them (21 fully, plus the MEC half of fig1gh) and treats 28 as blocked. All decoded analyses use 7 mice (the paper used 12): the six MEC-only mice, plus Lamarr's days 8 to 19.

What I checked directly on synthetic inputs:
- **Decoder smoother:** `_forward_backward` gives the same MAP bin and the same state on every bin as a brute-force three-state HMM, and its fragmented posterior differs by at most 3e-8.
- **Chance table:** `chance_table` on an ideal X-maze (arms 50 cm, centre 30 cm) gives 4.9/31.4/14.7/39.2/9.8%. The paper's values are 4.8/33.3/14.3/38.1/9.5%.
- **Track distances:** same-side poke to poke is 98 cm and opposite-side is 128 cm.
- **Other helpers:** `immobility_bouts` merges bouts correctly and `paired_test` behaves as intended.

Where a criterion gives no rule for partial reproduction, I use partially_reproduced when the claim's main direction holds and only some of the required parts pass.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1bd-task-learning | blocked (data_missing) | I confirmed this on the archive. In all 218 assets, the recorded variables are only CompassDirection, LFP, Position, Units and ElectricalSeries; there is no TimeIntervals. In the two files I opened, `processing/behavior` holds only Position and CompassDirection. Percent correct could only come from poke visits inferred from position, which the paper does not do. |
| ed1b-quarter-immobile | reproduced | 27.0% (days 1 to 10) and 25.9% (days 1 to 20); the target is 25 ± 2.5 (cell 19). |
| ed1d-pause-at-rewards | reproduced | 42.8% against 6.3%, t = 21.7, p = 2.2e-10; the ends are higher on 20 of 20 days (cell 21). |
| fig1gh-unit-yield | partially_reproduced | MEC: all 114 single-probe sessions have at least 24 units and 67 have at least 100 (cell 23). CA1 units cannot be identified (metadata_insufficient). |
| fig2bc-movement-local | partially_reproduced | Movement is more local than immobility in 6 of 7 mice; AppleBottom fails (32.9 against 31.7%). The pooled median is 4 cm. The modes are at 110–120 and 90–100 cm; the larger one is borderline against "within 15 cm of 130" (cell 25). |
| fig2fgh-nonlocal-prevalence | not_reproduced | No reading puts all three values within 10%. Days 1–20: duration 300 ms (+12%). Days 1–10: bouts 43.2% (−12%) (cell 27). |
| fig2i-longer-bouts-nonlocal | reproduced | 2.05 s against 0.77 s, t = 8.95, p = 1.1e-4, n = 7 (cell 29). |
| ed3bc-stable-over-days | partially_reproduced | The paper's repeated-measures test could not be computed (1–2 complete mice). The notebook's own mixed model finds days 1–10 stable (p = 0.59, 0.56) and days 1–20 bouts stable (p = 0.41), but days 1–20 time changes (p = 0.037) (cell 31). |
| ed3d-fragmented-excluded | reproduced | Mean of per-mouse values is 6.55% (days 1–20) and 6.51% (days 1–10), within 7.2 ± 0.72. The pooled values, 6.32 and 6.37%, fall just outside (cell 33). |
| ed3e-posterior-spread-similar | not_reproduced | 95% HPD is 22.8% local against 39.6% nonlocal, p = 1.2e-4 (cell 35). See problem 6. |
| ed3ghi-cell-activity-similar | partially_reproduced | Firing rate p = 0.60 and spatial information p = 0.35, but percent active p = 0.002. Duration matching is imperfect (cell 37, problem 5). |
| ed3jm-decoder-robust | blocked (other: not run) | The data support three of the four variants; only the open-field variant lacks data. |
| fig3b-local-cells-persist | partially_reproduced | Both tests p ≥ 0.05 (0.25, 0.079). Active-cell share is 15.8/14.7%, both within tolerance. Spike share for nonlocal bouts is 15.6%, outside 16.2–19.8 (cell 39). If "under either condition" means either one, this is reproduced. |
| fig3c-decoded-cells-dominate | reproduced | Active cells: 14.7 < 23.8 (p = 0.0099) and 23.8 > 3.3 (p = 3e-6). Spikes: 15.6 < 27.5 (p = 0.009). Stable over 5 field seeds (cell 41). |
| fig3de-removal-reduces-nonlocal | reproduced | Bouts 45.5 → 38.9% (p = 2.3e-4); time 21.5 → 16.2% (p = 0.0014) (cell 43). |
| ed4c-recruited-fraction | reproduced | 19.3%, within 21.7 ± 3.0; the 5 seeds give 19.3–19.5 (cell 45). |
| fig3fg-ventral-recruitment | not_reproduced (unreliable) | Mixed-model test p = 0.06 and Friedman p = 0.52/0.55 (cell 47). Lamarr's depth sign is reversed (problem 1), so this result cannot be relied on. |
| ed4de-field-size-not-larger | reproduced | Mixed-model test p = 0.40 (−1.5 cm); on log size p = 0.14 (cell 49). |
| fig3hi-cell-types-equal | blocked (data_missing) | Confirmed: all 218 sessions are "X Maze"; there are no open-field files. |
| fig3j-reward-cells-less-recruited | blocked (data_missing) | Needs rewarded and unrewarded trials; there is no trial table. |
| ed5b, ed6ab, ed5d, ed5ef, ed6cf, ed6gi, fig4c, ed7b, ed7cd, fig4e, fig4f, fig4g, ed7fg | blocked (metadata_insufficient) | Confirmed. In dual-probe files the units table has only `electrodes` and `electrode_group`, all pointing at probe_0. Unit order does not split into two probes (Curie day 1, Lamarr day 7). MEC units cannot be identified. |
| ed5c-nonlocal-mostly-outside-swr | blocked (metadata_insufficient), in part testable | The overlap needs MEC decoding. The second quantity, SWR time as a share of immobility (5.5 ± 0.9%), needs only CA1 LFP (76 CA1-labelled channels in dual-probe sessions) and speed. |
| ed6jn-mec-lfp | blocked (other: not run) | Testable: single-probe sessions carry MEC-labelled LFP channels (63 + 12). |
| fig5bc-location | reproduced | Choice reward has the longest bouts (p = 2.4e-7). Percent nonlocal is highest in the centre and every non-reward segment is above both reward segments (p = 5.3e-7) (cell 51). |
| ed8bc-not-vte | partially_reproduced | The ahead fraction holds: 79.8 against 29.6%, p = 6e-5. Head-direction variance differs, local 0.0027 against nonlocal 0.0014, p = 6.6e-5, while the paper reports p = 0.20 (cell 57, problem 8). |
| fig5dh-rewards-overrepresented | partially_reproduced | All omnibus tests p < 0.05. Reward shares are 59–64% against chance of 15–24%. Arm shares are below chance in 10 of 10 cases. The centre share is above 5% in 2 of 5 segments (5.02, 6.45%). The notebook's chance values match the paper's (cell 53). |
| fig5-opposite-side-reward | not_reproduced | Both differences go the right way, but neither is significant. Raw shares: Holm p = 0.24 and 0.066. Divided by chance: p = 1 (cell 55). |
| ed8dg-quality-reward-vs-not | partially_reproduced | Three of four p ≥ 0.05; spatial information p = 0.019 (cell 59). |
| shuffle-model-controls | partially_reproduced | Every share goes the right way. Reward shares are significant in 8 of 10 (sample reward at sample reward p = 0.054, choice reward at choice reward p = 0.071). Arms are lower in 7 of 10 and the centre is not different in 4 of 5 (cell 61). |
| fig5j, fig5l, ed9ab, ed9cd, ed9e, ed9fg, fig5m-more-nonlocal-after-correct, fig5m-logistic-accuracy | blocked (data_missing) | No trial outcome, sample arm or poke events in any asset (confirmed). |
| ed10-bayesian-replication | blocked (metadata_insufficient / data_missing) | The fig4c, fig5j and fig5l parts cannot be done. The fig2bc, fig3b, fig3c and fig5dh parts are testable with a naive Bayes decoder but were not run. |

### B. Problems

1. **[affects a conclusion] Lamarr's depths have the wrong sign in fig3fg** (cell 47). On Lamarr's NP2.0 probe, rel_z is measured from the tip: ENTm3/5 sits at 360–2235 µm and VISpl at 2000–2505 µm (day 8). On the NP1.0 mice, rel_z is measured from the top: "Above brain" is at 0–800 µm and MEC at 1600–3800 µm (AppleBottom, StickPin, TopHat). The notebook uses `depth = rel_z − border` for all mice. All 449 Lamarr cells therefore come out negative (Lamarr alone fills equal-width bin 0), and Lamarr's dorsal-ventral direction is flipped. Lamarr contributes 449 of the 1,065 first-day cells. The mixed model also did not converge (the Hessian is not positive definite).
2. **[affects a conclusion] A known frame-clock error is left uncorrected** (cell 17, `analyze_session`, threshold 0.25 frames/s). The fitted rate is 60.05 where 60 is stated in 61 sessions. For AppleBottom day 1, spatial information rises from 0.889 to 0.982 at 60.05. Over a 2,770-s session that 0.05 frames/s amounts to about 2.3 s of drift between position and spikes. This degrades fields and decoding. AppleBottom is the mouse that fails fig2bc (32.9% nonlocal during movement, median error 9.8 cm), and the drift may also move the fig2fgh values.
3. **[affects a conclusion] Movement decoding uses only part of the data** (cell 25, `movement_cv`). Only each mouse's first two MEC days are decoded (14 sessions), while the criterion pools all days. AppleBottom's early days have 36 MEC units. This subset decides the "every mouse" rule.
4. **[affects a conclusion] ed3bc's test is the author's own** (cell 31). The paper's rule (repeated-measures ANOVA or Friedman) could not be computed. The notebook substitutes a mixed-model test without stating it as an assumption, and that test decides the outcome (p = 0.037).
5. **[affects a conclusion] Duration matching is loose** (`matched`, cells 37 and 59). Nearest-duration matching with replacement still leaves local bouts at 596 ms against nonlocal at 529 ms. Percent active rises with bout length, so the one significant test in ed3ghi (p = 0.002) may come from the leftover mismatch. Matching quality is never checked per mouse.
6. **[affects a conclusion] The ed3e measure misses a correction in the legend** (claims misreading). The Extended Data Fig. 3e legend measures spread "corrected for number of locations decoded". The criterion, and so the notebook (cell 35), uses the raw 95% HPD fraction, which could explain the large nonlocal excess.
7. **[affects a conclusion] Two claims are marked blocked but are testable.** ed3jm and ed6jn were not run for lack of time, not missing data. The SWR share of immobility in ed5c and the non-CA1 parts of ed10 are also testable from the deposit.
8. **[affects a conclusion] Head-direction variance is biased** (`analyze_session`). `np.unwrap(np.nan_to_num(hd))` sets missing frames to 0 rad, which adds false jumps; the median missing fraction is 1.9%. The variance is also not duration-matched, and local sub-bouts are longer. Either could produce ed8bc's significant difference.
9. **[does not affect a conclusion] Cell 5 hard-codes an output.** It prints a fixed list for the behaviour module instead of reading it from the file. I confirmed the content on two files.
10. **[does not affect a conclusion] Track geometry is estimated from occupancy** (`estimate_nodes`). The estimated centre hallway is 20–31 cm against the paper's 30 cm. This shortens the opposite-side distance to 122 cm and shifts the fig2bc mode to the 110–120 bin.
11. **[does not affect a conclusion] Sample and choice sides are assumed, not checked.** The sample side is taken as low x (nodes 0 and 1) without a check in the data. The longest pauses fall on the assumed choice side (cell 51), which is consistent with it.
12. **[does not affect a conclusion] Smoothing crosses track edges** (`find_fields`). Smoothing and contiguous-run detection cross edge boundaries in bin order; for example, the junction end of edge 0 sits next to the poke end of edge 1.
13. **[does not affect a conclusion] Lower power.** n = 7 instead of 12 weakens the passes of the absence claims (ed4de, fig3b's tests, ed3ghi, ed8dg).

### C. What I could not check

- **Decoder implementation:** whether decoding each window from a uniform start with 1 s of context matches whole-session decoding with replay_trajectory_classification. Needed: one session decoded both ways, with the bin-level agreement of MAP and state.
- **Frame-clock effect:** how much problem 2 moves the results. Needed: spatial information at the stated and fitted rates for every session, and fig2bc/fig2fgh rerun at the fitted rate.
- **Depth inputs to fig3fg:** needed a per-mouse table of MEC-unit rel_z range, border value, probe type and the direction of rel_z.
- **Duration matching:** needed matched durations per mouse for ed3ghi and ed8dg.
- **Movement decoding on all days:** needed movement nonlocal fraction and median per mouse over all sessions, not just the first two days.
- **Units dropped by the MEC filter:** I checked 4 files by hand (AppleBottom, StickPin, TopHat day 1; Lamarr day 8). Needed: unit-location counts for all single-probe sessions.
- **ed3bc:** needed the paper's test run on the mice that have all days within a shared subset of days.
