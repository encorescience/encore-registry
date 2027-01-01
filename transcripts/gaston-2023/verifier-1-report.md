## A. Outcomes

SW = `single_words.ipynb`, CS = `continuous_speech.ipynb`; numbers in brackets are cell indices. The claims file holds 30 claims. My outcomes are 16 reproduced, 6 partially reproduced, 6 not reproduced and 2 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| behavior-probe-accuracy-all | blocked (data_missing) | Needs 23 scored participants. The archive holds sub-001 to sub-018 only, in both 1.1.0 and 1.0.0. |
| behavior-probe-accuracy-included | reproduced | Lowest 69.1%, mean 82.9% (SW [8]). |
| methods-full-model-performance | partially_reproduced | r = 0.249 is within tolerance. Explained variability is 3.70% (l1 norm) or 6.78% (squares), against a 2.61 to 3.19% range. The l1 fits already reach 3.21% inside the ROI, and a maximum over all sources cannot be lower (SW [20]). |
| methods-first-phoneme-not-separate | reproduced | One-tailed p = 0.999 (SW [22]). The split model is significantly *worse* (two-tailed p ≤ 0.0004), which the paper does not report. |
| fig3a-surprisal-improves-model | reproduced | p ≤ 0.0006 in all six readings and both tails (SW [24]). |
| fig3a-surprisal-in-stg | partially_reproduced | STG sources are significant in every reading. The map's peak lies in Heschl's gyrus in 3 of 6 readings, including the main one, and in precentral cortex in the other 3 (SW [27]). Borderline: the main reading alone gives "reproduced". |
| fig3a-entropy-no-improvement | reproduced | Deciding one-tailed test p = 0.22 (SW [29]). The closest reading (power scale, squares) gives p = 0.0502. |
| fig3-surprisal-greater-than-entropy | reproduced | Main p = 0.013 to 0.017 one-tailed, 0.028 to 0.034 two-tailed. Only power/squares two-tailed fails, p = 0.09 (SW [31]). |
| results-exclusions-do-not-matter | blocked (data_missing) | The three participants excluded for accuracy are not archived. |
| results-predictor-correlation-single-words | reproduced | r = 0.389 or 0.399, 4,889 phonemes (SW [13]). |
| results-predictor-correlation-continuous | not_reproduced | r = 0.476 or 0.474, against 0.41 ± 0.041 (CS [7]). |
| fig3b-effect-size-surprisal-single | reproduced | d = 1.67 (STG) or 1.62 (with Heschl's), l1 fits (SW [35]). |
| fig3b-effect-size-entropy-single | partially_reproduced | l1 fits give d = 0.58 to 0.65, outside 0.39 ± 0.039 but below 0.8. The stress-kept lexicon, fitted on l2 only, gives 0.41 and 0.38 (SW [37]). |
| fig3-roi-hemispheres-single | reproduced | Main p = 0.923 and 0.693. No reading is near 0.05 (SW [39]). |
| fig3-roi-hemispheres-continuous | reproduced | Main p = 0.112 and 0.413. Smallest p in any reading 0.078 (CS [21]). |
| fig3d-continuous-surprisal | reproduced | p = 0.0002 one-tailed (CS [13]). |
| fig3d-continuous-entropy | reproduced | p = 0.0002 one-tailed (CS [15]). |
| fig3-continuous-surprisal-entropy-equal | not_reproduced | Two-tailed p = 0.027 (l1 norm) and 0.022 (squares). The 0.6 power scale gives 0.0503 and 0.0532, so the outcome depends on D4 (CS [17]). |
| fig3c-effect-sizes-continuous | reproduced | d = 2.03 and 1.86, both within tolerance (STG, l1 norm, l1 fits; CS [23]). |
| fig3b-ratio-single-words | not_reproduced | l1 fits give M = 0.31 to 0.38, outside 0.10 ± 0.14. The SD of 0.58 matches (SW [41]). Some l2 variants bring the mean into range, but none brings both. |
| fig3bc-ratio-higher-continuous | not_reproduced | t(28) = 0.61 to 1.13, p ≥ 0.27. Continuous M = 0.51, against 0.68 ± 0.13 (CS [25]). |
| fig4-effect-sizes-matched | partially_reproduced | l1 fits: surprisal d = 1.36 is within tolerance, entropy 1.64 is not. Both are below the full-data values of 2.03 and 1.86 (CS [27]). |
| fig4-ratio-higher-matched | reproduced | M = 1.15, t(28) = 2.89, p = 0.007. All four D5/D7 readings hold (CS [29]). |
| results-syllables-surprisal-greater | partially_reproduced | Multisyllabic p ≤ 0.005. Monosyllabic p = 0.17 to 0.32 (SW [43]). |
| fig5a-two-peaks | reproduced | Hemisphere average peaks at 90 and 360 ms (SW [47]). The right hemisphere's own early peak is at 150 ms. |
| fig5b-peaks-in-stg | not_reproduced | 0 of 4 maxima in STG or Heschl's gyrus with ±50 ms windows, 1 of 4 with half-height windows (SW [49]). |
| fig5c-current-directions | reproduced | Positive at 90 ms and negative at 360 ms in both hemispheres and both D8 readings (SW [51]). The right early value is small (+0.0037) and is already negative at that hemisphere's own 150 ms peak. |
| fig5c-early-peak-not-significant-right | reproduced | Smallest p = 0.069 to 0.074. Left p = 0.0006 (SW [53]). |
| fig5c-no-hemisphere-difference | not_reproduced | p = 0.026 to 0.031 at 110 ms, significant from 100 to 120 ms in all five seeds (SW [55]). |
| fig5d-dipole-auditory-cortex | partially_reproduced | Right maximum in Heschl's gyrus. Left maximum in supramarginal, 11 mm away, with the STG/Heschl maximum at 99% of it (SW [57]). |

**Blocked claims, checked through the OpenNeuro API.** Both snapshots contain 18 participants plus the empty room, and `participants.tsv` lists the same 18. No part of either claim can be tested.

**Chance level.** The paper states none for a selection, so there is nothing to compare.

## B. Problems

1. **[affects a conclusion] Lexicon reading D3(b), stress kept, was never run with the paper's l1 error** (`fit_words`, `fit_audiobook`; SW [37], [41]).
   - With l2, this reading moves entropy d into tolerance (0.41, 0.38).
   - It also moves the mean ratio to between −0.08 and 0.19.
   - It could change fig3b-effect-size-entropy-single and fig3b-ratio-single-words.

2. **[affects a conclusion] The ratio comparison was run only for the main D3/D4 reading** (`compare`, CS [25], [29]).
   - Neither the stress-kept nor the power-scale t test between experiments is shown, though the l2 fits exist.
   - I combined the stress-kept, squares single-word ratios (0.19 ± 0.46 and 0.14 ± 0.42) with the main-reading continuous ratio (about 0.50 ± 0.29). This gives t(28) of about 2.1 and 2.6, above the critical 2.05.
   - This is only indicative, because the stress-kept continuous ratio is not printed. "Not reproduced" for fig3bc-ratio-higher-continuous is therefore not shown to be robust.

3. **[affects a conclusion] All maps, the syllable models and the TRFs use squared error instead of the paper's l1** (`boost_l2`; SW [22] to [31], [43] to [57]; CS [13] to [17]).
   - The deviation is stated, but it is not neutral. ROI surprisal d falls from 1.67 to 1.44, and per-participant TRF correlations between solvers are 0.79 to 0.95.
   - Results near threshold rest on it: fig3-continuous-surprisal-entropy-equal (0.027), fig5c-no-hemisphere-difference (0.026) and fig5c-early-peak-not-significant-right (0.07). So do the fig5b and fig5d locations.
   - The syllable models are restricted to the ROI, where l1 was feasible, yet were not fitted with it.

4. **[affects a conclusion] D4 decides fig3-continuous-surprisal-entropy-equal** (CS [17]). The main (linear) scale gives p = 0.027 and the 0.6 power scale gives 0.0503. By the claims file, the power scale is the one eLife 2022 used for this audiobook. A conclusion must report the conflict.

5. **[affects a conclusion] Timing of segments 6 and 7 for listeners 04, 05 and 06** (CS [4], [5]).
   - The trigger interval is about 1.26 s longer than the alignment, and the cause is unresolved.
   - The notebook relies on "a check not run here", covering only listeners 04 and 06. That evidence cannot be verified.
   - Segment 6 is about half of the matched data, so 3 of 12 listeners may be partly misaligned in both fig4 claims. Listener 04 also has the most extreme matched ratio (3.45).

6. **[affects a conclusion] TRF scale for Figure 5B to 5D is not treated as open** (`fit_words`, SW [45] to [57]).
   - TRFs are kept in per-source normalized units. The Figure 5 legend states this scale for panel A only, while panel B is described as "estimated currents".
   - The per-source divisor is saved (`["scale"]`) but never used. Rescaling could move the maxima that decide fig5b and fig5d, and change PC1.

7. **[does not affect a conclusion] Edge-detector saturation** (`edge_detector`, `word_acoustics`). C = 30 comes from a paper that applies it to 0.6-power spectrograms. Here it is also applied to untransformed int16-scale amplitudes, where it may saturate strongly. The claims file names C = 0 as a variant, and it was not run. I expect little effect because the power reading mostly agrees, but this is untested.

8. **[does not affect a conclusion] ICA selection is an automatic rule** (`artifact_components`), a stated and reasonable assumption. The no-ICA variant is shown for the ROI only, not for the maps or TRFs. Participant 012 has no component meeting the regularity criterion, and Picard did not converge once.

9. **[does not affect a conclusion] Empty-room noise is not processed like the data** (`_sensor`, `operator`). The docstring says it is, but the noise skips temporal signal space separation.

10. **[does not affect a conclusion] Depth weighting of 0.8** (`operator`) is the software default, not from the paper, and is stated only in a docstring. It can shift source maxima and belongs among the notebook's assumptions.

11. **[does not affect a conclusion] The participant with 13 of 97 correct is not identifiable** (SW [9], [10]). No score is 13 or 84. The notebook says so, but the identity of the archived 18 with the paper's 18 rests on the matching minimum and mean.

**Checks that passed**
- **Boosting:** by reading, the loop is equivalent to Eelbrain 0.34 at the cited commit, including the undo step, the final reversal and the handling of failed fits. I did not run Eelbrain itself.
- **Synthetic tests:** both solvers recover planted lags of 100 and 300 ms, and a null predictor gives a slightly negative gain.
- **TFCE:** it matches a brute-force version. False-positive rates over 400 null simulations were 5.0% one-tailed and 7.5% two-tailed. The second is somewhat high, about 2 standard errors above 5%.
- **Edge detector:** it matches TRF-Tools.
- **Leakage:** test partitions are not used in training or validation. Only centring and scaling use all data, as I understand Eelbrain also does.
- **Claims file:** all 30 quotes occur in the paper, and I found no misreading that changes a test.

## C. Could not check

- **D3(b) and D4(b) under l1.** Needed: ROI effect sizes and ratios for "stress" and "power" fitted on l1, in both datasets.
- **Ratio t tests for the other readings.** Needed: `compare` output for "stress" and "power", at least with l2.
- **Whether l2 drives the map results.** Needed: l1 maps for the continuous surprisal-minus-entropy test, and l1 TRFs over the whole Figure 5 region.
- **Syllable models under l1.** Needed: SW [43] repeated with the l1 solver.
- **Segment 6 and 7 alignment.** Needed: the lag or shift check for listeners 04, 05 and 06, and the matched analysis without them.
- **Figure 5 in source units.** Needed: the SW [49] and [57] maxima after multiplying TRFs by the stored scale.
- **Why the audiobook correlation is 0.476.** Needed: the COCA-prior variant that the claims file mentions, and a list of the words missing from SUBTLEX.
- **ICA choices.** Needed: topographies and time courses of the removed components.
- **Figures.** I judged from printed output only and did not inspect the map images.
