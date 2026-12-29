# Verifier report, round 1: Prentice et al. 2016, DRYAD:1f1rc v1813

My outcomes for the 47 claims in the claims file are 29 reproduced, 9 partially_reproduced, 8 not_reproduced and 1 blocked. NB1 to NB6 are the six notebooks, and [n] is the cell index. Unless I say otherwise, values are from "start 0", the claim's own seed.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1-synchronous-bouts | reproduced | There are 152 cells. Reading (a) gives a median k of 5.0, exactly on the lower bound of 5 to 15; reading (b) gives 4.0 and fails. Quiescent bins (54.6%) and bouts occur in all six stretches (NB1 [21]). This is a marginal pass. |
| fig1c-sharp-modes-at-high-count | reproduced | The median maximum posterior is 0.999 (k≥10) and 0.975 (k>2), against 0.795 (k≤2). All fits agree (NB1 [23]). |
| fig2d-number-of-modes | reproduced | The best M is 40 (full HMM) or 30 (mixture) under both fold types, inside 30 to 100. M = 70 is clearly worse than the optimum (−0.046 / −0.036), and 30 is on the edge (NB3 [5]). |
| fig3a-one-dominant-mode | reproduced | The largest mode is the silent one. Its weight is 2.3 times the second, and the largest other ratio is 1.3. It would be only partial for start 3 (1.40 against 1.44) and the deposited model (1.14) (NB1 [25]). |
| fig3b-active-modes-less-dense | reproduced | rho is 0.71 (MDS plane) and 0.82 (full space), p < 1e-11. MDS stress is high, at 0.27 (NB1 [27]). |
| fig3c-entropy-increases-with-count | reproduced | rho = 0.988, p = 4e-57 (NB1 [29]). |
| fig3c-capacity-grows-faster | not_reproduced | The deciding reading (a) gives rho = 0.20, p = 0.096, and all five starts have p > 0.05. Reading (b) holds. The half-data fit and the deposited model do reach p < 0.02 (NB1 [31]). |
| fig4a-self-transition | reproduced | The median is 0.701, and the diagonal is largest for 70 of 70 modes (NB1 [33]). |
| fig4a-dwell-times | not_reproduced | (a) gives 43.8 to 103 ms and (b) 45.4 to 148 ms, so both ends are out under both readings (NB1 [35]). See problem 11. |
| fig4c-transition-entropy | reproduced | The medians are 2.09 and 4.04 bits (NB1 [37]). |
| fig4c-no-strong-sequences | not_reproduced | Four modes fall below the box-plot bound on the off-diagonal entropy, so even the partial rule fails. The lowest is still 3.02 bits (about 8 modes). Start 3 and the deposited model have none below that bound (NB1 [39]). |
| fig5b-cells-per-mode | reproduced | Reading (a): mean 12.8, 58.6% of modes with ≤10 cells, 21.4% with >20, skew 1.72 (NB1 [41]). |
| fig5c-modes-per-cell | reproduced | The mean is 5.91. The skew of −0.59 is smaller in size than 1.72 (NB1 [41]). |
| fig6a-hmm-beats-k-pairwise | not_reproduced | The HMM is lower in 10 of 10 block splits (median −0.0127 nats per bin) and 4 of 4 bin splits (NB2 [7]). |
| fig6b-hmm-matches-reliable-interactions | reproduced | Under (a) the HMM median −3.013 is above the lowest RI value −3.039, and (c) also passes. (b) fails, and the HMM median is below the RI median under every reading (NB2 [9]). |
| fig7bc-moments-reproduced | reproduced | Only the binned readings pass: (b,i) gives 0.996 and 0.879, and (b,ii) with raw triplets gives 0.938 and 0.768. The first-listed pair-by-pair reading gives 0.890 for pairs but 0.487 for triplets (NB2 [13]). |
| fig7-tree-improves-moments | reproduced | Under (b,ii) with raw triplets, independent emissions give 0.899 and 0.693, against 0.938 and 0.768 for the tree. Both are in tolerance and lower. Seed +4000 misses on triplets (0.630). Under (b,i) the triplet direction reverses (NB2 [13]). |
| fig7d-word-probabilities | reproduced | 83.8% (a) and 89.9% (b) of words are inside the interval, r = 0.904, median ratio 0.74. Words with 4 to 5 counts are underestimated (0.57) (NB2 [15]). |
| fig7f-spike-count-distribution | not_reproduced | The model is within a factor of 2 at 22 of 24 values of k. The tail is underestimated (down to 0.36), and every one of the six fits fails somewhere at k ≥ 19 (NB2 [17]). |
| fig7e-low-count-words-underestimated | reproduced | All three parts hold: 6.7e-9 against 2.2e-5; biases −7.4e-4 and −1.0e-3; 99.7% / 93.1% of words inside the synthetic range (NB2 [19]). |
| rare-words-share | partially_reproduced | The share of unique words is 90.8% and passes. The mass is 44.5% (all bins) or 54.0% (non-silent), against 38 ± 3.8, and no reading passes. The criterion has no partial rule; this is my judgement (NB1 [51]). |
| figs1-zipf | partially_reproduced | Least squares on the whole recording gives −0.923, within 10% but outside the interval. Some half-data fits give −0.98, but the criterion does not list halves (NB1 [53]). |
| fig8c-nearest-neighbour-dprime | reproduced | The smallest d' is 1.58, and 81% of modes exceed 2. This is stable over all options and starts (NB1 [43]). |
| fig8c-dprime-increases-with-count | reproduced | rho = 0.66, p = 5e-10 (NB1 [45]). |
| fig8d-all-pairs-dprime | reproduced | The central 90% is 2.50 to 4.88, and the median 3.50 is above 2.34. The central 95% (to 5.18) fails (NB1 [47]). |
| fig8-shuffled-modes-overlap | reproduced | The shuffled nearest-neighbour medians are 0.68 to 0.80 against 2.34. All real modes exceed the largest shuffled value under both shuffles (NB1 [49]). |
| fig9-checkerboard-50-modes | partially_reproduced | The non-repeated data give a best M of 60 over 10 folds, which is in range. The first-listed whole recording gives 130, the edge of its grid, on one fold. The criterion does not say one reading suffices (NB3 [7]). |
| fig9-ln-model-6-modes | partially_reproduced | The LN optimum is 20 (mixture) or 30 (full HMM), against 60 for the data. The mixture is below half; the full HMM is exactly half. Neither is within 3 to 9 (NB3 [9]). |
| fig9-shuffled-1-mode | reproduced | M = 1 is best in every fold, for both likelihoods and both data readings (NB3 [11]). |
| cell-types-off-on | reproduced | Rule (a) gives exactly 122 OFF and 33 ON; rule (b) gives 129 and 26 (NB5 [5]). |
| fig10-mode-types | partially_reproduced | Counts are 36 / 8 / 2 / 4 / 0 against 24 / 8 / 3 / 14 / 1. All three types occur and intersection is the most common, in every fit (NB5 [9]). See problem 1. |
| fig10-union-intersection-size | partially_reproduced | Union is +37.9% (p = 3.9e-3) and intersection −12.2% (p = 1.5e-11), so both medians are out. The tests are close to circular because the classes are defined by the sign. All monopole modes: −9.8% (NB5 [11]). |
| fig10-radii | not_reproduced | Union 250, intersection 145, independent 169, cells 153 µm. Only cells are in tolerance. Independent is larger than cells, so the partial rule's order also fails (NB5 [11]). |
| figs4-independent-modes-match-cells | blocked (other) | p = 0.62, but only 4 modes are independent. With n = 4 the smallest possible two-sided p is 0.125, so the test cannot reject. The literal criterion (p > 0.05) would pass with no evidential value (NB5 [11]). |
| fig10-mode-polarity | partially_reproduced | 35 of 36 intersection modes are OFF. Union modes are 3 OFF and 5 ON (2 and 6 under rule b), against 6 and 2 (NB5 [13]). |
| fig10c-dipole-modes | not_reproduced | One of two dipole modes has active cells of both types, with one cell each; the other has none. That is not "most". It varies with the start, and start 1 would pass (NB5 [15]). |
| mode-temporal-profiles-slower | reproduced | Width is 179 against 145 ms (p = 2.5e-3), and delay is equal at 150 ms. Start 3 fails (delay 133 ms). No start-0 mode is biphasic by the 0.4 rule (NB5 [17]). |
| fig11b-information-efficiency | partially_reproduced | Medians are 0.559, 0.595 and 0.533. White noise is lowest but outside 0.44 ± 0.044. Two bar modes exceed 0.80 (NB6 [7]). |
| fig11-modes-exceed-cells | partially_reproduced | Modes are 0.559 and 0.690; cells are 0.416 and 0.676. The best mode is below 0.729. Starts 2 and 4 would pass in full (NB6 [9]). |
| fig11c-words-unreliable | reproduced | Reading (a) falls from 0.120 at k = 1 to 0.0143 at k = 5, with a minimum of 0.0137 (NB6 [11]). |
| fig11c-modes-reliable | reproduced | Reading (a)(ii): modes are above words in every bin from 1 to 20, rho = 1.00. The rise is not significant under (c) (NB6 [11]). |
| fig11d-hamming-distance | reproduced | Distance exceeds the count at 92% (a), 72% (b) and 100% (c) of count values, and rises with count (NB6 [13]). |
| fig11a-reproducibility-drops | reproduced | (a) 0.500 quiescent against 0.655; 0.490 transition against 0.749. (b) agrees, as do all starts (NB6 [15]). |
| fig11e-shuffled-means | reproduced | The median is 0.360, p = 2e-30. All five permutations are in range (NB6 [17]). |
| fig11e-random-partition | reproduced | Partition 0.175, chance 0.148, p = 3e-34 (NB6 [19]). |
| mode-entropy-rate | reproduced | (a) 1.94 and (c) 1.92 bits/s per neuron. The true entropy rate (b) is 0.67 (NB1 [55]). |
| figs2-modes-against-cells | not_reproduced | The slope is −0.317 (full HMM) or −0.100 (mixture) (NB4 [5]). |

**Blocked claim, checked at the archive.**
- The API lists one version (1813) with one file, and its MD5 matches the notebook's.
- By the notebook's account, the deposited checkerboard model has 115 cells, not 155, and matches the recording at no offset. The authors' own mode and cell radii therefore cannot be paired.
- The data are present, so the block comes from statistical power, not missing data.
- A partial test is possible: at 8 to 10 sd there are 8 to 15 independent modes, but NB5 prints no signed-rank test for them.

## B. Problems

1. **[affects a conclusion]** `rf.characterize`, radius error. The variance MSE·(JᵀJ)⁻¹ treats smoothed, 4x-interpolated pixels as independent.
   - In my synthetic test the true scatter of the radius was 7.3 µm, where the function reported 0.6 µm.
   - The 2 sd class boundary is therefore too narrow, which inflates intersection and empties independent.
   - NB5 [9] shows that at 10 sd the counts are 26 / 7 / 2 / 15 / 0, all within tolerance.
   - The supplement says only "estimated via our fitting procedure". The assumption is stated, but its bias is not. It bears on fig10-mode-types, figs4, and the size and radii claims.
2. **[affects a conclusion]** NB3 [7]. The first-listed whole-recording reading was run on one of ten folds, and its best M is the top of the grid (130), so the optimum is not located. The notebook does disclose that repeats leak between training and test folds.
3. **[affects a conclusion]** NB3 [9]. The grid has no point between 20 and 30, and 20 and 30 differ by only 0.0004 under the full HMM. The "less than half of 60" test turns on this.
4. **[does not affect a conclusion]** NB3 [5]. The criterion requires a grid reaching above 152; it stops at 100. The curves fall steadily past 40.
5. **[does not affect a conclusion]** NB4 [5]. The run is reduced:
   - It uses 5 sizes and 2 repetitions, not 13 and 10, and 100 iterations where the movie file states 150.
   - The grid stops at 75, which is the optimum for 30 cells. Extending it could only make the full-HMM slope more negative.
   - The other recordings with at least 150 cells, which the criterion also names, were not run.
6. **[does not affect a conclusion, as far as shown]** NB2, NB3, NB4 and NB5 give no result at half the iterations, which the claims file requires. NB1 and NB6 do.
7. **[does not affect a conclusion]** NB3 [7], [9], [11]. Single-bin folds (reading B) were not run for the Figure 9 claims, and this is not stated.
8. **[does not affect a conclusion]** `fit_kpairwise`. The algorithm is the author's own, stated as an assumption. It fits its constraints to within about 0.6 sampling errors. In my 8-cell test its probabilities summed to 1.003, too small to explain a 0.013 nat gap. The smallest single-split gap (0.0023) is within its normalization error (about 0.005), but the other evidence is consistent.
9. **[does not affect a conclusion]** NB6 [19]. The partition's mode probabilities correlate only 0.32 with the true weights (largest difference 0.066), where the paper says they are "extremely close". My simulation gives the same when the silent word exceeds every mode's capacity and is placed at random. The notebook prints this without comment.
10. **[does not affect a conclusion]** `rf.window`. The 3x3 kernel, used as the main reading, truncates a 1-check Gaussian and biases radii low (216 against 232 µm in my test). The full kernel was also run and changes no outcome except fig10c, where both dipole modes would pass under (a).
11. **[does not affect a conclusion]** Claims file, fig4a-dwell-times. The formula 20·p/(1−p), which is not a listed reading, gives 19.8 to 76.7 ms on the deposited model, matching the paper's 20 and 77. The paper's number probably uses it, so the readings may be incomplete. With the notebook's own fit it gives 23.8 to 83.2 ms, so only the maximum would pass.
12. **[does not affect a conclusion]** `load_recording`. Repeats are cut on a global 20 ms grid, so onsets can be misaligned by up to one bin. The deposited mode sequences span the whole recording in the same way.
13. **[does not affect a conclusion]** NB3 [3]. The spike-triggered averages match the deposited ones best at a one-frame shift (0.628 against 0.511). The offset applies equally to cells and modes.

**Helper functions that passed on synthetic input:**
- **Model:** normalization, entropy, moments, sampling, forward likelihood and Viterbi (against brute-force enumeration).
- **Measures:** reliable interactions, d', efficiency and reproducibility.

I found no hard-coded results. Apart from the disclosed repeat leakage in problem 2, I found no training/test leakage.

## C. What I could not check

- **The data itself.** I did not download it, so the file problems in NB1 [5] to [17] rest on the printed output.
- **The main figures.** Only their legends are in `paper/`.
- **figs4 with usable power.** Signed-rank tests and median differences at 4 to 10 sd, or with a radius error from resampling (for example, bootstrapping the mode's time bins), would have allowed a judgement.
- **Whether the K-pairwise result depends on convergence.** Test likelihood at two or more step counts would show it.
- **Whether the LN optimum is below half.** Grid points at 25 and between 50 and 70, on all folds, would settle it.
- **The whole-recording optimum.** A grid beyond 130 on all ten folds, or folds that keep the repeats together, would locate it.
- **Why white-noise efficiency is 0.53 and not 0.44.** The deposited checkerboard model does not match the recording, so the authors' fit cannot be compared.
- **Half-iteration sensitivity** in NB2 to NB5. A row at half the iterations for each would do.
