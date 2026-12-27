## A. Outcomes

The claims file has 33 claims: the notebook tests 20 on V2 only and treats 13 as blocked. "Adopted" is the notebook's `bwt` fit, and the "draws" are its five draws of the reserved tenths.

| Claim | My outcome | Reason |
|---|---|---|
| strf-prediction-accuracy | partially_reproduced (weak) | V2 passes only when "explained variance" is read as r itself (median 0.324, limit 0.33). True explained variance is 0.164 mean and 0.122 median against 0.30, so it fails under every pipeline reading. V1 is untestable. |
| prediction-no-area-difference | blocked: data_missing | No V1 neurons. |
| prediction-no-cluster-difference | not_reproduced (fragile) | Adopted p = 0.005 (n = 6 against 44), and p = 0.001 over all neurons with validation data. The other four draws give p = 0.19 to 0.59. |
| prediction-correlation | reproduced (V2 only) | Median validation r is 0.324, and p at that r is 6.8e-16. The mean (0.338) is just outside, and the second reserved 10% gives a median of 0.168. |
| jackknife-excitation-index | not_reproduced | The V2 mean E is 0.41, 0.41 and 0.35 under the three combination rules, against 0.186 to 0.314 allowed. V1 could not rescue "reproduced" or "partially". Only the adopted pipeline was jackknifed. |
| table1-bwt-predicts-best | partially_reproduced | In V2 no alternative exceeds 1.10 times the BWT over the 50 fully repeated neurons (largest ratio 1.069). V1 is untestable. |
| table1-linear-model | partially_reproduced | The linear model is the worst of all fits in V2 (EV mean 0.063 against 0.164). The V1 half and the test on E are untestable. |
| fig4-two-clusters | reproduced (V2 only) | 0 of 1000 reshuffles were as large, in all eight class readings. Two other pipeline readings give P and one gives N (cell 46). |
| fig4-area-distribution | blocked: data_missing | No V1 neurons. |
| fig4-subclusters | partially_reproduced | B divides under every reading. A (n = 13) divides only for column shuffles within the cluster (p = 0.001), not for rows (0.998) or the complete sample (0.309, 1.000). |
| fig7-suppression-by-subcluster | partially_reproduced | B exceeds A, but B1 and B2 are tied (0.419 ± 0.072, 0.427 ± 0.060). The order reverses at peak latency, and three of five draws give P. |
| fig7-excitation-similar | partially_reproduced | Excitation is largest at 0° in three of four subclusters. With 45° averaged over its two orientations it is four of four in every draw. |
| fig4-a2-broad-orientation | not_reproduced (fragile) | p = 0.33 and 0.18, with n = 7 and 6. Reading (a) alone is significant in three of five draws. |
| fig6ab-excitation-index | blocked: data_missing | The test needs V1. V2 median E is 0.35 against 0.28 ± 0.064, just outside. |
| fig6bc-bimodal | partially_reproduced (weak) | V2 dip p = 0.003. The combined sample is untestable, and the effect disappears without the 12 neurons at E = 1 (p = 0.907). |
| fig6a-v1-unimodal | blocked: data_missing | No V1 neurons. |
| fig6c-cluster-b-more-suppressed | reproduced (weak) | Adopted p = 4.5e-9, but the direction is fixed by how A is defined (B2). Random-frame and whole-image fits fail. |
| fig6de-no-animal-difference | partially_reproduced | V2 shows no difference (p = 0.299; 0.19 to 0.97 over draws). V1 is untestable. |
| fig6f-suppression-in-crf | not_reproduced | C > 0 in 18 of 74 neurons, and in a minority under all three scale readings and both lag readings. |
| fig5a-v1-example | blocked: data_missing | Needs a V1 neuron. |
| cluster-a-single-channel | partially_reproduced (weak) | Dominance holds only under reading (b), 8 of 13; (a) gives 6 of 13. The A1 part fails: one of seven neurons has any suppression. Three of five draws give N. |
| fig5b-v2-example | reproduced (existence only, weak) | One neuron, z0109. Three of five draws find none. |
| cluster-b-few-excitatory-many-suppressive | not_reproduced (reading-dependent) | Reading (a) gives 26 of 83, and fails in every draw. Reading (b) gives 52 of 83, a majority in three of five draws. |
| suppression-diverse | not_reproduced | One class is strongest in 76% of neurons, and suppressive distance (0.596) is below excitatory (0.672). Both readings fail in all draws, but see B5. |
| table1-spatial-structure, table1-output-nonlinearity, table1-logistic-threshold, table1-contrast-normalization | blocked: data_missing (all four) | Each depends on a V1 against V2 test of E. |
| fig8a-no-strength-bias | blocked: data_missing | Compares the areas. |
| fig8b-no-fit-quality-bias | reproduced (V2 only, reading-dependent) | "No strong relationship" holds (r² = 0.03 to 0.14). "No systematic relationship" fails in the adopted fit (p = 0.049) and over all 73 neurons (p = 0.001). |
| fig9-suppression-increases-selectivity, fig9b-suppressive-channel-twice | blocked: data_missing (both) | Both compare with a V1 neuron. For the second, the example cells are also unidentified. |
| fig10-frequency-pooling | reproduced (existence only) | 65 of 83 cluster B neurons meet the rule, 16 of them over three scales. The rule is weak (B6). |

**Archive check for the blocked claims**
- The summaries in all 18 zip files list only area V2: 271 NatRev, 86 DGrat and 5 Nat runs. For the two tar files I rely on cell 7, which shows all 326 NatRev runs as V2.
- pvc-4 has 23 V1 cells with natural-image runs, all at 72 Hz, of 3465 to 10,741 frames. None has a 600-image repeated set, so it is not the paper's V1 sample.
- v1v2-1 holds only a gratings file.
- Data_missing is therefore correct, except that the V2 half already decides jackknife-excitation-index. A V2-only version of Figure 9 (cluster A against B) could be run as a variant.

## B. Problems

1. **[affects a conclusion] Open readings are resolved inconsistently (`measures.judge`).**
   - cluster-a-single-channel takes the more favourable of its two readings.
   - cluster-b-few-excitatory-many-suppressive uses only (a), although (b) reverses it.
   - fig4-a2-broad-orientation requires both readings.
   - fig4-subclusters uses only the within-cluster column shuffle, which is the only one A passes.
   - The R/P/N rows in cells 28 to 46 therefore hide disagreement between readings.
2. **[affects a conclusion] Cluster A is defined by higher median E (`name_clusters`).** The claims file defines A by its V1 share.
   - The direction in fig6c-cluster-b-more-suppressed is true by construction, and B > A suppression in Figure 7 is favoured.
   - B2 ≥ B1 is also true by naming, at least for unit-scaled weights.
   - The relabelling null in cell 41 does not re-pick A by its median, and does not address that the clustered vectors already contain the suppressive sums.
   - The notebook states the assumption but not this consequence.
3. **[affects a conclusion] The dip result comes from ties at E = 1 (cell 40).** In my simulation, 84 unimodal values plus 12 ties at 1 gave p = 0.005; without ties p = 0.99. This does not support two groups of neurons.
4. **[affects a conclusion] Many cluster outcomes depend on the random draw (cells 28 to 46).** Cluster A has 13, 26, 39, 38 and 47 neurons over the five draws, against 41 of 96 in the paper. Single-draw outcomes for prediction-no-cluster-difference, fig4-a2, fig7, cluster-a and fig5b should not be stated firmly.
5. **[affects a conclusion] Reading (a) of suppression-diverse has no chance level (cell 38).** The "45°, outside" class holds 44% of the wavelets. With random suppressive weights it was strongest in 84% of simulated neurons, so 76% says nothing against diversity. Only reading (b) carries information.
6. **[affects a conclusion] The existence rules are permissive (cells 36 and 37).** Random sparse excitatory weights (60 per neuron) met the two-scale pooling rule in about 40% of simulated neurons. The fig5b rule accepts any nonzero negative weight as "strong" suppression.
7. **[affects a conclusion] P6 (b), peak latency only, was not run for E.** The claims file applies P6 to E, yet no peak-lag version is shown for the median, dip test, Welch test, animal test or fig8b. It is shown for Figure 7 and C.
8. **[affects a conclusion] Explained variance is about half the paper's (cell 22).** The explainable fraction (median 0.85) looks sound: my synthetic tests recovered the true values approximately. The David and Gallant formula was not obtained, so the size of the shortfall is uncertain. Calling V2 "within tolerance" rests on treating r as explained variance.
9. **[does not affect a conclusion] Wrong counts in cell 36.** `Counter.update` with NumPy booleans saturates at 1; I reproduced this. "Primary vertical: 1" and "primary at the middle scale: 1" of 49 are artifacts. "Vertical, middle and central" may saturate too. The neuron lists are unaffected, but these counts must not be quoted.
10. **[does not affect a conclusion] Column reshuffling does not test for two groups (`shuffle_test`).** It flagged single-cluster correlated data as significant in 20 of 20 simulations. It is the paper's own kind of test, so the outcome stands, but not as evidence for discrete clusters.
11. **[does not affect a conclusion] Repeated training movies.** At least e0073, e0083 and r0318 saw the same training movie twice, so reserved tenths can share images with training frames. This can touch stopping and the second reserved 10%, not the validation scores.
12. **[does not affect a conclusion] Validation images in training.** Ten neurons share one validation image with training (cell 9), which is disclosed.
13. **[does not affect a conclusion] The alternative models were fitted on one draw only.** This is disclosed. Over all 73 neurons, `threshold_bb` reaches 1.13 times the BWT on median EV, above the 1.10 margin.
14. **[does not affect a conclusion] The reserved-tenth rule was changed after results were seen (cell 0).** This is disclosed, and the old choice is shown.
15. **[does not affect a conclusion] A1 suppression is printed as [0.0, 0.0, 0.0] (cell 34).** The rounding hides which orientation is largest, which is what the criterion asks.

**Checks that passed**
- The wavelet basis is orthonormal, with correct orientation labels.
- Boosting recovered a synthetic STRF.
- For the neurons in the zip files, repeated validation runs use the same movie.
- The jackknife SEM formula is right.
- The selection gives 96 neurons from three animals.

**Claims file:** I found no misreading that changes an outcome. Several criteria do not say what to do when their readings disagree (cluster-b-few-excitatory-many-suppressive, fig4-a2-broad-orientation, fig4-subclusters, fig8b-no-fit-quality-bias).

## C. What I could not check

- **Protocol and archive page:** `docs/protocol.md` and `docs/archives/` were not in my materials, so I relied on your summary of them.
- **Fits on real data:** I did not re-run them, as instructed. A per-neuron table (E, validation r, cluster label, primary orientation, scale and position, nonzero weights) would allow independent recomputation.
- **Preferred orientation and scale:** the only output is the faulty one in cell 36. A corrected count over all 96 neurons is needed.
- **E at peak latency:** needs its median, dip, Welch and animal results, per draw.
- **Jackknife E under other readings:** needs the ten values for the other draws and the whole-image region.
- **A1 suppression by orientation:** needs unrounded values.
- **Mother wavelets:** I could not compare them with `makebw.m`, only confirm that they are a valid basis.
- **Explainable-variance formula and the equation for E:** David and Gallant (2005) and the Figure 6 inset were not available.
- **Tar archives (V2Data09 and 18):** I did not stream them, so their non-NatRev areas and repeated movies are unchecked.
