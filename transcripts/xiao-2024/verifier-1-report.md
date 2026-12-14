**A. Outcomes**

The claims file has 29 claims. The notebook tests 13 and treats 16 as blocked.

| Claim | Outcome | Reason |
|---|---|---|
| code-db-link | reproduced | Cell 18: all 679 sessions match, and 100% of the code's units are found. The code's stability rule run here gives exactly db/units.csv.gz (symmetric difference 0). 98.8% of the code's visually selective units are selected here, against a bar of 90%. Caveat: 19 sessions are matched by time order alone (cell 15). |
| dataset-scale | reproduced | Cell 20: 679 sessions, 13 monkeys, 883.4 h. Fixations overlapping a presentation number 4,564,838, inside 4.6M ± 0.46M. The other two counts fall outside: 6.57M (all fixations in the files) and 3.72M (after selection F). The criterion allows either a before-F or an after-F count. |
| areas-per-monkey | not_reproduced | The main reading cannot run: I confirmed the asset metadata has no anatomy or electrode location. The variant, using the code's region table, gives CIT 9 and AIT 8 monkeys against the paper's 8 and 7, and the criterion requires an exact match (cell 22). The code's array table gives the same 9 and 8. |
| presentation-design | reproduced | Cell 24: 418 sessions have a modal duration of 1.5 s (410 ± 41), and 487 have 16 × 16 dva images (487 ± 48.7). The ranges also match. |
| fig1cde-eye-movements | reproduced | Cell 26, across monkeys: fixation 275.8 ± 48.5 ms, saccade 49.7 ± 4.7 ms, saccade size 5.42 ± 0.93 dva. All are within tolerance, including the s.d. of fixation duration. |
| fig1g-fr-follows-presentation | not_reproduced | Cell 28: the rule holds only in V2 and PIT. In V4, CIT and AIT the bootstrap CIs over monkeys for the pre-onset and presentation windows overlap. In V1 the rate after offset (0.871) is above the presentation rate (0.811). The point estimates rise in every area, so the failure comes mostly from the criterion's strict rule that the CIs must not overlap. |
| fig2b-face-neurons, fig2b-fsi-correlated, fig2b-few-fsi-differ, fig2e-face-responses-follow-fixation, fig2e-face-adaptation, ed1-large-saccades, fig5f-no-individual-face-prediction | blocked (other: not run in the time limit) | Not a data limit. The archive holds the rasters, ClusterFix fixations and saccades, and image names per presentation. The face ROIs and RF table are code-repo inputs the claims file allows. All of it could be tested. |
| fig3b-visually-selective | reproduced | Cell 31: with the code's U, 66,745 units and 27,024 selective (40.5% of units after U, 40.7% of valid units). With the Methods' U, 63,734 and 26,261 (41.2%). All are within tolerance, and the result is stable across seeds (cell 32). Latency reading (a) was not run. |
| fig3c-gaze-specific | reproduced | Cell 34: 96.4% (Methods U) or 96.0% (code U) have return above same-image self-consistency, against 95.7 ± 9.6. 66.1% or 65.2% are significant with FDR over all units, against 60.7 ± 6.07. Both significant fractions are close to the 66.77 upper bound, and they come from 1,000 permutations (problem 1). |
| fig3e-example-neuron | reproduced | Cell 36, plain pairs: 0.562, 0.281, 0.594 and 0.341, all within tolerance and stable over four seeds. Decorrelated pairs fail (0.135 against 0.29), but the criterion accepts either. |
| fig3h-gaze-specific-dynamics | reproduced | Cell 38: every area has significant current-above-previous bins after onset (6 to 13) and previous-above-current bins before onset (4 to 15). The two-sided variant gives the same, and the result is stable over seeds (cell 39). |
| ed2a-within-between | reproduced | Cell 41, pooled reading: within and between pairs each have 13 bins after onset and 15 before. Per area, PIT between-presentation has 0 significant bins, so only the pooled reading holds. |
| ed2bc-zeroth-vs-nonzeroth | partially_reproduced | Cell 43, return: r 0.289, mean difference 0.030, P = 2.7e-178, all pass. Same-image: mean difference 0.077 and P = 0 pass, but r = 0.272 is outside 0.35 ± 0.035. The criterion requires both r values. |
| fig4a-spatial-precision | partially_reproduced | Cell 45: in V1 and PIT the 0.5 dva value is the highest, not the 0.25 dva value (0.205 against 0.200, and 0.289 against 0.287). No rise exceeds the m.a.d. in any area. This meets the criterion's "holds down to 0.5 dva only". |
| fig4c-no-integration | blocked (other: time) | Testable from the archive: presentation and fixation times, positions and rasters are all there. |
| fig5ab-latency, fig5c-fixation-faster-than-image | blocked (other: time) | Re-estimating latency is heavy compute but needs only archive data. Nothing is missing. |
| fig5hi-no-individual-feature-prediction | blocked (other: time) | Testable from the archive. |
| fig6b-models-predict-free-viewing, fig6d-example-rf, fig6f-rf-follows-saccade, fig7d-no-expansion-limited-prediction, ed9b-well-fit-prediction | blocked (too_large / other: compute; images outside the archive) | I confirmed the 2,037 assets are all NWB and the stimulus templates are empty references (`external_file`, data shape (0,0,0)). The images are only on OSF, which the claims file allows. Nothing in these claims can be tested from the archive alone. |

**B. Problems**

1. [does not affect a conclusion] Cell 7 / `run_all`, `perm_p_rsc`, `perm_p_diff`: the per-unit tests use 1,000 permutations, where the claims file and the code use 10,000. The notebook states this but does not justify it. It coarsens P to a floor of 1/1001 before the BKY step. fig3c's significant fractions (66.1% and 65.2%) are within 0.7 to 1.6 points of the tolerance edge, so the outcome there is fragile.
2. [could affect a conclusion] Cell 43 / `process_session`, ED 2b,c: "nonzeroth" is taken as all fixations with ord ≥ 1. No reading of script_2d `ifix_sel 1` is checked; it might mean only the first nonzeroth fixation. No minimum pair count is applied, and no pairs-per-unit output is shown. Zeroth-only same-image pairs are few per unit, which would attenuate r across units. This could explain the failing 0.272.
3. [does not affect a conclusion] Cells 31 and 34: latency reading (a), re-estimation, is not run for fig3b and downstream claims. Reading (b) is the paper's own output table. Reading (c), the region defaults, gives similar counts (26,607), which supports robustness.
4. [does not affect a conclusion] `TC_TIMES` (cells 38 and 41): only the Methods time-course reading (50-ms bins in 25-ms steps) is run. Claim fig3h asks for both readings of T; the code's 10-ms moving average is not run. The main reading passes.
5. [does not affect a conclusion] `process_session`: the raster `starting_time` is never read. Spike row 0 is assumed to be t = 0 on the behaviour clock. The clock checks in cell 12 support this for most sessions, but the 12 sessions where no check passed are still included.
6. [does not affect a conclusion] `fixation_table` / `select_fixations`: presentation `position` has no unit (cell 14), and it is subtracted from fixation positions in dva without checking its values.
7. [does not affect a conclusion] Cell 26: 877 saccades longer than 100 dva (the largest 15,497 dva, for example in Pa210217) are kept in the saccade-size means. By my bound, the shift in the cross-monkey mean is at most about 0.3 dva, which stays inside tolerance. The notebook does not test it.
8. [does not affect a conclusion] `process_session`, `u_methods`: "more than 50% different" is implemented as h2/h1 in [0.5, 1.5] without being stated as an assumption. Both U readings give the same outcomes.
9. [does not affect a conclusion] Cell 28, fig1g: the claims file's rule of non-overlapping marginal CIs ignores that the bootstrap is paired across windows. The pre-onset window may include the fixation-dot period. Neither point is a notebook error. Cell 29's plot omits `exclude_rare`.
10. [does not affect a conclusion] `map_code_sessions`: for the 19 sessions matched by time order, same-day latency and lag tables could be swapped without detection.
11. [does not affect a conclusion] Cell 20: the notebook labels fixations overlapping a presentation as "before selection F". The count of everything in the files is 6.57M. The paper's "fixations on … images" supports the notebook's choice.
12. Helper tests on synthetic inputs gave correct results: `return_pairs`, `window_rates`, `presentation_duration`, `exclude_rare` and `bky`. The null rejection rates of `hier_perm`, `perm_p_rsc` and `perm_p_diff` at P < 0.05 were 0.037 to 0.055, so they are calibrated.

**C. Not checked, and the output that would settle it**

- Raster `starting_time` across sessions: print its distinct values.
- Presentation positions: print their range per session and confirm they are in dva.
- ED 2b,c: show the distribution of zeroth-only pair counts per unit, r recomputed with a minimum pair count, and the "first nonzeroth fixation only" reading.
- fig3c: the significant fraction with 10,000 permutations.
- fig1cde: saccade size per monkey after excluding fixations outside the screen.
- fig1g: the distribution of intervals from offset to the next onset, the per-monkey values, and a CI of the paired difference (presentation minus pre-onset).
- fig3h and ed2a: the code's T reading.
- areas-per-monkey: unit counts per monkey in the extra CIT and AIT monkeys, to see whether a per-plot inclusion explains 8 and 7.
