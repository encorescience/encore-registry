**Scope.** I read both executed notebooks, the three helper modules, the claims file and the paper. I ran the statistical helpers on synthetic data, read the paper's code at the pinned commit, and queried the DANDI and OSF APIs. I did not re-run the notebook or download the dataset.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| code-db-link | reproduced | All 679 sessions and 66,745 of 66,745 units match. The stability rule returns exactly `db/units.csv.gz`. 94.8 to 98.8% of the code's selective units are selected here (needs 90%). |
| dataset-scale | reproduced | 679 sessions, 883.4 h, 13 subjects, and 4,564,834 fixations overlapping a presentation. The post-selection count, 3.72 M, is outside tolerance, but the criterion accepts either. |
| areas-per-monkey | partially_reproduced | V1, V2, V4 and PIT match exactly. CIT has 9 monkeys (paper 8) and AIT has 8 (paper 7), with zero tolerance. |
| presentation-design | reproduced | 418 sessions at 1.5 s (410 ± 41) and 487 at 16 x 16 dva (487). |
| fig1cde-eye-movements | reproduced | 275.8 ± 48.5 ms, 49.7 ± 4.7 ms and 5.42 ± 0.93 dva, all within tolerance. |
| fig1g-fr-follows-presentation | partially_reproduced | The mean rises in all six areas, but CIs separate only in V2 and PIT, plus CIT in 2 of 5 seeds. V1, V4 and AIT fail, and V1 does not return to baseline. |
| fig2b-face-neurons | partially_reproduced | Main reading: 7,584 neurons (limit 6,943) fails, 2,901 face neurons passes, and 38.25% sits on the lower limit. All three pass only when restricted to the code's 127 sessions with the `half` reading (6,268; 2,655; 42.4%). |
| fig2b-fsi-correlated | reproduced | r = 0.626 to 0.645 with P < 1e-4 under the criterion's two readings. It fails under the Methods' nonface rule (r = 0.51; problem 1). |
| fig2b-few-fsi-differ | partially_reproduced | Counts miss under every reading (64 to 164 against 39; 193 to 506 against 108). Both fractions are below 5% only under `half` (2.1 to 3.0%); `1sd` gives 5.4% of all neurons. |
| fig2e-face-responses-follow-fixation | reproduced | Nonface-to-face is higher after onset in M1 to M3, with significant bins before 0 ms in all three (M3 from -95 ms), under every reading and seed. |
| fig2e-face-adaptation | reproduced | The 0 to 200 ms median is lower for face-to-face in all monkeys, with significant bins from about 85 ms. M1 is marginal (0.524 against 0.540) and reverses under the Methods' nonface rule (0.543 against 0.540). |
| ed1-large-saccades | reproduced | Significant bins lie before 0 ms in all three monkeys (M3 from -65 ms; only -5 ms under the Methods' nonface rule). |
| fig3b-visually-selective | reproduced | 63,735 units, 26,448 selective, 41.5%. All latency and stability readings are within tolerance. |
| fig3c-gaze-specific | reproduced | 96.3% higher and 62.7% significant with the test the criterion names. The equal-split variant gives 75.5%, so the second figure depends on the code's pair allocation. |
| fig3e-example-neuron | reproduced | With all pairs, 0.556, 0.288, 0.593 and 0.338 are all within tolerance. |
| fig3h-gaze-specific-dynamics | reproduced | Every area has significant bins in both directions, under both tests, both time grids and all seeds. |
| ed2a-within-between | reproduced | Holds for both pair types when pooled. Per area, between-presentation PIT (n = 173) shows none. |
| ed2bc-zeroth-vs-nonzeroth | partially_reproduced | Return r = 0.293 and median difference +0.029 pass. Same-image r = 0.256 (0.35 ± 0.035) and difference 0.063 to 0.068 (0.08 ± 0.008) fail. Return P = 8e-11 misses 1e-156, and the return mean difference is negative (-0.017). |
| fig4a-spatial-precision | partially_reproduced | Holds to 0.25 dva in V2, V4 and AIT, but only to 0.5 dva in V1, PIT and CIT, under all seeds. |
| fig4c-no-integration | partially_reproduced | The ordering holds in 23 to 29 of 30 bins, never all, so (a) fails strictly in every area. CIs separate in 0 to 12 of 30 bins, so (b) fails. Return minus distant is positive in every monkey. |
| fig5ab-latency | partially_reproduced | Under the code's input rule, V1, AIT and PIT pass and latency increases to AIT. The V2 negative latency is -9.4 ms (interval -41 to -23), from 5 neurons. |
| fig5c-fixation-faster-than-image | partially_reproduced | The difference (23.3 ms) and both P values pass. The count (1,864 against 787) and r (0.339 against 0.27 ± 0.027) fail. |
| fig5f-no-individual-face-prediction | reproduced | Under reading (b), unmatched exceeds chance before onset in M1 to M3, and matched does so only after onset. Chance is 0.01, as in the criterion. The code's alignment breaks this in M1. |
| fig5hi-no-individual-feature-prediction | not_reproduced | With FDR per bin and area (the code's family), 24 of 19,158 neurons (0.13%) are significant before onset, and the criterion fails on any. The all-bins family gives 385; the per-bin family gives 0. |
| fig6b-models-predict-free-viewing | blocked (too_large) | Not run. A reduced test looks feasible (problem 3). |
| fig6d-example-rf | blocked (too_large) | Needs a dense 2 x 2 dva patch grid. |
| fig6f-rf-follows-saccade | blocked (too_large) | Needs the RF grid for each time bin and anchor. |
| fig7d-no-expansion-limited-prediction | blocked (too_large) | Same reason, plus match-saccade models. |
| ed9b-well-fit-prediction | blocked (too_large) | Depends on fig6b and fig7d. |

**Blocked claims, checked at the source.**
- **DANDI:** the version holds 2,037 NWB files (679 raster, 679 image, 679 behaviour) and no images or model features.
- **OSF sde8m:** lists `Stimuli.z01` (4.29 GB), `Stimuli.zip` (1.82 GB) and `ttl_events.zip` (90 MB), so the inputs are public and compute is the only limit.

## B. Problems

1. **[affects a conclusion] The Methods' nonface rule is only a side variant (cells 42 to 57; claims file, fig2b-face-neurons).** The Methods say "we considered only nonface fixations on images containing faces". The criterion cites that section but uses "images from folders with face ROIs", which is the code's rule, and does not flag the conflict. This looks like a misreading in the claims file. Under the Methods' rule:
   - Face neurons fall to 2,009 (26.5%).
   - FSI r falls to 0.512.
   - 8.0% of face neurons differ in FSI.
   - M1 adaptation reverses.

2. **[affects a conclusion] Fixation-dot trials are kept for image-onset latency (cell 40).** The notebook says the dataset does not mark them. That is true of the NWB files, but `script_2c` excludes them using event files, and the claims file's header says the TTL events are on OSF. The code keeps 2,400 image-onset estimates against 5,593 here (strict rule), so this may explain part of the failed count and r.

3. **[affects a conclusion] fig6b was blocked without a reduced attempt (cells 60 to 62).** The notebook's own output gives 0.4 h for a median session, against a 5 h limit and about 50 min used by the main passes. One session per area is about 2.4 h of matrix products. That would not meet the full criterion, but it would test whether fits are above zero and similar for zeroth and nonzeroth fixations.

4. **[affects a conclusion] The fig5hi result depends on the FDR family (cell 59).** The paper says only "per analysis". The hits come from five V2 or V4 sessions, mostly in bins from -375 to -175 ms, not just before onset. Neurons in a session share the same matched pairs, so these are not 24 independent findings. The violation is small.

5. **[affects a conclusion] The extra monkeys in areas-per-monkey come from the counting rule (cell 15).** The code's summaries drop AIT/Ot and CIT/Re as rare, which gives the paper's 8 and 7. The notebook's version of the rule also drops CIT/Ve, giving 7 for CIT. The criterion counts all units, so the mismatch stands, but it does not indicate different data.

6. **[does not affect a conclusion] The blocked text contradicts its own output (cell 62 against cell 61).** The text says about 300 h and 20 h; the output says 145 h and 10 h.

7. **[does not affect a conclusion] Undefined null draws are miscounted (`perm_two_conditions_p`).** Undefined draws count as non-exceedances but stay in the denominator, while the paper's code masks them. In my simulations this could halve P for very sparse units (as few as 48% of draws valid). It created no false positives at P < 0.001. The notebook's own check (cell 9) used 1,500 pairs and 12 units, so it could not reveal this.

8. **[does not affect a conclusion] fig1g windows are wider than stated (cell 21).** Bins are 200 ms wide and selected by centre, so "before" reaches +50 ms and "during" covers 0 to 1,600 ms. The failures in V1, V4 and AIT come mainly from spread between monkeys.

9. **[does not affect a conclusion] The fig4c drop is not the one the criterion asks for (cell 37).** The notebook prints peak to last bin; the criterion asks for first to last. The 0 ms bin precedes the response, so the figure shows a rise by that measure. The criterion's first bin is a poor choice.

10. **[does not affect a conclusion] The fig5f alignment departs from the code (cells 56 and 57).** Match responses are aligned to the second fixation. I confirmed that `script_1b` indexes the first. The notebook's choice fits the paper's description, is disclosed, and is shown both ways.

11. **[does not affect a conclusion] The 4-dva match rule is not in the code (cell 58).** I confirmed that `script_2b` never checks it. The paper states it, so applying it is right, and it is disclosed.

**Helpers that passed synthetic checks.** `mannwhitney_greater` and `wilcoxon_greater` equal SciPy. `self_consistency` equals the symmetrised Pearson r. `sample_pairs` matches brute force, `match_pairs` obeys its distance rules, and `crossing` recovers known latencies. I found no invented values. Model train/test leakage does not arise, because no model was fitted.

## C. What I could not check

- **NWB contents.** I relied on printed outputs for unit counts, lags and rates. Array regions and tracker lags come only from the code's tables, so the files cannot confirm them.
- **Effect of the fixation-dot trials.** Needed: cell 41 repeated with those trials removed using the OSF events.
- **Whether the 24 fig5hi neurons are robust.** Needed: their P values, valid-null share, number of distinct match pairs, and results under full-data seeds and the code's 10-ms grid.
- **Why 31 more sessions have valid FSI than the code analysed.** Needed: those sessions' image sets, and the counts for the 127-session subset under latency a.
- **ed2bc same-image mismatch.** Needed: r and differences restricted to the code's own selected units.
- **Model claims.** Needed: fig6b fits for at least one session per area.
- **fig6d conventional RFs.** Needed: a statement of whether any session in the dandiset is a flashed-stimulus mapping session. The notebook does not say.
