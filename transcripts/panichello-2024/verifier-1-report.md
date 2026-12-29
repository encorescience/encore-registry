# Verification report, round 1: doi:10.1038/s41586-024-08139-9, DRYAD kkwh70sct v475316

The claims file has 44 claims: 35 tested and 9 treated as blocked. My outcomes are 20 reproduced, 8 partially_reproduced, 7 not_reproduced and 9 blocked.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| recording-yield | reproduced | 25 sessions, 8,225 units, mean 329.0. The 1,000-spike exclusion cannot be re-applied, because the rasters cover only 12 to 31 min per session. |
| fig1b-performance | partially_reproduced | Pooled values are A 0.950, H 0.867, J 0.982, but there is no task label and the criterion is per task. J (MGS only) passes directly and A passes at every bound shown. H's worst case is 0.733 for an even task mix and 0.704 at q = 0.45. |
| delay-selective-units | reproduced | 43.9% against 44 ± 4.4. |
| edfig1-functional-class-distance | blocked (data_missing) | No unit depth and no fixation offset. |
| fig2c-accuracy-across-sessions | reproduced | 91 of 91 time points have P < 0.001 under all seeds, O1 (b) and O11 (b). |
| fig2c-accuracy-each-session | reproduced | Range 55.5 to 88.0%, inside 53.1 to 64.9 and 80.1 to 97.9. All 25 sessions have P < 0.001 under both test units. |
| fig2d-accuracy-by-location | reproduced | 67.9 to 72.5%, largest P 1.3e-5. |
| edfig2a-confidence-reaction-time | blocked (data_missing) | No reaction time, task or fixation offset. |
| fig3-confidence-lapses | reproduced | Holds only under O2 (b): 25 of 25 sessions, median 3, in every seed. O2 (a) gives 24 of 25 (lowest share 0.45), which fails the criterion. |
| edfig4-microsaccades | blocked (data_missing) | No eye position. |
| edfig5-two-state-model | reproduced | 24 or 25 of 25 sessions, P ≤ 4.2e-6. The criterion accepts a larger count, but the paper has 19. |
| edfig5b-component-modes | reproduced | Reading (b) is within tolerance in all five seeds (lower mode 0.461 to 0.484, bound 0.46). Reading (a) fails in seeds 1, 3 and 4. O11 (b) fails (upper mode 0.999). Monkey A's lower mode is 0.358. |
| edfig5-gaussian-mixture | reproduced | 24 or 25 of 25 sessions with free and equal variances. |
| fig4b-states-per-trial | partially_reproduced | At O4 (a), On is 2.29 (within), and Off is 3.02 or 4.28 (both outside 3.37 to 4.11). At O4 (b) with O2 (a), Off is 4.08 (within) and On is 1.42 (outside). No combination gives both. |
| fig4c-state-durations | not_reproduced | On 165.0 or 142.0 ms (needs ≥ 173.2). Off 102 to 126 ms (needs ≥ 131.5). Only the added "all SGD" variant reaches either range, and it is not a claims-file reading. |
| confidently-incorrect-rare | partially_reproduced | 0.048 and 0.063 per trial, outside 0.11 ± 0.011, but rarer than On and Off. |
| edfig2b-state-predicts-accuracy | blocked (data_missing) | No task or fixation offset, and the rasters end at 1,450 ms. |
| edfig2c-state-predicts-reaction-time | blocked (data_missing) | No reaction time, task or fixation offset. |
| edfig6a-off-states-carry-no-code | reproduced | At O2 (a), the judged reading, On to On is 0.678 (P = 4.3e-5) and no other pairing is above 0.5 significantly. Off to Off is significantly below chance (0.447, P = 0.0009). O2 (b) would be partial, since both cross pairings are above 0.5. |
| edfig6b-no-lfp-phase-relation | blocked (data_missing) | No LFP. |
| edfig6c-background-noise | blocked (data_missing) | No raw action potential band. |
| fig4d-tuning-by-state | reproduced | Interaction P is effectively 0. Peak to trough is 0.249 On and 0.031 Off, null subtracted. 2,346 of 8,225 units are left out. |
| fig4d-variance-explained | not_reproduced | The closest is reading (c), O2 (a): 8.75% and 1.17%, ratio 7.5. Off is outside 0.63 to 0.77 and the ratio is below 10.8. |
| fig4e-on-rates-above-baseline | not_reproduced | The baseline fits (5.30 and 5.65 Hz), but On is -1.30 s.d., above zero in 11 of 24 sessions, P = 0.2. No variant shown is positive on average. |
| fig4e-off-rates-at-baseline | reproduced | P = 0.726. This is weak evidence, because the same measure finds no On effect either. |
| fig4e-off-below-on | not_reproduced | Off minus On is +1.21 s.d., P = 0.11. All variants shown have P ≥ 0.11 and the wrong sign of the mean. Only monkey H goes the paper's way. |
| edfig7-tuning-each-monkey | reproduced | In A, H and J the interaction P is ≤ 3.6e-106 at base, and the On peak exceeds the Off peak. |
| ccg-prevalence | partially_reproduced | Under O5 (a), O6 (b), reading (b), the percentage is 1.19% and the total 11,937, both within tolerance. The matching pair count is not printed. This may be fully reproduced (problem 1). |
| ccg-distance | blocked (data_missing) | No unit depth. |
| fig5d-example-session | blocked (metadata_insufficient) | The session is not named, and the criterion says a matching value is not evidence. |
| fig5f-manhattan-delay | reproduced | Base mean z 4.10, 24 of 25 sessions, P = 2.1e-5. O6 (b) weakens it to P = 0.013, or 0.067 with O7 (b) and O5 (a). |
| fig5f-manhattan-on | reproduced | Base P = 0.076, the judged reading. Fragile: mean z is +8.77, and all O5 (b) variants have P < 0.007 (problem 2). |
| fig5f-manhattan-off | reproduced | Base mean z 8.74, P = 1.5e-5, and P < 1e-4 in every reading. See problem 3 on what it shows. |
| edfig7-manhattan-each-monkey | partially_reproduced | Whole delay and Off hold in all three monkeys. Monkey H is also significant during On (z 23.86, P = 0.023). |
| edfig9a-pair-firing-rates | partially_reproduced | All eight locations: P = 1.5e-10. Locations 1-4 (5.0e-6) and 5-8 (4.3e-7) also differ, under both numberings. |
| edfig9b-matched-delay-and-off | reproduced | Delay z 2.70, P = 3.4e-5. Off z 5.11, P = 1.5e-5. Given edfig9a, the "matched" sets are not rate-matched here. |
| edfig9b-matched-on | reproduced | Base P = 0.071, as fragile as fig5f-manhattan-on. O5 (b) gives P < 0.01. |
| fig6b-cross-temporal-generalization | reproduced | 91 of 91 test times under both readings and all five seeds. |
| edfig10a-dpca-variance | not_reproduced | (a) 53.8, 18.3, 21.3 with 20 components. (b) 2.5, 0.81, 0.92. Time does not exceed the interaction in any version, so the partial condition fails too. |
| edfig10bc-dpca-first-component | reproduced | Cue leads in 20 sessions (tolerance 18.9 to 23.1). In the other five, time leads and cue is second. |
| edfig10d-single-unit-anova | partially_reproduced | (a) 73.4, 39.4, 16.0%. Only cue is within tolerance, but the order holds. |
| fig6c-proportions-of-pairs | partially_reproduced | Jointly selective pairs are 1.53 to 1.65% under O8 (b), within tolerance. Connected pairs are at most 0.539%, against 1.4 ± 0.2. |
| fig6d-joint-selectivity-connectivity | not_reproduced | No reading is above 1 with P < 0.05. Some means are near 2.5 (2.41, P = 0.91), but the medians are mostly near or below 1. |
| unit-participation | not_reproduced | At most one of three values fits under any reading. The joint share is 0.9 to 3.1%, against 10.4. |

## B. Problems

1. **[affects a conclusion]** *Ensembles cell 9, ccg-prevalence.*
   - The printed "pairs" is the per-location mean (`ok.sum(0).mean()`). Reading (b) uses a different denominator, `ok.any(1).sum()`, which is never printed.
   - For O5 (a), O6 (b), the cell shows 38,813 pairs, outside 41,062 to 63,566.
   - The union of pairs over all O6 readings averages 47,773 per session (cell 7 output). I estimate about 45,000 pairs for reading (b), which is within tolerance.
   - If that is confirmed, all three values fit and the claim is reproduced under this reading.

2. **[affects a conclusion]** *Ensembles cells 1, 6 and 7: `N_DELAY`, `N_STATE`, `N_VARIANT`, `MAX_PAIRS`.*
   - The criteria ask for 50 shuffles (delay) and 25 (states). The notebook uses 12 for base readings and 4 for variants, and caps graphs at 25,000 pairs in 14 sessions.
   - The notebook states this. The reduced power favours the two claims of absence (fig5f-manhattan-on, edfig9b-matched-on), whose base P-values are 0.076 and 0.071.
   - A z from 4 shuffles is very unstable (means of 15 to 66), so the O7 (b) and O2 (b) rows are weak tests.

3. **[affects a conclusion]** *Ensembles cells 15 and 17, On and Off Manhattan distance.*
   - Shuffling trials also shuffles how much time each location spends in a state. Locations that differ only in occupancy can therefore give z > 0.
   - I ran `E.graphs` on independent Poisson units with no ensembles:

     | Occupancy across locations | Mean z | P |
     |---|---|---|
     | 0.2 to 0.6 | about 8.6 (12 of 12 above zero) | 0.0005 |
     | 0.3 to 0.5 | 3.5 | 0.023 |
     | 0.35 to 0.45 | 1.3 | 0.46 |
     | equal (0.4) | 0.8 | 0.20 |

   - The notebook's own output points the same way for Off: the correlation of time in state with number of CCGs is -0.58, negative in 24 of 25 sessions, and 84% of significant CCGs rest on fewer than 10 baseline coincidences.
   - This comes from the paper's method, so the outcome by criterion stands. It does not show cue-specific ensembles during Off states without an occupancy-matched control.

4. **[affects a conclusion]** *Decoding cell 13 and ensembles cell 7, missing readings.*
   - The header opens O11 for every claim that uses DECODER. O11 (b) was run for states on only five sessions, all above 100 units.
   - It was not run at all for SPLIT (fig4d, fig4e, edfig7 tuning), cross-state, cross-temporal or On/Off Manhattan claims. O1 (b) was not run for these either.
   - In the subset, O11 (b) cuts On states to 0.09 per trial, so it could change these outcomes.

5. **[affects a conclusion]** *Decoding cell 13, SPLIT.* One random halving and one seed are used, although other decoder claims use five. fig4d-variance-explained depends on a small Off value (1.17 against an upper bound of 0.77), and fig4e has large opposite effects by monkey (A -5.68, H +3.41). The spread over halvings is unknown.

6. **[affects a conclusion]** *Decoding cell 17.* fig1b is judged per task, but only a bound is available. Counting `target_break` as an error is the author's choice. It moves monkey H's bound at q = 0.45 from 0.765 to 0.704, across the 0.73 threshold.

7. **[does not affect a conclusion]** *Added "all SGD" variant (decoding cell 13, `is_converged`).* It is not a reading of O11 and is labelled as an addition. It should not be used to upgrade fig4c, fig4d-variance-explained (ratio 13.4) or any other claim, nor to overturn fig5f-manhattan-on (P = 0.038).

8. **[does not affect a conclusion]** *`decode`, `group=5`.* In sessions of 100 units or fewer, shuffled fits leave out five trials per location, while real fits leave out one. The stated error of 0.009 at `tol=1e-2` is not shown in any output.

9. **[does not affect a conclusion]** *`signrank`.* The docstring says MATLAB's approximation has a continuity correction. The paper's 1.2e-5 for 25 of 25 sessions matches the uncorrected formula (1.23e-5); the helper gives 1.31e-5. The effect on P is too small to move any outcome.

10. **[does not affect a conclusion]** *`monkey_of`.* The date blocks fit the 10, 8 and 7 sessions, and the dPCA exceptions support the mapping. However, the Fig 2a legend gives 480 units for a monkey A session. The only 480-unit file is 221019, assigned to H, and no A session exceeds 160. The notebook does not mention this conflict.

11. **[does not affect a conclusion]** *Dataset version.* Version 313111 (2024-08-27) is the one published before the paper's Reporting Summary cites the deposit; 475316 dates from 2026-11-23. All 25 session files have different digests in the two versions. The notebook says it did not read the older one, so a data change cannot be excluded as a cause of mismatches.

12. **[does not affect a conclusion]** *Decoding cell 6.* Session 240214 shows cue effects in 16.1% and 11.8% of units before the cue, against 5% expected. The notebook prints this without comment.

13. **[does not affect a conclusion]** *Ensembles cell 5.* The CCG check agrees on 118 of 120 pairs and the two misses are not explained. It covers unmasked rasters only. My synthetic test filled part of that gap: helper and direct translation agreed on all 6,624 pair-by-location cases, including On-like and Off-like masking, and screened and unscreened edge counts were nearly identical.

14. **[does not affect a conclusion]** *Decoding cell 47, `population`.* If one half has no On samples, the whole session becomes NaN, so On uses 24 sessions. The notebook prints the 24 but does not explain it.

**Claims file against the paper.** I found no misreading that changes a test. Three thresholds are the file's own and are labelled so: 0.73 in fig1b, and "more than half" and "at least two" in fig3.

**Other checks that passed**
- All 25 SHA-256 digests printed in the notebook match Dryad's file list.
- On pure noise, the decoder gave accuracy of about 0.50, and On states covered 0.2% of samples or fewer.
- The two ANOVA helpers gave false positive rates of 4 to 5%.
- The converged solver tracked scikit-learn (r = 0.98; my comparison sets differed by one training trial).
- I found no leakage of test trials into training. The z-score across all trials is the paper's method.

**Blocked claims, archive check.** The Dryad API lists 25 `.mat` files and a README for each version, and nothing else. The notebook's variable listing shows six variables: `cueAng`, `cueAngIdx`, `isCorr`, `spks`, `stopCondition` and `tc`. All nine blocks hold. For edfig2b-state-predicts-accuracy, a related check is possible: state at 1,400 ms against correct or incorrect, tasks pooled. It would not meet the criterion.

## C. What I could not check

1. **Pair count for ccg-prevalence reading (b).** Print `ok.any(1).sum()` per session, averaged, for each O6 reading.
2. **On and Off Manhattan at the paper's settings.** Print z with 25 shuffles and all pairs, at least for the base reading.
3. **Occupancy artefact in the real data.** Print time in state per location and session, and z after matching occupancy across the two locations compared.
4. **Stability of SPLIT claims.** Print fig4d and fig4e values for five random halvings, and under O1 (b) and O11 (b).
5. **Why fig4e fails.** The "All" rate is computed in `population` but never printed. Per-session On, Off and All values with the baseline s.d. would show whether a few small-s.d. sessions drive the result.
6. **The two CCG mismatches.** Print the pair, location, both codes and the peak in s.d. units.
7. **README content.** I did not download it, so the README statements quoted in the notebook (sessions per monkey, cue codes) are unverified.
8. **The paper's code.** The repository is not among my materials, so I checked the CCG and state helpers against the Methods and the claims file only.
