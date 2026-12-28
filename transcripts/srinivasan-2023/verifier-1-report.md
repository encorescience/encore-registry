**Verifier report, round 1: doi:10.1371/journal.pbio.3002206, DANDI:000167**

The claims file has 50 claims, and the notebooks mark all 50 as tested and none as blocked. My outcomes are 34 reproduced, 12 partially reproduced, 4 not reproduced and 0 blocked. "dff b" means the deciding dF/F trace with the 12-frame window.

## A. Outcomes

**Mouse (`reproduce_mouse.ipynb`)**

| Claim | Outcome | Reason |
|---|---|---|
| mouse-odor-name-link | reproduced | The match is one to one. Lowest r is 0.9988, highest next-best 0.42, call agreement 99.98%, and 565 of 566 rows fall on known cells. |
| mouse-fig1f-per-trial | reproduced | 3.41 and 8.70, within 0.2 and 0.4. Only dff b meets both. |
| mouse-fig1g-across-trials | reproduced | 4.44 and 43.20. |
| mouse-fig1h-size-reliability | reproduced | R2 0.982, b 0.490. |
| mouse-table-e-fractions | reproduced | 16 of 16 values within 10% in mice that played no part in choosing the trace. |
| mouse-table-e-exponents | reproduced | r and b are met in 4 of 4 mice (b 0.415, 0.362, 0.418, 0.402). |
| mouse-fig2e-reliability-gamma | reproduced | 0.643 and 0.284. |
| mouse-fig2f-size-gamma | reproduced | 0.701 and 0.248. |
| mouse-fig2g-overlap-gamma | reproduced | All 45 pairs without self pairs give 0.186 and 0.339. |
| mouse-fig2g-overlap-low | partially_reproduced | Both percentages are met only with self pairs (85.0% and 39.8%). The parent claim rules that reading out as sufficient. Pairs above 0.5 meet only the first (84.2%). See B7. |
| mouse-fige-overlap-similar-vs-dissimilar | reproduced | 0.247, 0.098, 0.221 and 0.454 are all met at 0.5/0.15 with self pairs, a reading the criterion allows. Without self pairs the similar scale is 0.527. |
| mouse-fige-similarity-uniform | reproduced | Distance 0.089 against 0.198 with the significant-trial average. The all-trial average fails (0.657). |
| mouse-figf-mixed-reliability | partially_reproduced | The count (568), the excess of zeros and the full range hold. The 4-or-5 condition fails (20 observed, about 25.7 predicted). See B6. |
| mouse-figb-variability | reproduced | CV holds. The Methods' FF fails for the main size (rho 0.04), but squared CV, a named reading, holds, as do several size variants. |
| mouse-figb-sd-signal | reproduced | Slope 0.522. |
| mouse-figc-unreliable-decorrelated | reproduced | Trial-pair slopes are 1.29 and 0.14, and the unreliable mean is 0.064. The code's cell choice also passes. |
| mouse-fig4e-overlap-similar | reproduced | r 0.864 and slope 0.093 over cells at 0.5/0.15, without self pairs. |
| mouse-fig4g-overlap-dissimilar | partially_reproduced | No window b row meets both values, but the slope is 0.16 of that for similar pairs. The only match is one row in window c, among many combinations. |
| mouse-figd-class-sizes | reproduced | The mean falls at every step, 26.5 to 0.6%. |
| mouse-figd-bias | reproduced | 1.074 at reliability 1, rank correlation 0.976. |
| mouse-fig5c-sparsening | reproduced | 0.611 at 50% and 0.647 at 25%. Similar exceeds dissimilar at all levels under every pair set. |
| mouse-fig5d-top-bottom-cells | reproduced | At 10%, 0.600 and 0.964. |
| mouse-figh-top-quartile | reproduced | Top slope 0.971, others at most 0.183. |
| mouse-fig5e-lda-accuracy | reproduced | The code's split gives 0.60, 0.20 and 0.45, the last exactly at its limit. See B1. |
| mouse-fig5f-lda-auc | partially_reproduced | The code's split gives 0.867, 0.628 and 0.706, and the last misses its 0.704 limit. The order holds. |
| mouse-figc-knn-svm | partially_reproduced | The order holds for both decoders under both fold readings. kNN meets at most 1 of 6 values on dff. |
| mouse-figc-auc-similar-dissimilar | partially_reproduced | No dff pair has AUC below 0.25. With folds and trial-pair correlation, rho is -0.43 to -0.53 (p at most 0.004). The code's split gives p = 0.195. |
| mouse-fig6cd-unreliable-gain | reproduced | Models a, b and c all pass on every pair set for dff b. |
| mouse-fig6-similar-odors-harder | reproduced | All three conditions hold in all nine dff b rows. |
| mouse-fig6f-low-reliability-gain | reproduced | Models a and b peak at reliability 1 (rho -0.91 to -1.00). Model c peaks at 2, but a decides. |
| mouse-figi-cell-numbers | reproduced | Both counts rise. The ratio stays within 17% of its 0.01 value up to 0.05 and is lowest at 0.1. |
| mouse-figi-discrimination-robust | reproduced | All nine dff b rows pass both conditions. |
| mouse-fig8-motion-negligible | partially_reproduced | 94.7% of ROIs have 180 to 660 pixels. The shifts are not in the NWB files, so the criterion caps the outcome here. See B2. |

**Fly (`reproduce_fly.ipynb`)**

| Claim | Outcome | Reason |
|---|---|---|
| fly-fig1cd-fractions | reproduced | 4.61, 6.76, 5.42 and 26.50, all within the SEMs. |
| fly-fig1e-size-reliability | reproduced | R2 0.977, b 0.607. |
| fly-table-d-other-flies | partially_reproduced | With the 2.33 SD rule, 0 of 6 values are met, but unreliable exceeds reliable in all six. The deposited p-values give 6 of 6. See B3. |
| fly-fig2-gammas | not_reproduced | With the criterion's calls, reliability is 0.808 and 0.334, so the partial condition also fails. Size and overlap fail too. See B3. |
| fly-figf-mixed-reliability | reproduced | 139 pairs, 91 with no later response against 41 predicted. |
| fly-fig4abc-similarity-preserved | partially_reproduced | At most 3 of 6 values are met with the criterion's calls. The unreliable slope is under a third of the reliable one. |
| fly-fig4df-overlap | partially_reproduced | No reading without self pairs meets all four values. The dissimilar slope is always lower. |
| fly-fig5ab-sparsening | reproduced | 0.698 to 0.758. Reliable share is 0.597 of top and 0 of bottom cells, with 95.8% of bottom cells at reliability 1. |
| fly-fig5ef-decoding | partially_reproduced | 5 of 6 values are met. The reliable AUC is 0.905 against 0.72. |
| fly-fig6abe-learning | partially_reproduced | The rise and the match hold. Under the main model a, reliability 1 only ties with 2, or falls below it. See B4. |
| fly-fig8-signal-above-noise | not_reproduced | The lowest share is 12.6% (cell and odor pairs) against a limit of 11%. Trials give 26.7%. |
| figb-mouse-more-variable-than-fly | reproduced | Mean CV 0.757 against 0.396. See B5. |

**Model (`reproduce_model.ipynb`)**

| Claim | Outcome | Reason |
|---|---|---|
| model-single-synapse-apl-noise | not_reproduced | The S1 Text rule gives 540 to 820 sets over 12 circuits. The share of the best 700 within 15 to 30% is 0.32 to 0.70 and never reaches 0.8. |
| model-fig3c-feedforward-noise-implausible | reproduced | At gain 10, PN noise needs at least 0.825 or is not reached, and winner-take-all noise is at most half of that, in all circuits. At gain 6 the single-synapse PN level is in range in only 2 of 5. |
| model-multi-synapse-apl-noise | not_reproduced | With APL noise from 0%, 95 successful sets in the first circuit have none, and every circuit has some. The mean is 0.218. |
| model-fig3h-kc-apl-tradeoff | reproduced | Mean APL noise falls with KC noise in every circuit, rule and range. |
| model-figk-size-independent | reproduced | For means over 200 circuits, the largest deviation is 8.6%, and all five seeds pass. See B9. |

## B. Problems

1. **[does not affect a conclusion] Decoder cells 63, 65, 67 and fly cell 22: label leakage has no null.**
   - I ran `stoch.decode` on 30 synthetic datasets with no odor information. LDA with the code's split gave accuracy 0.44 (reliable), 0.14 (unreliable) and 0.11 (all), and a reliable AUC of 0.77.
   - The printed chance levels of 0.10 and 0.5 therefore do not apply to the zeroed sets. Most of the reliable-cell advantage can come from the zeroing.
   - In the notebook's leak-free variant with the code's split, the order reverses (0.20 reliable, 0.35 unreliable).
   - The criterion keeps the leak, so outcomes stand, but any conclusion must say this.

2. **[does not affect a conclusion] Cell 83 overlooks the deposited video.**
   - Version 0.230720.2001 holds a 200 MB `.mkv` for mouse 164, under `sub-164_ses-20200124T161514_image+ophys/`. It is not in the cited version.
   - The paper's Methods say its movement check used a video uploaded to the repository. The notebook searches only for HDF5 object names and never mentions the file.
   - Movement might be estimated from it, but the criterion's Suite2p shifts are still missing.

3. **[affects a conclusion] Fly cells 10 and 12: two call rules disagree.**
   - The Methods' 2.33 SD rule and the deposited p-values give different outcomes for Table D (0 against 6 of 6) and the reliability Gamma (0.808/0.334 against 0.645/0.423).
   - The notebook states that the first rule decides, which follows the criterion. The conclusions must report the second beside it, because the printed values come from it.

4. **[affects a conclusion] Fly cell 24: `np.argmax` hides a tie.**
   - Under model a with trial correlation, the gains at reliability 1 and 2 are both 2.5. With 4 ordered pairs and p in sixths, these are exact ties, yet the table prints `largest_at_1 = True`.
   - With averaged correlation, reliability 2 is larger (2.67 against 2.43).
   - The gain rests on only 2 unordered similar pairs in one fly.

5. **[does not affect a conclusion] Fly cell 28: sizes are not like for like.**
   - Mouse sizes have the threshold subtracted and fly sizes are plain window means. Subtracting a threshold raises CV.
   - With window means in both, the dff margin shrinks to 0.426 against 0.396, and it reverses for `trial` (0.357) and `undivided` (0.193).

6. **[affects a conclusion] Claims file, mouse-figf-mixed-reliability.**
   - The criterion requires more pairs than predicted at 4 or 5 later responses. The paper's own S12 row fails it (20 of 566 against 25.6).
   - The paper claims only a mismatch with 1/3, which the data show. The criterion also defines no outcome for "count met, shape partly met".

7. **[affects a conclusion] Claims file, mouse-fig2g-overlap-low.** It does not say whether the self-pair reading can settle the outcome, although its parent says it cannot. Read literally, the claim would be reproduced.

8. **[does not affect a conclusion] `pcx.trace("dff")`: the trace was tuned on the paper's own numbers.**
   - The smoothing and baseline were chosen to match S12 Data. This is disclosed and the criterion permits it.
   - Results for mouse 164 therefore show that the pipeline was recovered. They are not independent evidence. Table E is the independent check.
   - With Suite2p defaults, Figures 1F, 1G, 2E, 2F and Table E all miss.
   - Cell 17 also shows 6.7% of cell trials called in a pre-odor window, against 12.1% after onset and a nominal 1%. Many "unreliable" responses may be noise.

9. **[does not affect a conclusion] Model cell 14 and `population`.**
   - Averaging 200 circuits is the author's choice. With one circuit per size, 0 of 200 draws keep all five properties within 10%.
   - Similar pairs use r above 0.3 and the model uses 10 synapses. S1 Text's default is 15 or 20, and neither choice is sourced in the docstring.

10. **[does not affect a conclusion] Model cell 8.**
    - The single-synapse circuits use 100 KCs, while S1 Text says 150 for all models. The change is not explained.
    - I ran 150 KCs at gain 10 on four circuits: PN 0.75 to 0.925, APL to KC 0.30 to 0.35, so the result holds.
    - The outcome does depend on gain, which the paper does not give for this panel.

11. **[does not affect a conclusion] Model cell 10.** Only 20 synapses with uniform strengths were run. S1 Text also names 15 synapses and gamma or constant strengths.

12. **[does not affect a conclusion] Mouse `show()`, cell 1.** In the window a and c summaries, rows with no similar pairs count as failures. This lowers the counts for Figure 6 and Figure I.

**Checks that passed**
- `stoch.fractions`, `corr_trials` and `pair_auc` match brute-force or library results.
- `gamma_fit` recovers known parameters.
- `lda_probabilities` matches a direct Gaussian calculation to 1e-15.
- `Circuit` gives about 0.58 to 0.76 for the ratio at S1 Text's stated optimum (paper 0.712).

## C. What I could not check

- **Ports of the R code.** The figshare code is not in my materials, so statements such as "as in the code" are unverified. Quoting the relevant R lines beside each port would help.
- **S1 to S14 Data.** I relied on the values quoted in the claims file and printed in the notebooks.
- **The protocol and archive documents.** `docs/protocol.md` and `docs/archives/` were not in my directory, so I worked from the task text.
- **Decoder null.** A label-shuffled or untuned-cell null with the same zeroing, run on the real responses, would show how much of the reliable-cell advantage is leakage.
- **Fly CV with the threshold subtracted.** One added row in fly cell 28 would settle B5.
- **Fly gains without rounding.** Unrounded values and an explicit tie test in fly cell 24 would settle B4 directly.
- **The video.** Its frame count, plane, and whether it is motion-corrected would show whether the movement half of Figure 8 can be tested.
- **The 918 units in Figure 8H.** The paper does not define them, and none of the notebook's units gives that number.
