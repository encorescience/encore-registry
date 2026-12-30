**Verifier report, round 1: doi:10.7554/elife.93994 on DRYAD:v9s4mw78c (version 418976)**

The claims file holds 43 claims. The notebooks test 33 and block 10. My outcomes for the 33 are 20 reproduced, 10 partially_reproduced and 3 not_reproduced. I agree with all 10 blocks.

Cell indices are 0-based. BE = `behaviour_and_events`, DR = `distance_regressor`, EQ = `equalised_data_and_other_decoders`. "Code" is the paper's linked repository at commit 2b74d2c.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1s1-withdrawal-times-no-3s-peak | reproduced | No bin from 2.6 to 3.4 s passes the limit: (a) maximum 57 against 71.8, (b) 36 against 68.9 (BE 21). The rule is weak (B9). |
| fig1s2-behavior-changes-with-lobsterbot | blocked, data_missing | There are no pre-surgery sessions (BE 11–12). |
| fig1s2-licks-drop-and-recover | blocked, data_missing | Same reason. |
| aw-ew-trial-proportions | blocked, data_missing | The pre-surgery readings cannot be run. The readings that can be run all miss: avoidance 49.63% and 47.96% against 65.11 ± 6.51; control sessions 74.37% and 73.43% against 88.96 ± 8.90 (BE 23). |
| recorded-units-pl-il | reproduced | Exact match: 632 units, 379 PL, 253 IL, 57 to 198 per rat, 15.8 per session (BE 25). |
| fig2b-few-units-spatial | blocked, methods_underspecified | No measure is named. Maps are shown, but the unit numbering is an assumption (BE 27). |
| fig2d-distance-decoded-above-shuffle | reproduced | 16.85 against 22.60 cm, t(39) = −10.2. It also holds with contiguous folds (19.62 cm) and last-step weights (16.84 cm) (DR 11–12). |
| fig2d-no-pl-il-difference-distance | reproduced | Region p = 0.935, interaction p = 0.747, stable over seeds (DR 14). |
| fig2s1-ann-against-other-decoders | reproduced | Network 16.86 and forest 13.62 cm; the other algorithms 18.32 to 19.86 cm. One fold of five only (EQ 8). |
| fig2e-outbound-inbound-equal | reproduced | p = 0.118 on the criterion's definition. The variant ending at the first beam break gives p = 0.026 (DR 16). |
| door-closed-decoding | reproduced | 11.93 cm; t = −12.14 against shuffled and −10.34 against the full data (DR 18). |
| control-decoding-above-shuffle | blocked, data_missing | The nine control sessions have behaviour only (BE 11). |
| fig2f-control-less-accurate | blocked, data_missing | Same reason. |
| travel-distance-equal | blocked, data_missing | There is no control tracking. |
| glm-decoding-error | blocked, data_missing | There is no control error. In the Lobsterbot-only fit, units b = −0.450 and site p = 0.303 (DR 35). |
| fig3b-error-lowest-in-f-zone | reproduced | N 22.90, F 14.07, E 20.41 cm; both comparisons with F have p < 1e-6 (DR 20). |
| fig3b-n-and-e-zones-equal | reproduced | Sidak p = 0.138, and 0.16 to 0.18 under the other seeds (DR 20). |
| zone-error-equalized-visits | reproduced | N 19.74, F 14.89, E 27.02 cm, all within tolerance and all tests significant. Drawing with replacement agrees, on one fold (EQ 5). |
| fig3d-non-navigational-behavior-higher-error | blocked, data_missing | Labels exist for 1 of 21 sessions (DR 37). |
| fig3e-excluding-non-navigational-improves | blocked, data_missing | Same reason. |
| pca-within-zone-closer | reproduced | t(119) = −10.48 with all components, −8.92 with two (BE 31). |
| fig4b-e-zone-most-distinct | reproduced | All components, means: 0.722, 0.940, 1.436; χ² = 51.05; N-F against F-E p = 0.353 (BE 33). |
| fig4s1-distances-without-critical-events | reproduced | F(1.57, 61.34) = 73.56, Friedman p = 5.7e-12, order kept (BE 35). |
| fig5a-head-entry-anticipation | partially_reproduced | First lick: the peak precedes entry but at −275 ms, with a width of 564 ms. Beam break: the peak is at +175 ms (BE 39). |
| fig5c-head-withdrawal-peak | partially_reproduced | The peak at −25 ms fits. The width of 130 ms just exceeds the 125 ms limit (BE 41). |
| fig5b-head-entry-clusters | partially_reproduced | Methods, weighted, first lick: the HE1 and HE2 shapes are present, but sizes are 397, 100 and 94, so there are three valid clusters. The code's linkage gives exactly 366 and 189 (BE 43). |
| fig5d-head-withdrawal-clusters | partially_reproduced | Weighted: 414 and 120 with the right shapes; the third group has 49 units, one below the cutoff. The code's linkage gives exactly 380, 147 and 62 (BE 43). |
| fig5s1-run-and-stop-no-modulation | reproduced | The three settings with 833 or more events stay at or below 0.88 z, under the head-entry deviation. The settings that fail have 2 to 19 events (BE 48; B4). |
| fig5s2-type1-type2-overlap | partially_reproduced | Weighted, beam break: 316 (76.33%) and 80 (66.67%); only the Type 2 count misses. The main first-lick reading alone fails even the partial rule, as HW2 overlaps cluster 3 (45) more than HE2 (39). The code gives exactly 299 and 94 (BE 50). |
| fig5s2-type1-type2-dynamics | partially_reproduced | The shapes hold. Type 1 peaks at −375 ms (paper −200), and Type 2 is 2.90 z after entry and 1.72 z before withdrawal (BE 52). |
| type-proportions-pl-il | partially_reproduced | Both tests are significant in the stated direction (p = 1.2e-6 and 0.0037), but the percentages miss. The code matches exactly and confirms that the paper exchanged its two χ² values (BE 54). |
| fig5s4-clusters-robust-to-hyperparameters | not_reproduced | For head entry, the second group fails at 10 and 12 clusters (r = −0.51), weighted and unweighted alike. The code's linkage passes every setting (BE 56). |
| fig6b-aw-ew-decoded | reproduced | 72.39% against 48.63%, t = 9.69; shuffled 48.6 to 51.9% over seeds (BE 60). |
| fig6b-no-pl-il-difference-event | reproduced | Region p = 0.992, interaction p = 0.659; not significant under any seed (BE 62). |
| fig6c-prediction-6s-ahead | reproduced | All seven windows have corrected p ≤ 0.0015. The −31 s and −11 s windows are not significant (0.9999 and 0.086). It holds under all five seeds (BE 64). |
| fig6d-type2-discriminates-aw | reproduced | Weighted: Type 2 p = 0.003, Type 1 p = 0.152, others p = 0.19. The code's clusters agree. The unweighted average does not (B2). |
| fig7b-distance-importance-small | partially_reproduced | The 95th percentile of 1.887 cm fits. The median of 0.626 cm is below the 0.657 limit (DR 23). |
| fig7c-distance-without-top-units | partially_reproduced | All tests hold, but 19.20 cm is above the 19.085 cm limit (DR 25). |
| fig7d-event-importance-small | partially_reproduced | Reading (a) passes both values under the claim's seed only (0.0053 and 0.0643). Under the four other seeds the 95th percentile is 0.069 to 0.072. Reading (b) passes only the 95th percentile (BE 68). |
| fig7e-event-without-top-units | reproduced | 62.49% against 50.79%, p = 2.8e-6; it holds in all ten runs (BE 70). |
| fig7f-importance-scores-uncorrelated | not_reproduced | Reading (a), which the criterion follows, gives r = 0.130, p = 0.0016, and p < 0.03 in all ten runs (DR 29). The correlation is positive, so the paper's argument against two dedicated groups is not contradicted. |
| type-no-difference-distance-importance | reproduced | Main clustering: ANOVA p = 0.865, t-tests p = 0.70 and 0.64 (DR 31). The code's clusters give the opposite result (B1). |
| distance-units-modulated-in-e-zone | not_reproduced | 69.1% (first lick) and 71.5% (beam break), below 80% under every reading (DR 33). |

**Archive check.** The Dryad API lists one version with five files. Their names and SHA-256 values match the notebook's header. There is no separate file for pre-surgery sessions, control recordings or behaviour labels. Whether those are missing inside the zips rests on BE 11–12 and DR 37.

## B. Problems

1. **[affects a conclusion] The clustering algorithm decides six claims (BE 43–56, DR 31).** The Methods text and the code describe different algorithms.
   - The code's average linkage gives the paper's cluster sizes, type counts and percentages exactly, so it is almost certainly what the authors ran.
   - The shortfalls in fig5b, fig5d, fig5s2-overlap, type-proportions and fig5s4 should therefore be reported as a mismatch between the Methods and the code, not as a failure of the data.
   - With the authors' actual groups, type-no-difference-distance-importance reverses: ANOVA p = 0.022, Type 1 p = 0.014. The conclusion must say so.

2. **[affects a conclusion] The tie-break between the two averages is the author's own (BE 42).** The claims file allows both the weighted and the unweighted average, and the notebook follows the weighted one when they differ. The reason given is sensible, but it decides fig6d: unweighted, first lick, Type 2 has p = 0.437.

3. **[affects a conclusion] fig7d depends on the seed (BE 68).** Only one of five seeds passes both values under reading (a). A verdict of "reproduced" would need that stated.

4. **[affects a conclusion] fig5s1 depends on the gap between run and stop (BE 48).**
   - With no gap, which is closest to the Methods, there are only 2 or 11 events, and the 3 sigma rule fails.
   - The 0.5 and 1 s gaps are the author's values, though the criterion leaves the gap open.
   - The failing settings are too noisy to count as evidence of modulation.

5. **[affects a conclusion] fig7c misses its tolerance by 0.12 cm under a substitute training schedule (DR 25, `ann.train`).** The schedule was not compared with the code's on reduced inputs. The paper's 17.35 cm is close to the notebook's random-removal control (17.52 cm). That is worth noting, but it proves nothing.

6. **[does not affect a conclusion] The schedule's validation is not in the outputs (DR 8).** The errors quoted for the code's own stopping point (8.86, 19.80, 14.51 and 19.30 cm) are typed in as "not run here". The schedule was also "chosen to match them". The executed comparison (DR 9) only reaches 800 whole-set steps, which are far from converged. The close match to the paper's zone and door-closed errors is indirect support.

7. **[does not affect a conclusion] The 3 sigma rule has a high false-positive rate (DR 33, `event_vector`).** In my simulation, 48% of unmodulated Poisson units passed around at least one of two events. The notebook's own reference is 41.8% for one event. The 69% is therefore not evidence that 69% of units are modulated.

8. **[does not affect a conclusion] Some results rest on one fold of five.** These are all of fig2s1 (EQ 7), reading (b) of fig7c (DR 25), drawing with replacement (EQ 5) and all further seeds of the regressor. The notebooks disclose this. The gaps are large.

9. **[does not affect a conclusion] The fig1s1 rule has little power (BE 21).** Under (a), all four bins exceed the mean of the others (35.5), but the limit is twice that mean. Rat 21AUG3 passes its own limit (11 against 9.6). The rule is the claims file's.

10. **[does not affect a conclusion] One session's clock is not settled (BE 8–9, DR 4).** In #21JAN5-210723-180401_IL the response peaks at a 5 s shift, and linear decoding at zero shift is r = −0.002. "Consistent to within seconds" does not rule out a 5 s offset.

11. **[does not affect a conclusion] The one label file may not be the paper's label set (DR 38).** The code reads `_nnb.csv` from another folder, while the deposit has `bool_distracted.csv`. It marks 9401 bins outside the N-zone against 7179 inside. The notebook does not discuss this.

12. **[does not affect a conclusion] Possible duplicate units are reported but not followed up (BE 13, 17).** 37 pairs share over half of the smaller unit's spikes, and 47 units are below 0.5 Hz. Shared spikes would lower permutation importance (fig7b, fig7f).

13. **[does not affect a conclusion] fig7c and fig7e rank units on the same folds that score the reduced model.** This follows the code.

**Helper checks.** On synthetic inputs these behaved correctly:
- `cluster_merge`, against a naive version, weighted and unweighted.
- `classify`: chance on noise, and it finds a planted unit.
- `log_odds` sign, `unit_types`, `event_vector` timing and `rout`.
- One weight's gradient in `ann.Net`.

I read the `prism.py` formulas and found no error.

**Claims file.** I found no misreading of the paper that changes an outcome. For aw-ew-trial-proportions, the paper's sentence is about the shuttling and Lobsterbot phases and leads into the decision on when to operate, so the pre-surgery readings are the natural ones.

## C. What I could not check

- **Contents of the zips and the README.** Dryad's download needs a token (401), and I did not download the data. A printed file listing per zip and the README text would settle the blocks fully.
- **Equivalence of the training schedules.** This needs an executed run of the code's schedule to its own stopping point on a few folds, with all units and with the top 20% removed.
- **Clock of #21JAN5-210723-180401_IL.** This needs decoding error at shifts from −10 to +10 s in 1 s steps, and that session's network error.
- **Effect of duplicate and low-rate units.** This needs fig7b, fig7f and the clusterings repeated without them.
- **fig7f and fig6d under the authors' own scores.** The deposit has only rank orders, not importance values.
- **fig2b unit identity and the fig5s4 settings.** No figure image was supplied.
