# Verifier report, round 1: Chu, Chien & Hung (2014) on CRCNS pvc-5

The claims file holds 54 claims; the notebook tests 40 in M1 and blocks 14. Every outcome for a tested claim below is for M1 only. "Set a/b/c" are the O1 readings. "[n]" is a notebook cell index.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| sample-units-pairs | partially_reproduced | 68 units and 2278 pairs match, but are read from the authors' own files. 90 clusters have ≥500 spikes, against 107 ± 10.7 [18]. Only channels carrying a final unit are deposited, so 90 is a lower bound. |
| double-detections | blocked (data_missing) | The paper gives only a two-monkey total. |
| figs1-temporal-cutoff | blocked (data_missing) | No temporal-frequency block is deposited. |
| fig1de-od-depth | reproduced | The lowest median is at 1.2 mm and the overall median is below 0 under all three offsets [32]. The sign is assumed (B4). The minimum falls at 1.2 mm in 63% of bootstraps. |
| fig1f-od-similarity-skew | reproduced | Skewness is −0.80, the 0.2-wide mode is in the last bin, and 10% of pairs are below 0 [20]. With 0.1 bins the mode is the second-last bin (289 against 278). |
| fig2g-3g-4h-unimodal-similarities | reproduced | Each has a single peak. The second STRF "maximum" is one pair in one bin [22]. |
| strf-sta-stc-counts | blocked (data_missing) | No checkerboard-block spikes. |
| color-tuned-cells | blocked (data_missing) | No color-block responses. |
| fig4fg-hue-luminance-preference | blocked (data_missing) | Same as above. |
| fig5-similarity-declines-with-distance | reproduced | Slopes are −0.072, −0.237 and −0.029 for the tunings and −0.023 for OD [24]. The OD against color margin is very thin in set a. |
| firing-rates | partially_reproduced | Reading (b) gives 10.30, inside 9.9 ± 0.99. Readings (a) and (c) give 12.49, outside [40]. Reading (b) uses an incomplete unit set. |
| figs2-evoked-vs-spontaneous | blocked (data_missing) | Only the spontaneous block (090425blk10) is deposited. |
| fig7-significant-fraction | reproduced | Deposited flags give 441, 428 and 425, inside 364–444 [42]. My recomputation caveat is in B2. |
| fig7-height-vs-significance | blocked (data_missing) | It compares two monkeys. |
| fig6hi-raw-peak-declines | partially_reproduced | Deposited flags give r = −0.058, p = 0.22 (set a). Recomputed ±25 ms jitter gives r = −0.115 and −0.123, p = 0.014 and 0.007. The fixed-window readings give p ≈ 0.07–0.08 [44]. |
| fig6jk-cp-declines | reproduced | R is −0.94 to −0.97, within −0.9 ± 0.09, in every set and reading [46]. |
| fig6lm-cs-weak-decline | partially_reproduced | Reading-dependent. Untransformed CS gives r = −0.147, p = 0.002; log CS gives p = 0.17. Recomputed strengths are significant either way [48]. |
| fig8-od-pair-types | not_reproduced | Contra-contra never has the most significant pairs under any offset, split or set. Contra-binocular exceeds binocular-binocular throughout [35]. See B5 on the criterion. |
| fig8-layer4-od | partially_reproduced | One or two of the three measures hold in every configuration, never all three [37]. Counts are tiny (6, 10 and 8 pairs). |
| fig8-color-pairs | blocked (data_missing) | No color-sensitivity ratios. |
| fig8-depth | partially_reproduced | In set a all three measures are higher at similar depths. The number at 1.0 and 1.2 mm (11, 13) is below the mean elsewhere (18.8) [50]. In sets b and c the same-depth count is not higher (15.0 against 15.4 and 15.2). |
| fig9ac-cp-explained-variance | not_reproduced | 6.2, 5.3 and 5.4% against 13.6 ± 1.36 [54]. Even the in-sample fit reaches only 12.8%. |
| cp-goodness-of-fit | not_reproduced | Held-out median p = 1e-4 and the all-pairs fit gives p = 1.3e-4 [58]. |
| fig9bd-auc-above-chance | reproduced | 0.698 across cells and 0.712 across pairs, z-test p ≤ 8e-8 across seeds [60]. Chance is 0.5 in both the paper and the notebook. |
| fig9bd-auc-above-shuffled | reproduced | 0.543–0.563 within penetration and 0.522–0.543 within row, all in tolerance, p < 1e-7 [63]. |
| cs-explained-variance | not_reproduced | −6.7, −9.8 and −9.6% against 14.2 ± 1.42 [56]. |
| cs-shuffled-near-chance | not_reproduced | Model against shuffled gives p = 0.12–0.54, and the shuffled EV is −12 to −23% [65]. |
| pair-cv-slightly-better | reproduced | AUC is 2.1–3.2% higher across pairs [67]. EV differs greatly, 6 against 12 for CP. |
| table1-od-non-significant | reproduced | p > 0.2 under all O4 readings, and OD has the lowest EV [71]. A single fit to all pairs gives p = 0.12–0.27. |
| od-third-monkey | blocked (data_missing) | No third monkey is deposited. |
| table1-cp-single-factor-variance | not_reproduced | No EV is in tolerance (−2.4, 4.2, 0.4, −2.1). The partial clause fails because SF/phase/ori does not explain more than distance [73]. |
| table1-cs-single-factor-variance | partially_reproduced | All EVs are negative. The three tunings have p = 0.017, 0.008 and 0.0006 under O4a. Under O4b, STRF is 0.056, and under O4c none passes [75]. |
| table1-best-predictors | partially_reproduced | First ranks hold and color is second for CP. STRF usually takes second place for CS (4 of 5 seeds) [77]. |
| color-strongest-predictor | reproduced | Under reading (b), color then STRF in all seeds and sets [79]. This ranks mostly negative EVs. |
| strf-sta-beats-energy | blocked (data_missing) | No STA/STC kernels or stimulus-block spikes. |
| orientation-sf-alone | blocked (data_missing) | Only the combined 256-condition similarity is deposited. |
| table1-single-factor-betas | not_reproduced | 1–3 of 10 values are in tolerance, and OD for CS has the wrong sign [84]. |
| table1-combined-betas | not_reproduced | 1–2 of 10 are in tolerance. OD for CS is −0.23 to −0.26, against +0.11 [87]. |
| cv-distance-single-factor | reproduced | CP is negative with p ≈ 0.004 and CS has p ≈ 0.25–0.5 under O4a and O4b [81]. O4c fails for CP. |
| fig11ef-distance-adds-nothing | reproduced | Leaving distance out never significantly lowers EV. Every significant change goes the other way [90]. The test is weak (B6). |
| fig11ef-tunings-add | not_reproduced | 1 of 6 at the base seed and 0–5 across seeds. Shared splits give 2–3 of 6 [92]. |
| fig11ad-order-of-factors | partially_reproduced | The distance part holds at the base seed. STRF raises EV in 15 of 15 subsets for CP but only 9–11 of 15 for CS [94]. |
| distance-equal-sampling | reproduced | All p > 0.05 under a, b and c. The closest is distance for CP, 0.058 [98]. Without cross-validation, distance for CP is p ≈ 0. |
| vertical-diagonal-distance | not_reproduced | Vertical distance for CP has p = 0.005 alone and 0.014 in five factors. Diagonal alone gives 8e-5 [100]. |
| fig10ab-factor-correlations | partially_reproduced | The signs hold. The largest OD correlation (0.064) exceeds the smallest tuning correlation (0.058) [28]. |
| fig10cd-reduced-additivity | not_reproduced | The combined EV is higher than the sum of singles under cell cross-validation [96]. Only the in-sample CP fit shows the 16% reduction. |
| model-selection-three-factors | partially_reproduced | CP ends with the three tunings under O4a and the full fit. CS drops STRF (O4a) or keeps OD (full fit). Distance is always dropped [102]. |
| table2-likelihood-ratio | partially_reproduced | CP p = 0.41 holds. CS p = 0.008 fails, driven by OD (p = 0.0025) and not distance (0.55) [104]. The criterion has no partial clause; read strictly this is not_reproduced. |
| table3-reduced-model-variance | not_reproduced | CP 8.7% against 12.9; CS −3.3% against 14.2 [106]. |
| table3-reduced-betas | not_reproduced | 2–3 of 6 values are in tolerance. "Only STRF for CP differs" holds in 1 of 5 seeds at 200 fits and 1 of 5 at 20 fits [108]. |
| table3-consistent-across-monkeys | blocked (data_missing) | It needs M2. M1's own order matches Table 3 for both CP and CS [108]. |
| table3-similarity-scores | partially_reproduced | STRF 0.200 is in tolerance. Color 0.079 is just outside 0.07 ± 0.007. SF/phase/ori 0.282 is far from 0.17 [26]. |
| hue-luminance-only-combined | blocked (data_missing) | Hue and luminance similarities are not deposited separately. |
| od-block-glm | blocked (data_missing) | No OD-block spikes. |

**Blocked claims, checked at the archive.** I read the S3 listing and the zip's central directory.
- It holds six `M1_*.mat` files, 46 `times_090425blk10_ch*.mat` files, and stimulus code and parameters. There are no M2 or third-monkey files and no second recording block.
- All 14 blocks are justified.
- Only three have a partial M1 side: `double-detections`, `fig7-height-vs-significance` and `table3-consistent-across-monkeys`. The notebook labels the first two in [109–110] but not the third.

## B. Problems

1. **[affects a conclusion]** *Log strength, [48].* The author adopts log CS for `fig6lm` and says this decides the outcome. The criterion leaves the transform open and asks for both. Untransformed CS and all recomputed strengths give a significant decline, as does Spearman (p = 0.013). The claim should not be settled on the log reading alone.

2. **[affects a conclusion]** *Deposited flags and strengths differ from the paper's stated method, [14, 15].*
   - Corrected peaks recomputed at 1 ms are about 4 times the deposited ones (r = 0.75). Significance agrees in 82% of pairs, against 67% by chance.
   - Recomputed counts exceed tolerance in three of four O6 readings.
   - Recomputed values raise EV to 10.2% (CP) and 7.8% (CS), against 6.2% and −6.7% [54, 56]. Both still miss tolerance.
   - The notebook makes this check for only those two model claims and one jitter reading. `cs-shuffled-near-chance`, `fig11ef-tunings-add`, `fig10cd`, `cp-goodness-of-fit` and `table2` could change.
   - In mitigation, Figure 7's M1 height axis matches the deposited scale, so using the deposited values as primary is reasonable.

3. **[affects a conclusion]** *Very small strengths in the log model, `Pairs.s`, [52].*
   - Four significant pairs with zero height are dropped, but near-zero ones stay. Log CS has skewness −1.77, and the two pairs at 1.6 mm average 10^−3.6. The paper says log CS is normally distributed.
   - The file has 441 significant pairs against 404 in the paper, so some may not be in the paper's set.
   - Cell-split EV has an SD of 33 points, and its mean (−6.7) sits far from its median (+2.8). No sensitivity check was run. All CS outcomes may depend on this.

4. **[does not affect a conclusion]** *OD sign, [29–32].* The sign is chosen so that most units are contralateral, so the "overall bias" half of `fig1de` is true by construction. The notebook misses independent support: the M1 medians in Figure 1D (near 0 at 0.4 and 0.6 mm, about −0.4 at 1.2 mm) match the assumed sign. The opposite sign would fail the claim.

5. **[affects a conclusion]** *Claims file, `fig8-od-pair-types`.* The paper says "many significant pairs are contra–contra". The criterion turns this into "the most". Under the literal wording, with contra-binocular above binocular-binocular in every configuration, M1 would support the claim. The class limits are also assumptions.

6. **[does not affect a conclusion]** *Power of the main claim, [90].* The unpaired test detects only changes of 5.7 points (CP) and 26.6 points (CS) with 80% power. The CS baseline EV is negative, so "adds nothing" is nearly uninformative for CS. The CP evidence is better: the distance coefficient has p = 0.21, and shared splits show a small loss when distance is included.

7. **[affects a conclusion]** *Seed dependence with n = 20, [92, 94, 108].* `fig11ef-tunings-add` ranges from 0 to 5 of 6 across seeds, and `table3-reduced-betas` changes pattern by seed. In [94], seed +3000 breaks the distance part. The notebook shows this openly, but any outcome from one seed is fragile.

8. **[does not affect a conclusion]** *O4a adopted, [4].* This is reasonable and stated. The argument against O4c is sound. `table1-cs-single-factor-variance` and `model-selection` do differ under O4b.

9. **[does not affect a conclusion]** *Set (c), [4, 9].* `Tag = 0` as the double-detection list is an assumption. The paper's rule flags none of the 59 such pairs with spikes [110]. Results barely differ from set (b).

10. **[does not affect a conclusion]** *Unit-to-cluster match, `match_units`.* The match is inferred. Raw-peak r = 0.97 supports it. It matters only for rates, recomputed jitter and shuffling. One matched unit has 340 spikes, below the paper's minimum.

11. **[does not affect a conclusion]** *One-train jitter, `jitter_test`.* It always jitters the train with fewer spikes. That choice is the author's and appears only in a docstring.

**Helper tests on synthetic data.** I found no code errors.
- `cch` matches brute force.
- `jitter_test` finds an injected synchronous pair, with 2.5–5.1% false positives.
- `cross_validate` recovers known coefficients and gives EV near 10–11% for CP.
- Cell splits share no units between training and test data.
- `auc` matches Mann-Whitney.
- The likelihood ratio test has a 4.3% false-positive rate.

The low EVs therefore come from the data, not a coding fault.

## C. Could not check

- **Whether recomputed CP and CS change the other model claims.** Needed: [58], [65], [92], [96] and [104] rerun on the recomputed pairs under all four O6 readings.
- **Whether tiny strengths drive the negative CS EVs.** Needed: a histogram of log CS for significant pairs, and CS EV after excluding heights below about 0.0002–0.0005.
- **Whether unit depths are right.** `geometry` puts the first unit on row 1 and says this is the only fit. [3] shows that channels match under row 1, but not that row 0 fails. Needed: the same printout for row 0. Figure 1D also shows a unit at 0.2 mm in M1, which the deposited set lacks.
- **Which reading of the STRF similarity gives the listed values.** Similarities come precomputed, so x1 to x4 cannot be checked against their definitions. This includes the SF/phase/ori mean of 0.28 against 0.17. No notebook output could fix this, since the tuning blocks are not deposited.
- **The supplement (Figures S1 to S3) and all M2 results.** Neither is available.
- **The numbers themselves.** I did not download the data or re-run the notebook, so I rely on its printed outputs.
