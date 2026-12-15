**Verifier report, round 1: Karlsson & Frank (2009) on CRCNS hc-6**

**A. Outcomes**

The claims file has 44 claims. My outcomes: 15 reproduced, 10 partially reproduced, 18 not reproduced, 1 blocked.

Across the whole notebook, SWR counts match the paper closely (cell 37/40: 4656 awake and 27990 quiescent SWRs in Rests 2–3, against the paper's 5442 and 28003). So do the place-cell counts (243 against 244). Even so, candidate events are only about 35–55% of the paper's counts in every condition. Where the claims file gives a candidate count with a tolerance, I count a missed count against the claim.

| claim | outcome | reason |
|---|---|---|
| behavior-alternation | partially_reproduced | Outbound is above chance on 17 of 18 animal-days from day 2 (cell 17). Inbound is ≥0.90 on only 15 of 21 animal-days. Every E1 day 1 fails (0.81, 0.71, 0.62), so "nearly 100% on all days" fails under both readings. |
| figs3-distinct-representations | reproduced | E1–E1 overlap 0.70 against E1–E2 0.14; rank-sum p = 1.6e-87 (cell 19). |
| e1-local-replay-first-run | partially_reproduced | Main-reading fraction is 0.486, inside 0.47±0.047 under 8 of 18 readings, with z ≈ 14 (cell 21). Candidates are 214–297 against 612±61. |
| e1-local-replay-second-run | reproduced | Inside 0.424±0.042 under 8 of 18 readings, all of them location on the arms laid end to end (O3 b) (cell 23). The main reading gives 0.528, outside. No single reading fits both run 1 and run 2. |
| choice-point-replay | reproduced | Meets the criterion only nominally: 0.025 of events at the choice point against 0.021 of immobile time (10 cm zone), and 0.031 against 0.030 (20 cm) (cell 25). That is about one event above expectation, with no test; 87% of events are at the wells. |
| rest-awake-e1-replay | partially_reproduced | 0.436 (95/218), inside tolerance under 15 of 36 readings (cell 27). Candidates are 201–271 against 580±58. |
| rest-awake-e1-replay-per-animal | not_reproduced | Con (animal 1) gives 1/5, p = 0.20 under O1 a, and 0/10 under O1 b (cell 29). Fra gives 0.414 against 0.481±0.048. Only the main reading was run. |
| rest-awake-equals-e1-run | reproduced | 0.436 against 0.486; z = −1.10, p = 0.27 (cell 31). |
| fig3a-quiescent-less-replay | not_reproduced | Awake > quiescent at p < 0.001 holds under none of 36 readings. On the main reading quiescent is 0.414 and awake 0.436, p = 0.58 (cell 33). |
| quiescent-60s-less-replay | not_reproduced | Under every reading p > 0.05; on the line-distance readings the 60 s fraction is higher than awake (cell 35). |
| fig3b-quiescent-higher-swr-rates | not_reproduced | The direction is reversed: 77 of 243 cells are higher in quiescence (0.317), against 217 of 244 in the paper (cell 37). |
| fig3c-fewer-cells-quiescent | not_reproduced | The direction is right, but p = 0.023 for candidate events and 4.8e-10 for all SWRs (cell 38). Both miss p < 1e-10. Only O1 a and the main reading were run. |
| fig3d-pairwise-awake-gt-quiescent | partially_reproduced | Awake > both quiescent values at p < 1e-10 under all four readings (cell 41). No reading puts all three R² inside tolerance. The 60 s > 5 s comparison holds only for all E1 cells with both spikes in the same SWR, at z = 4.90 (the paper's printed Z) but p = 9.5e-7, not < 1e-7. Under E1-only cells it reverses. |
| supp-table1-rest2-rest3 | not_reproduced | No reading has all four values inside tolerance with Rest 2 > Rest 3 (cell 43). The E1-only, same-SWR values come closest, and there Rest 3 ≥ Rest 2. |
| decay-control | partially_reproduced | Second-half awake > first-half quiescent at p < 1e-10 under all readings (cell 45). The quiescent R² is never inside 0.0664±0.0066 (0.014–0.083). |
| e2-remote-replay-of-e1 | partially_reproduced | Main reading 0.458, just outside tolerance; inside under 19 of 36 readings (cell 47). Candidates are 212–331 against 442±44. Con contributes 2 events. |
| e2-local-replay-of-e2 | reproduced | Inside 0.446±0.045 under 6 of 18 readings (for example 0.450 on arms laid end to end); z ≥ 7.9 (cell 49). |
| e2-immobility-cutoffs | not_reproduced | E2 fractions are 0.333 (2.5 s) and 0.364 (5 s), against 0.457 and 0.474 (cell 51). n is only 15 and 44, and only the main reading was run. |
| fig4m-pairwise-e1-in-e2 | not_reproduced | R² is 0.111 or 0.121 against 0.1736±0.0174, and it does not exceed the E1-only awake-rest value (z = −4.50 and 0.02) (cell 53). |
| ca3-gt-ca1-pairwise | reproduced | E1-only cells, same SWR: CA3 0.2155, CA1 0.1147, both inside tolerance; both F-test p < 1e-200; CA3 > CA1 z = 7.90 (cell 54). |
| ca3-ca1-awake-gt-quiescent | reproduced | Same SWR: CA3 p = 1.6e-17 and CA1 p = 5.3e-32 for all E1 cells; 4.5e-13 and 6.9e-10 for E1-only cells (cell 55). Under the any-two-SWR-spikes reading (O7 b) it fails. |
| joint-replay-counts | not_reproduced | 8 or 10 joint events against 24±2.4 (cell 58). |
| joint-replay-pvalues-uncorrelated | reproduced | R = −0.069, p = 0.63, n = 50 (cell 59). |
| e1-pvalue-vs-e2-cells | reproduced | R = 0.087, p = 0.55 (cell 60). |
| e1-replay-direction-in-e1 | reproduced | 0.83–0.84 moving away (inside 0.795±0.080); binomial p ≤ 5e-13 (cell 62). |
| e1-replay-direction-in-e2 | not_reproduced | 0.609 and 0.612 are significantly above one half (binomial p = 0.012 and 0.0099), and outside 0.538±0.054 (cell 63). |
| joint-replay-direction-uncorrelated | reproduced | Meets the criterion but tells us nothing: n = 8, R = 0.58, p = 0.13 (cell 64). |
| rest4-replay-both-environments | reproduced | Main reading: E1 0.333 and E2 0.469, both inside tolerance (cell 66). n is 36 and 32, against 147 and 128. |
| rest4-e1-decline | not_reproduced | 0.333 against 0.436; z = −1.15, p = 0.25 (cell 67). |
| rest4-pairwise-no-decline | partially_reproduced | With both spikes in the same SWR (O7 a, which the claims file calls the natural reading), Rest 4 R² is significantly lower (0.066 against 0.134, p = 2.7e-13). With any two SWR spikes (O7 b) there is no decline (cell 68). Neither value is inside 0.1129±0.0113. |
| rest4-quiescent-lower | not_reproduced | E1 quiescent fraction is 0.254–0.327 (0 of 36 readings inside tolerance). Awake against quiescent gives p = 0.55 (E1) and 0.64 (E2). Best R² comparison is p = 0.029 (cell 69). |
| rest1-minimal-replay | partially_reproduced | Rest 1 R² is lower than every later session at p < 1e-10 under three of the four readings (cell 71). Awake R² is 0.0026–0.0036 against 0.025±0.0025. Fractions are 0.333 and 0.227 against 0.146 and 0.167, so replay is not "minimal". |
| fig5-first-cell-higher-local-rate-e2 | not_reproduced | Rank-sum p = 0.54 (cell 74). |
| fig5-first-cell-rest4-awake-not-quiescent | not_reproduced | Awake: first-cell mean is below last, p = 0.17, n = 12 (cell 75). |
| supp12-e2-replay-first-cell-rest4 | not_reproduced | Awake p = 0.98 (cell 76). |
| supp11-five-spike-local-rate | not_reproduced | E2 p = 0.54 and Rest 4 awake p = 0.17 (cell 77). The output is identical to cells 74–75; see problem 7. |
| first-spike-asymmetry-control | reproduced | r = 0.12, p = 0.18 (cell 78). |
| physically-possible-trajectories | not_reproduced | 0.376 (summed area) or 0.257 (every bin) against 0.82±0.082. Relevant events are 226 or 274 against 521 (cell 80). |
| no-remote-replay-outside-swr | reproduced | With the 2 cm/s cutoff (reading b): 4 candidate bins, 1 significant (cell 82). Without it: 14 and 3. |
| supp15-replay-low-theta | partially_reproduced | Most events have theta/delta below 1, and some above (cell 84). The low-speed mean is 0.841 or 0.734, outside 0.66±0.066. The high-speed mean is 1.25, inside. |
| rest4-independence | reproduced | All three correlations are non-significant (p = 0.82–0.89, 0.37, 0.49) (cell 86). |
| isolation-distance-control | blocked (data_missing) | Confirmed. The spike files hold one amplitude per spike (data description: Nx7 data; notebook: one amplitude column). The unpacked Ten copy in the bucket (hc-6/tmp/Ten/) holds only eeg, pos, rawpos, spikes, task, cellinfo and tetinfo. No multichannel features exist, so no part can be computed. |
| instability-control | partially_reproduced | All three tests go as claimed: CA1 against CA3 p = 0.71; R with −log10 p = −0.0717, p = 0.0487, in the stated direction; R with immobility p = 0.15 (cell 88). The means 0.113 and 0.106 are outside 0.0942±0.0094 and 0.0856±0.0086. |
| different-tetrode-control | not_reproduced | R² is 0.108–0.115 against 0.1902±0.019. Different-tetrode pairs are not higher than all pairs (p = 0.21–0.49) (cell 56). |

**B. Problems**

1. **[affects a conclusion]** `replay.shuffle_p`: the shuffle test is badly anticonservative for short events. I tested it on random (null) posteriors. The false-positive rate at p < 0.05 is 0.30 with 3 decoded bins and 0.073 with 4. The cause is ties: reversed and identical bin orders give the same R², and the code counts only shuffles strictly above the event's. The paper's wording ("greater than") permits this, but the paper also states the chance level is 5%. The notebook never estimates its own chance level or reports how many decoded bins events have. Every replay-fraction claim and every tolerance comparison may be inflated by an unknown amount.
2. **[affects a conclusion]** Selection, cells 3/5: Fra (the paper's animal 3) is analysed on 10 days, but Supplementary Fig. 2, which I rendered, shows 12 E1 days (experiment days 7–18). Experiment day 9 (file day 4) and day 18 are missing, and the notebook does not show why the schedule filter dropped them. The same figure confirms Con = animal 1 (3 days) and Bon = animal 2 (experiment days 7–14).
3. **[affects a conclusion]** Candidate events are consistently about half the paper's counts, while SWR and place-cell counts match (cells 37/40). The notebook neither diagnoses nor states this. Every count tolerance fails, and the low-n claims are underpowered: per-animal, e2-immobility-cutoffs, rest4-e1-decline, joint counts, and the fig5 and supp12 Rest 4 tests.
4. **[affects a conclusion]** `read_eeg` / `_day_events`: there is no artefact rejection. In cell 11, Fra Rest 2 on days 3, 5 and 12, Rest 4 on day 7, and several Rest 1 sessions have about 0.1–0.4 SWRs per minute even with per-session statistics. With per-day statistics, most Fra days lose almost all SWRs, so every per-day envelope reading (O4 b) is degraded for Fra. This biases the readings comparison and Fra's counts.
5. **[affects a conclusion]** `principal` / `build_day`: Fra units labelled CA2 (10–24 per day) and DG are included as place cells for decoding and pairwise analysis. The paper recorded CA3 and CA1. This inclusion is not stated as an assumption. The O5 rate cutoff does nothing here: every unit is below 1.7 Hz (cell 5), so 5, 7 and 10 Hz give the same cell set.
6. **[affects a conclusion]** Readings not run where the paper leaves a detail open:
   - per-animal, fig3c, e2-immobility, joint counts and the fig5/supp11/supp12 tests use only the main reading;
   - all pairwise claims use only per-session envelope statistics (O4 a), the start-of-SWR speed and pooled E1 maps (O1 a).

   fig3c (p = 4.8e-10, against a 1e-10 threshold) and the per-animal claim could change under other readings.
7. **[does not affect a conclusion]** Cell 77 / claims file, supp11: the first and last of five evenly spaced spikes are the first and last spikes, so the analysis repeats Figure 5 exactly. The paper prints different p-values for the two (p < 0.01 against p < 0.002), which suggests the claims file's reading of the five-spike comparison is not the paper's.
8. **[does not affect a conclusion]** The `replay.py` module docstring says speed is smoothed with a 0.25 s Gaussian, but `speed()` uses the dataset's own `smooth-v` column.
9. **[does not affect a conclusion]** Cells 37/40: awake (imm ≤ 5) and quiescent (imm ≥ 5) overlap at exactly 5 s.
10. **[does not affect a conclusion]** Claims where the outcome rests on choosing the reading that fits: e1-local-replay-second-run (only the arms-end-to-end readings fit) and rest4-pairwise-no-decline (only the any-two-SWR-spikes reading shows no decline).

Helpers I tested on synthetic inputs and found correct: `r2_and_cov` (analytic R² matches 10,000-sample regressions), `track_distance`, `pair_points` (same-SWR filter), `_events` (extension to the mean, 15 ms minimum) and `decode_event`.

**C. What I could not check, and the output that would settle it**

- The distribution of decoded bins per candidate event, and the significant fraction under a "≥" p-value or a cell-identity shuffle. This would size problem 1.
- Why Fra file day 4 and experiment day 18 were excluded: the task epoch types for every Fra day.
- Why candidates are half the paper's: active place cells per SWR, and place cells per day and environment, set against the paper's numbers.
- The CA2/DG effect: the main fractions and pairwise R² with Fra restricted to CA1 and CA3 units.
- Whether the dataset's spike column 5 really is the highest-variance-channel amplitude used in instability-control. The notebook asserts this but never prints the spikes `fields` string.
