## A. Outcomes

These follow the notebook's adopted reading: the first reading listed for each open point, comparison order (a), 2 mm voxels. "(b)" means point (4) reading (b), with word frequency and prosodic breaks made orthogonal to Word Rate. A † marks an outcome that changes under (b), which I think is the better-supported reading (problem 1).

The claims file has 25 claims, all tested and none blocked. My count is 6 reproduced, 9 partially reproduced and 10 not reproduced.

| Claim | Outcome | Reason |
|---|---|---|
| quiz-scores-above-chance | reproduced | Cell 17: median 10, range 7 to 12, P = 0.0143. This is on 24 of the paper's 26 participants; two women are not deposited. |
| table1-roi-timecourse-counts | partially_reproduced | Cell 21: LATL 21 and RATL 21 are within tolerance. LIFG 16, LPTL 16, LIPL 15 and LPreM 11 are not. No uniform set of rules gives more than 2 of 6. |
| predictor-correlations | partially_reproduced | Cell 19: 4 of 6 under (a, a), and 5 of 6 at best under (a, b). cfg.surp with 3gram.p is 0.384, below the 0.405 limit. |
| fig4-cfg-surprisal-all-rois | partially_reproduced | Cell 27: significant in LATL, RATL, LPTL and LPreM, but negative in RATL and LPreM. Not significant in LIFG or LIPL. |
| fig4-pos-ngrams-four-rois | partially_reproduced | Cell 29: 2 of 8 tests are significant, both in LPTL. |
| fig4-cfg-node-counts-latl-lptl | partially_reproduced | Cell 31: cfg.td is significant in LATL and nothing is in LPTL. cfg.bu is significant and negative in LIFG and LIPL. |
| fig4-mg-node-counts-four-rois | partially_reproduced † | Cell 33: LATL only. All four regions are significant under (b), which gives reproduced. |
| table1-latl-markov | not_reproduced † | Cell 36: p = 0.068 and 0.205 against 0.0083; reading (c) also fails. Under (b), p = 0.003 and 0.0006, which gives reproduced. |
| table1-latl-cfg | partially_reproduced | Cell 38: cfg.td p = 0.0006, cfg.surp p = 0.115. Under (b) the significant one is cfg.surp instead. Order (b) under the adopted reading gives not_reproduced. |
| table1-latl-mg | reproduced † (fragile) | Cell 40: p = 0.0057, b = +1.11. Under (b), p = 0.073, which gives not_reproduced. Only 3.5% of joint readings reproduce it. |
| table1-ratl-pos-bigram-cfg-surprisal | not_reproduced | Cell 42: 2gram.p p = 0.50. cfg.surp p = 0.016 and negative. Same outcome under (b). |
| table1-lifg-markov | partially_reproduced † | Cell 44: only 3gram.l passes (p = 0.0043), with a negative coefficient. None passes under order (b) or under point (4) reading (b). |
| table1-lifg-no-hierarchical | not_reproduced | Cell 46: cfg.bu p = 0.00003 and cfg.td p = 0.0002. cfg.td is also significant under (b). |
| table1-lptl-markov | partially_reproduced | Cell 48: 2gram.l and 3gram.l pass, 3gram.l negatively. 2gram.p just misses (p = 0.00997). |
| table1-lptl-cfg | not_reproduced † | Cell 50: p = 0.226 and 0.026. Under (b) it is partially reproduced in order (a) and reproduced in order (b). |
| table1-lptl-mg | not_reproduced | Cell 52: p = 0.49 and 0.75. Not significant in any reading. |
| table1-lipl-lprem-cfg-surprisal-only | not_reproduced | Cell 54: cfg.surp p = 0.21 and 0.35. cfg.bu is significant in LIPL. |
| table1-mg-absent-outside-left-temporal | reproduced † (fragile) | Cell 56: smallest p = 0.022. Under (b), mg.bu in LPreM has p = 0.0002, which gives not_reproduced. The adopted LPreM has only 11 participants, so this absence is weak evidence. |
| fig5-word-rate-localizer | not_reproduced † | Cell 61: no positive cluster survives (best corrected p = 0.108). Under all four (b) readings there are temporal and frontal clusters with a left bias, which gives reproduced. |
| fig5-pos-bigram-posterior-temporal | reproduced | Cell 63: positive clusters on the left (k 747) and right (k 232 and 81), under every reading and variant. |
| fig5-pos-bigram-fusiform | reproduced | Cell 65: right k 359, left k 90 (p = 0.017). The left side is weak: p = 0.066 without sub-53, and 3 mm gives partial. |
| whole-brain-no-cfg-mg-effects | not_reproduced | Cell 67: cfg.surp negative, p = 0.001. mg.td positive, p = 0.007, and negative, p = 0.035. 3 mm gives reproduced, but the authors' batch files write 2 mm. |
| fig5-cfg-surprisal-uncorrected-trends | not_reproduced | Cell 69: neither cluster is found at 50 voxels. With no size limit it is partial, from a 13-voxel cluster. See problem 4. |
| whole-brain-mg-no-clusters-liberal | not_reproduced | Cell 71: 18 clusters of at least 50 voxels, four of them with corrected p < 0.05. Same outcome in every reading. |
| whole-brain-frequency-lifg | reproduced (fragile) | Cell 73: one negative LIFG cluster, k 100, p = 0.0145. It is lost at 3 mm and without sub-53. |

## B. Problems

1. **The adopted reading of point (4) conflicts with the paper's own number.** [affects a conclusion] (cells 0, 19, 23, 61; `orth_controls`)
   - The paper gives r = −0.54 between cfg.surp and word frequency. Reading (a) gives −0.08 and reading (b) gives −0.52. Centring frequency gives −0.44, which is still outside tolerance.
   - I recomputed the predictors from the annotations. Under (a), word frequency and Word Rate correlate at 0.987 after convolution, so the Word Rate localizer is barely identifiable. The notebook never prints this figure.
   - The paper describes its localizer as robust and left-biased. That appears under (b) and not under (a) at the adopted sampling.
   - The correlation check uses no brain data, so it could have guided the choice without looking at outcomes.
   - Seven outcomes change (†). Each needs both readings stated beside it, and none should rest on (a) alone.

2. **Dropping the 31 clitics is the author's choice, and it changes outcomes.** [affects a conclusion] (`predictors`, cells 12 and 23)
   - Adding their values to the host word gives reproduced for fig4-mg-node-counts, table1-latl-cfg, table1-lptl-markov and table1-lptl-cfg, at least in order (a). It gives partial for table1-lipl-lprem.
   - This was run only as a variant under reading (a). It reuses the main regions without refitting the localizer, and it was never combined with (b).
   - In its favour, dropping them matches the paper's correlations better: 5 of 6 at best, against 4 of 6 with clitics added (my check).

3. **Serial correlation is not modelled in the region tests.** [affects a conclusion] (`roi_tests`, cell 23)
   - The criterion allows this, but first-level AR(1) is 0.20 to 0.52. In my simulation with AR 0.3 and a smooth predictor, the likelihood ratio test gave about 10% false positives at a nominal 5%.
   - With AR(1), table1-latl-cfg, table1-lifg-markov, table1-lptl-markov and fig4-cfg-node-counts become not_reproduced. table1-latl-mg does so in order (b).
   - The variant was not run under (b).

4. **The "right central sulcus" result depends on an unstated labelling rule.** [affects a conclusion] (`label_masks`, `judge_maps`, cell 69)
   - Each voxel gets only its single most probable label. The notebook text does not say so, and the criterion does not specify it.
   - The largest positive cfg.surp cluster peaks at (52, −20, 58), with k 218 and corrected p = 0.168. It is a plausible counterpart of the paper's p = 0.277 cluster. It is scored as absent because no voxel is labelled precentral.
   - The peak is 66% postcentral, and the nearest voxel labelled precentral is 8.5 mm away. A probability threshold could give partial.
   - The "reproduced" entries with no size limit rest on clusters of 17 and 41 voxels, the latter peaking at (64, 8, 20). They are not convincing matches.

5. **sub-38 was left out although its raw EPI, T1 and events file are deposited.** [affects a conclusion] (cell 6)
   - It scored 10 on the quiz. Preprocessing it would give 24 participants. The notebook does not explain why this was not done.
   - It could matter for near-threshold results such as LPTL 2gram.p (p = 0.00997) and the left fusiform cluster.
   - Its batch file differs from the others I opened: 374 scans, realigned to the mean.

6. **Several results depend on one damaged file.** [affects a conclusion] (`preprocessed`, cells 7, 65, 73)
   - The recovery of sub-53 is well supported by the volume correlations.
   - Without sub-53, the fusiform claim becomes partial and the frequency claim becomes not_reproduced. table1-mg-absent becomes not_reproduced in order (a).

7. **The shares of "joint readings" are not evidence weights.** [does not affect a conclusion] (`grid_outcomes`, `verdict`)
   - Many combinations are duplicates or are highly dependent, and settings for other regions multiply the counts.

8. **The count tolerances assume 26 participants, but only 23 were available.** [does not affect a conclusion] (cell 21)
   - LPTL, LIPL and LPreM need 22 of 23 to pass. Scaled counts are not shown. The claim stays partial either way.

9. **Movement parameters are re-estimated.** [does not affect a conclusion] (`realign`, cells 13 and 14)
   - The synthetic test recovers known movement to within about 0.07 mm. However, 14 of 23 participants exceed the paper's 1 mm limit, which is unexplained. The notebook states this openly.

10. **The clock is weak for single participants.** [does not affect a conclusion] (cell 14)
    - Eight participants have their best shift away from zero. The batch files I opened for sub-18 and sub-39 list scans 1 to 372, which supports the zero offset in both acquisition groups.

11. **The docstring calls mid-volume sampling "SPM's default".** [does not affect a conclusion] (`tables`)
    - From memory, that is SPM12; SPM8 defaults to the first time bin. If so, the main choice is better supported than the notebook says. The choice still matters, because mid-volume sampling under (a) reproduces fig5-word-rate-localizer.

12. **Two 'pref' details are not implemented.** [does not affect a conclusion] (`subject`)
    - The rule about non-contiguity with posterior temporal activity is omitted. "Similar" peaks are taken as all peaks with t of at least 2, as the criterion says.

**Checks that passed**
- `LMM` matches statsmodels on synthetic data, with correlated and independent random effects and at two intercept scales.
- `Group` gives cluster-level false positive rates of 3.6% (voxel p < 0.001) and 1.8% (voxel p < 0.01) on smooth noise.
- `judge` and `judge_maps` follow the criteria, apart from the labelling rule in problem 4.
- There is no training and test split, so leakage does not arise.
- I found no misreading of the paper in the claims file. Its Table 1 placement agrees with the Results prose.
- Archive: 1.0.4 is the latest snapshot. It has no movement files and no preprocessed image for sub-38, 46 or 52.

## C. What I could not check

- **Real-data values.** I did not re-run the notebook, so all image-based numbers are taken from its outputs.
- **That the main reading was fixed before outcomes were seen.** A dated record or commit would show it.
- **Problems 2 and 3 under reading (b).** Needed: `verdict` for "clitics added" and "AR(1) residuals" with orthogonal controls and a refitted localizer.
- **Problem 4.** Needed: for each cfg.surp cluster at p < 0.01, the voxels with precentral and postcentral probability above a stated threshold, and the cluster's extent.
- **Whether every preprocessed series starts at scan 1.** Needed: the raw-to-preprocessed offset check of cell 9 for all 23 participants, not only sub-18.
- **Localizer collinearity.** Needed: the correlation or variance inflation of Word Rate with frequency and breaks, under (a) and (b).
- **The authors' region centres, comparison order and signs.** These are in Supplementary Tables S1, S2 and S8, which were not supplied.
