**A. Outcomes**

The claims file has 74 claims. The notebook marks 70 tested and 4 blocked, and the ids match. My count is 50 reproduced, 13 partially reproduced, 7 not reproduced and 4 blocked. "Labels" means the deposit's stage labels.

| Claim | Outcome | Reason |
|---|---|---|
| fig1e-reward-rate-doubles | reproduced | Cell 25: ratio 2.17 (tolerance 1.8 to 2.2), p = 6.1e-5. Several other stage rules give a ratio outside tolerance. |
| fig1f-trial-duration | reproduced | Cell 27: stage F = 19.86, p = 0.0005; interaction p = 0.58. |
| fig1g-first-lick-latency | reproduced | Cell 29: stage p = 0.0027; interaction p = 0.091. |
| fig1h-sequence-time | reproduced | Cell 31: stage p = 0.0008; interaction p = 0.26. |
| fig2a-premature-lowers-reward | partially_reproduced | Cell 33: all sessions give slope -0.0240 (within tolerance) but R2 0.117 (limit 0.099). The labelled sessions miss both values. |
| fig2-premature-share-falls | partially_reproduced | Cell 35: late share 16.3% is within tolerance. Early share is 26.0%, not above 30%. |
| fig2b-premature-8lick-share-rises | reproduced | Cell 37: 40.5% to 66.0%, stage p = 5e-5, interaction p = 0.34. |
| fig2c-sequence-time | reproduced | Cell 39: stage p = 0.0014; type p = 0.25; interaction p = 0.14. |
| fig2d-first-lick-latency | reproduced | Cell 41: stage p = 0.002; type p = 0.89; interaction p = 0.67. |
| fig2e-lick-interval-variation | reproduced | Cell 43: stage p = 0.021; type p = 0.11; interaction p = 0.23. |
| fig2f-premature-8lick-tracks-reward | partially_reproduced | Cell 45: slope 0.0242 is within tolerance. R2 is 0.531 or 0.534 (limit 0.526). |
| fig2gh-initiation-peaks-at-criterion | reproduced | Cell 47, reading (a): peak at 2.75 s and all window rules hold. Reading (b) fails. |
| fig2i-quick-switch | reproduced | Cell 49: pooled peak moves from 5.05 or 5.25 s to 3.55 s. The midpoint is 3.75 s, so the margin is thin, and rat 34 alone stays nearer 5 s. |
| figs2-1a-reward-rate-5s | reproduced | Cell 51: 1.01 to 1.71, p = 0.0078. |
| figs2-1b-8lick-share-5s | reproduced | Cell 53: type p = 1.7e-6 with timely higher; interaction p = 0.041. |
| figs2-1cde-no-difference-5s | partially_reproduced | Cell 55: sequence p = 0.52 and variation p = 0.90. The latency p of 0.25 is not a valid test (B3). Read literally on the deposited sheets, all three pass. |
| figs2-1fg-regressions-5s | partially_reproduced | Cell 57: signs and tests hold. Slopes -0.0098 and 0.0096 are far outside tolerance. |
| figs2-1h-initiation-peaks-5s | reproduced | Cell 59, reading (a): peak at 5.05 s and all rules hold. Rats 33 and 34 fail singly. |
| figs2-2cde-similar-licking-cutoff | reproduced | Cell 61: p = 0.082, 0.56 and 0.66. |
| figs2-2fg-learn-upper-limit | not_reproduced | Cell 63: p = 0.31 to 1.0 for the 2.5 to 5 s task under every numbering. See B2. |
| figs2-2-faster-decrease-with-cutoff | reproduced | Cell 65: the area is smaller in all three comparisons (late sessions 1.30 against 1.59). See B2. |
| fig3c-boundary-neurons | partially_reproduced | Cell 67: total 54.3%, exit only 17.9% and both 11.8% fit. Entry only is 24.7% (limit 20.9%). |
| fig3df-low-during-sequence | reproduced | Cell 69: the mean is below 0 in all three classes under every reading. |
| fig3g-inside-port-neurons | reproduced | Cell 71: 13.0% (limit 13.2%). |
| figs3-1a-tonic-neurons | not_reproduced | Cell 73: at most 43 units at the 1 SD rule, against 74 to 90. |
| figs3-1b-types-emerge-early | reproduced | Cell 75: early units per class are 18, 14, 6 and 13. |
| fig4b-entry-activity-timely-higher | reproduced | Cell 77: timing p = 5e-12 (five rats) and 1.5e-10; sequence and interaction are not significant. Direction depends on B6. |
| fig4a-anticipatory-time-course | not_reproduced | Cell 79: no reading puts both peaks in 0.42 to 0.58 s. The larger population peaks at 0.40 s, one bin short. |
| fig4c-movement-start-same | blocked (metadata_insufficient) | Cell 6: rows have no rat, session, age or lick count. |
| fig4de-activity-steps-at-criterion | reproduced | Cell 81: both rules are true for all trials. The 8-lick variant was not run. |
| figs4-1-step-in-5s-task | reproduced | Cell 83: 1.17 against 2.53, p = 0.0009 (26 units). |
| fig4f-no-effect-of-next-wait | reproduced | Cell 85: p = 0.078 to 0.41. |
| fig4g-exit-no-effect-of-wait | reproduced | Cell 87: p = 0.24 and 0.37, if the port exit array is grouped as assumed (B4). |
| fig4i-fewer-late-trials | reproduced | Cell 89: ANOVA p = 5e-8; late below timely p = 1.4e-6. |
| fig4j-activity-falls-after-cutoff | reproduced | Cell 91: rise p = 1.2e-8, fall p = 5.1e-6. |
| fig4k-task-by-wait-interaction | reproduced | Cell 93: interaction p < 1e-8 under three of four normalizations. Division per unit fails (p = 0.80) and is unstable. |
| figs5-1-cue-neurons | partially_reproduced | Cell 95: the tests hold, but 116 units pass, against 27. |
| fig5b-lick-neurons-no-timing-effect | reproduced | Cell 97: eighth lick p = 0.24 to 0.44. |
| fig5-outcome-neuron-share | not_reproduced | Cell 99: the Methods rule gives 21.9 to 23.1% (limit 15.8%). Only the authors' table rule (3 SD, to 800 ms) brings the total to 13.7%. |
| fig5f-reward-neurons | reproduced | Cell 101: rewarded above both others, p < 1e-12. The selection is circular, as in the paper. |
| fig5f-no-reward-neurons | reproduced | Cell 103: both non-rewarded conditions above rewarded, p < 0.001. Rewarded mean is -0.48 or -0.10. |
| fig5f-expected-no-reward-neurons | partially_reproduced | Cell 105: the tests hold. The ratio is negative or 3.3 to 3.6, and 2.30 in the authors' table (limit 2.2). |
| fig5g-expected-no-reward-discriminates-best | reproduced | Cell 107, reading 1: p < 1e-8 against both. Reading 2 fails against the no-reward group (p = 0.11). |
| fig5h-licking-same-in-unrewarded | blocked (data_missing) | Cells 12 and 13 show no lick times or lick histograms. |
| fig6b-exit-activity-reports-sequence | reproduced | Cell 109: sequence p = 2.6e-7; timing p = 0.35. |
| fig6c-exit-movement-same | blocked (data_missing) | Cell 5: the exit sheets are the entry traces shifted by 1 or 18 samples. |
| fig7b-adolescent-reward-rate | reproduced | Cell 111: 0.76 to 1.99, p = 1.9e-6; correct trials 35% to 66%. |
| fig7c-adolescent-premature-8lick-rises | reproduced | Cell 113: 25% to 67%; stage and timing p < 1e-8. |
| fig7d-adolescent-8lick-tracks-reward | reproduced | Cell 115: slope 0.0263, p = 1e-22. R2 of 0.676 fits the printed F, not the printed 0.067. |
| fig7e-adolescents-learn-interval | reproduced | Cell 117: peak at 2.55 s, 0.94 above 0.80. This covers 10 of the 20 late sessions, from three rats. |
| fig7f-adolescents-more-premature-per-reward | reproduced | Cell 119: age p = 7.6e-6; late ratio 2.05. |
| fig7g-premature-8lick-per-reward | reproduced | Cell 121: age p = 0.0002; stage p = 0.83; interaction p = 0.14. |
| fig7-same-reward-rate | reproduced | Cell 123: p = 0.20. One alternative stage rule gives p = 0.027 with adolescents higher. |
| figs7-1abc-same-speed-as-adults | partially_reproduced | Cell 125: duration p = 0.17 and latency p = 0.86, but sequence time p = 0.0009. |
| figs7-1abc-faster-with-training | reproduced | Cell 127: stage p < 1e-4 for all three. Duration has 17 pairs, without rat 49. |
| figs7-1efg-premature-like-timely | partially_reproduced | Cell 129: variation p = 0.65. As deposited, latency p = 0.0003 and sequence p = 0.030; corrected latency gives p = 0.053 (B3). |
| figs7-1d-no-reward-cost | reproduced | Cell 131: p = 0.17 on computed shares. The deposit's listed percentages give p = 4.5e-6 (B8). |
| figs7-1i-movement-start-same | blocked (metadata_insufficient) | Same file and same gap as fig4c. |
| fig7h-same-proportions | not_reproduced | Cell 133: p = 2e-7 for the deciding test, and p < 0.01 in all twelve variants. |
| fig7j-adolescent-entry-activity | partially_reproduced | Cell 135: timing p = 1e-36, but sequence p = 0.044. None of the 363 rows is a single unit (B7). |
| figs7-3b-reward-neurons | reproduced | Cell 137: rewarded above both others, p < 1e-13. |
| figs7-3b-no-reward-neurons | reproduced | Cell 139: both above rewarded, p < 0.004. |
| figs7-3b-expected-no-reward-neurons | reproduced | Cell 141: premature above both, p < 1e-10. |
| figs7-3f-adolescent-exit-activity | reproduced | Cell 143: sequence p = 8e-27; single units give p = 1e-19. |
| fig7k-outcome-activity-no-age-effect | not_reproduced | Cell 145, 2.5-s rats: reading 1 p = 0.020, authors' groups p = 0.032. Reading 2 (p = 0.080) would reproduce it, so this is fragile. |
| fig7l-exit-activity-no-age-effect | reproduced | Cell 147: age p = 0.66; sequence p = 5e-25. Single units agree. |
| fig7m-steeper-neural-modulation | partially_reproduced | Cell 149: p2 is higher in adolescents (1.08 against 0.74), but p = 0.24 and the adult value is outside tolerance. See B5. |
| fig7n-steeper-initiation-curve | reproduced | Cell 151: deposited late curves give 0.700 and 0.404, p = 1e-126. See B9 on which trials they hold. |
| fig7n-share-by-5s | reproduced | Cell 153: deposited late curves give 50.1% and 70.6%. |
| fig7o-slopes-correlate | not_reproduced | Cell 155: the main reading gives R2 0.24, p = 0.15. All-trials classification gives p = 0.019 and R2 0.51, which would be partial. The authors' own coefficients return 0.833. |
| figs7-4j-nonimplanted-premature-per-reward | reproduced | Cell 157: age p = 0.0084. |
| figs7-4k-nonimplanted-premature-8lick | reproduced | Cell 159: age p = 0.013; training p = 0.066. Other stage rules make training significant. |
| figs7-4dh-nonimplanted-regressions | partially_reproduced | Cell 161: over all sessions the adolescent slope (0.030) and R2 (0.34) miss. All four values fit only without the sessions labelled NA. |
| figs7-4l-nonimplanted-steeper-curve | reproduced | Cell 163: 1.262 and 0.849, F(1, 5652) = 170.3, as printed. |

**B. Problems**

1. **[affects a conclusion]** Cell 0 says the dataset has no code, and the notebook never mentions the authors' published code.
   - Dryad's metadata for version 196259 links it as related software: https://doi.org/10.5281/zenodo.5649232. It holds 17 MATLAB files, including `histfinalITIdraft_SC.m`, `seleccionsesion.m`, `acelerometro_SC.m` and `Figures_PSTH_population_SC.m`.
   - The claims file asks the author to look for this code. Its header places it in the Dryad deposit, which is also inexact.
   - In a partial read I found no rule for the outcome groups that matches the Methods.
2. **[affects a conclusion]** `wait_histogram` and `area` (cells 63 and 65) smooth first and then set the peak to 1.
   - The linked code divides by the peak first, then smooths, and sums areas from the unsmoothed curve. The paper leaves the order open, and only one order was run.
   - On synthetic sessions of 150 trials the two orders gave areas of 1.64 and 1.13, with a correlation of only 0.56. This could change figs2-2fg and possibly figs2-2-faster-decrease.
   - The 3-bin span that MATLAB's `smooth(…, 4)` uses was run for peaks but not for areas.
3. **[affects a conclusion]** Some session sheets hold the wrong measure (cell 7).
   - For rats 33 and 34, the timely "latency" values equal the interval variation. Six of the nine pairs in the figs2-1cde latency test are therefore not latencies.
   - For rats 21, 25 and 26, the premature-timely "sequence" sheet repeats latencies. The sequence test in figs7-1efg is valid only for rats 45, 47 and 49 (p = 0.15).
   - Cells 55 and 129 show partial corrections, but no valid nine-pair latency test exists.
4. **[affects a conclusion]** The grouping of the port exit array used for fig4g is assumed.
   - Cell 11 shows layer 1 is identical in `ITI_salida` and `ITIp_salida`, so one of them is mislabelled. The clock check in cell 3 covers port entry only.
   - `by_wait` applies shares fitted on port entry. In a synthetic test, a grouping by the next wait produced plausible flat values with no error. A wrong grouping would favour the claimed null result.
5. **[affects a conclusion]** fig7m departs from its criterion.
   - It uses ten intervals, not the eleven listed for Figure 7M (df 14, not 16), and all trials, not 8-lick trials. The cell output does not say so.
   - The deposit appears to hold only the ten-interval set. fig7o inherits the same departure.
6. **[does not affect a conclusion]** `entry_exit_table` swaps the timely and premature codes.
   - Code 2 clearly matches the timely histograms (rank correlation 0.88 and 0.92). Code 1 is not shown to be premature: in cell 10 it matches the premature histogram no better than code 2 in three of four comparisons.
   - The independent histogram test in cell 77 (p = 1.6e-12) supports the direction for fig4b.
7. **[affects a conclusion]** The adolescent rows of the authors' table contain no single units: 0 of 363 (cell 135) and 0 of 305 (cell 143).
   - fig7j, figs7-3f and the main fig7l test therefore run on clusters flagged as not single. Single-unit histograms support the main effects, but cannot test sequence or interaction for fig7j.
8. **[affects a conclusion]** The computed and listed premature percentages differ by more than 1 point in 112 of 480 sessions (cell 16).
   - figs7-1d is reproduced with one and reversed with the other. The computed version matches the paper's R2 (0.022 against 0.026), so I accept it, but the cause is unexplained.
9. **[does not affect a conclusion]** Cell 17 does not settle whether the deposited cumulative curves hold all trials or 8-lick trials.
   - The gaps are 0.027 and 0.042. The check ignores that the authors' histograms use bin centres, so edges fall 0.05 s later.
   - On the same ten adolescent sessions the two versions give p2 of 0.562 and 0.571, so the choice matters little. The gap from 0.70 comes from the three rats without single-trial data.
10. **[does not affect a conclusion]** The 8-lick variant was not run for fig4de, figs4-1, fig4g, fig4j and fig4k, although the criteria ask for both. Cell 11 gives a fair reason (the 8-lick layer does not look like 8-lick trials), but the claim cells do not say so.
11. **[does not affect a conclusion]** `U.correct` averages rewarded and unrewarded histograms with equal weight, whatever their trial counts. This is noted only in a code comment.
12. **[does not affect a conclusion]** `late_waits` drops trials that share a type and waiting time within a session, while `eight_curves` keeps them. Cell 117 also blanks the first bins (`x > 0.8`) without explanation.
13. **[does not affect a conclusion]** Reward rate reading (b), session medians, and SD over single trials were not run. The deposit lacks the data, but the claim cells do not say so.

**Checks that passed**
- `rm2x2` matches statsmodels, and `mixed` matches the equivalent t-tests.
- `fit_logistic` recovers known parameters, and `compare_slopes` has a 4% false positive rate.
- `_groups` recovers trial shares exactly, and the analysis windows select the stated bins.
- `outcome_groups` sorts constructed units correctly.
- The 80 ms bin is supported by both the spike-size and clock checks.
- No model is trained and tested on split data, so there is no leakage of that kind.

**Blocked claims, checked on Dryad**
- The API lists 11 files for version 196259. The hash prefixes I compared match cell 0. No file name suggests lick times or labelled accelerometer data.
- Version 161133 has the same accelerometer file (same size and hash prefix), so it does not help.
- **fig5h:** no part is testable.
- **fig6c:** no part is testable from these sheets.
- **fig4c and figs7-1i:** a pooled timely against premature comparison over trials is possible, but it would mix ages and lick counts and could not decide either claim.

**Claims file against the paper**
- I found no misreading that changes an outcome in the passages I compared (Methods and the legends I read). The only correction is the code location in B1.

**C. What I could not check**

- **Port exit grouping (fig4g):** needs the clock check of cell 3 repeated for `ITI_salida`, plus shares fitted on that array.
- **Area order (figs2-2fg, figs2-2-faster-decrease):** needs areas with the peak set before smoothing, and with a 3-bin span.
- **Interval bounds:** `MisIntervalos` is never printed, so the ten intervals are not confirmed from the files.
- **Identity of the deposited curves:** needs cell 17 repeated with edges at bin centre plus 0.05 s, and for adolescents.
- **Per-rat slopes (fig7o):** the authors' behavioural p2 values (1.4 to 2.7) are far from the notebook's (0.29 to 1.39). Fits over several ranges would show why.
- **Premature code (B6):** needs code 1 compared with histograms of premature trials for single units, by rat.
- **Sessions labelled NA (figs7-4dh):** needs the README's text on that label. I did not open the README or any data file.
- **Figures:** only the paper's text was available, so values shown only in plots were not checked.
