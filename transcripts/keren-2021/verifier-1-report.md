# Verifier report, round 1: doi:10.7554/elife.62051 on ds003709 v1.0.0

`docs/protocol.md` and `docs/archives/` are not in the directory. I worked from your instructions and the claims file. "Beh [n]" and "Brain [n]" are cell indices.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| adolescent-sample | partially_reproduced | Beh [19]: mean age 15.57 and MFQ 5.74 are within tolerance. The counts are not: 51/40/31/20 against 72/55/43/29, because the deposit holds only 51 people. The criterion has no partial rule, so this is my judgment. |
| manipulation-unnoticed | blocked (data_missing) | There is no such item in the archive (see "Blocked claims" below). |
| baseline-mood-mfq | reproduced | Beh [22]: with the first rating, r = -0.54 and rho = -0.59, p ≤ 1.1e-4, inside the printed interval. With M0, r = -0.31, outside it. |
| baseline-mood-cesd | blocked (data_missing) | No CESD scores are deposited. |
| baseline-mood-healthy-vs-depressed | reproduced | Beh [24]: healthy participants are higher under every reading. t = 3.52 with M0 is within 3.36 ± 0.336. The first rating gives 3.78, just outside. |
| random-mood-declines | not_reproduced | Beh [28]: linear p = 0.88. With the first 81 trials the linear slope is positive (p = 0.054) and the quadratic is significant. |
| structured-mood-fluctuates | partially_reproduced | Beh [30]: the linear effect is negative and the quadratic positive, both p < 1e-8. The block 3 change is +0.06 under both readings, not negative. |
| adaptive-mood-fluctuates | reproduced | Beh [32]: both model effects p < 1e-18. The block signs are +, -, + under both readings. |
| adaptive-largest-mood-change | partially_reproduced | Beh [35]: larger than the structured task in blocks 2 and 3 only, and larger than the random task. |
| random-primacy-beats-recency | partially_reproduced | Beh [42]: p = 0.006 to 0.028 under all S and W. The medians are about 0.005 to 0.010 against 0.0165 and 0.0171 printed. |
| random-primacy-beats-recency-variants | partially_reproduced | Beh [44]: 4 of 4 tests hold with certain (i), and 2 to 4 with certain (ii). No medians match. |
| structured-primacy-beats-recency | reproduced | Beh [46]: all p ≤ 0.022. Both medians match under S(ii), W(b). |
| structured-primacy-beats-recency-variants | partially_reproduced | Beh [48]: 4 of 4 hold under every reading. No reading matches all medians. |
| adaptive-primacy-beats-recency | reproduced | Beh [50]: W(a) p ≤ 0.007. The medians match under S(i), W(b) at the 24 common rating positions (p = 0.0014). |
| adaptive-primacy-beats-recency-variants | partially_reproduced | Beh [52]: 4 of 4 hold under W(a) with all 80 adults. The medians never match. |
| adolescent-primacy-beats-recency | reproduced | Beh [54]: for all 51, p ≤ 0.0085. The medians match with (x-72)/880, S(ii), W(b). This depends on the mood scale (B1). |
| adolescent-primacy-beats-recency-variants | reproduced | Beh [56]: for all 51, 4 of 4 hold. All five medians match with (x-72)/880, W(b), certain (ii). Same dependence on B1. |
| depressed-primacy-beats-recency | partially_reproduced | Beh [58]: all p ≤ 0.018. The medians match only with x/1000, not with the scale that matches the adolescent rows (B1). |
| depressed-primacy-beats-recency-variants | partially_reproduced | Beh [60]: 4 of 4 hold everywhere. The medians never match. |
| age-no-group-difference-in-mood | reproduced | Beh [37]: p = 0.67 to 0.97. |
| diagnosis-no-group-difference-in-mood | reproduced | Beh [39]: F(1,49) = 1.36, p = 0.248. The M0 variant gives p = 0.011, so the result depends on the baseline measure. |
| high-risk-adults-primacy-beats-recency | blocked (data_missing) | It needs CESD scores to select participants. |
| primacy-beats-decay-models | partially_reproduced | Beh [63]: Primacy beats all three models in the structured sample. In the adaptive sample this holds only under S(i), W(a). It never does in the random sample, and in adolescents only for one model under S(i), W(b). |
| primacy-expectation-weight-exceeds-rpe-weight | reproduced (marginal) | Beh [65]: beta_E is larger in every sample. The three online samples pooled give a difference of 0.00803, just inside [0.008, 0.059]. No t is near 2.6 (the four samples pooled give 7.07). |
| primacy-better-without-gamble-distinction | partially_reproduced | Beh [67]: the median is lower under both C readings in 2 samples with S(i), but in only 1 with S(ii). |
| model-recovery | partially_reproduced | Beh [69]: at the claim's seed, 4 of 4 hold but the medians do not all match. Three of the four repeat seeds match all medians (pooled variance, S(ii)). |
| fig4b-primacy-expectation-acc-vmpfc | not_reproduced | Brain [15]: no regional cluster at p < 0.0017 or p < 0.005 in any sample or weighting. The largest cluster anywhere is 57 voxels at p < 0.005. |
| fig4b-primacy-cluster-values | not_reproduced | Brain [17]: there is no cluster. t = 0.56 at [-3, 52, 6]. |
| fig4-recency-no-correlation | reproduced (weak evidence) | Brain [19]: the largest beta_E cluster is 29 voxels. See B4. |
| fig4c-primacy-vs-recency-contrast | not_reproduced | Brain [21]: the largest cluster is 26 voxels. The difference at the printed peak is between -0.21 and 0.36. |
| fig4s2-mood-encoding-nacc | not_reproduced | Brain [23]: accumbens t = 4.35, but no positive cluster reaches 100 voxels at p < 0.0017. The largest is 48 voxels (54 with the 3dMVM intercept), in precentral gyrus. |
| no-negative-mood-encoding | reproduced (weak evidence) | Brain [25]: the largest negative cluster is 50 voxels. See B4. |

The paper states no chance level for any selection here.

**Blocked claims, checked in the archive**
- **ds003709 1.0.0:** the API lists 1,016 files. Participant fields are sex, age, handedness, group, MFQ and SHAPS. The events file I opened has no questionnaire phase, and the `events.json` I read describes none.
- **OSF vw7sz:** I read the column headers of all 230 behavioral tables. None names a CESD or fairness item. The Excel files have one sheet each, so nothing is hidden from `read_excel`.
- **Conclusion:** no part of the three claims can be tested. A Primacy against Recency test in all adults would not test the high-risk claim.

## B. Problems

1. **[affects a conclusion] Lab mood scale (`keren.SCALES`, `compare`, Beh [54] to [60]).**
   - The adolescent medians (all 51) match only with (x-72)/880. The depressed medians match only with x/1000. The depressed participants are a subset of the same ratings, so both cannot be right.
   - If each claim may pick its own scale, all three claims come out reproduced. With x/1000 throughout, the two adolescent claims become partial and depressed-primacy becomes reproduced.
   - The `keren.py` docstring justifies x/1000 by online targets of 0.07 and 0.955. Those are hard-coded in the deposited preprocessing notebook. The one online table I opened records `targetHappiness` as 1 and 0.
   - Equation 14 also defines the targets as the ends of the mood scale. That favors (x-72)/880, which I used.

2. **[affects a conclusion] Median matches come only from W(b).** No W(a) reading matches the printed medians in any sample. Every "reproduced" Table 1 claim therefore rests on pairing by rating position, which the paper does not state. The claims file allows it, but it should be stated beside each outcome.

3. **[affects a conclusion] Deposited samples differ from the paper's.**
   - The random task has 68 people, 96 trials and 40 ratings, against 60, 81 and 34 (Beh [5]). The failure of random-mood-declines and the median mismatches may reflect different data.
   - The structured task has 78 people against 89. Fourteen participant numbers occur in two files each, though the paper says people took part once. No run drops the repeats.

4. **[affects a conclusion] The brain nulls carry little weight.**
   - The pipeline does not recover the paper's positive effects. Its covariate maps correlate at most 0.14 with the deposited ones (Brain [11]).
   - The two absence claims therefore pass in an analysis that also misses the effects the paper reports. No power estimate is given.
   - The sample is 51, not 56, with no way to identify the 56.

5. **[affects a conclusion] Model recovery depends on the seed (Beh [69]).** The claim's seed misses the pooled-variance Recency training median by a hair (0.00554, lower limit 0.00558). Under S(i), three of the ten runs fail one comparison. The outcome should be stated with this spread.

6. **[affects a conclusion] Knife-edge match (Beh [65]).** The difference of 0.00803 against a bound of 0.008 is the only support for "reproduced" over "partial". Without the three unevenly rated adults it is 0.00799.

7. **[does not affect a conclusion] The healthy-only reading fails.** For the 20 healthy adolescents alone, Primacy against Recency gives p = 0.07 to 0.32 (Beh [54]). The claims file lists this reading but gives no rule for disagreement. I followed the 51, as the claim names the adolescent sample.

8. **[does not affect a conclusion] Uneven ratings in three adults.** The paper excluded three participants for ratings "inconsistently spread along the three blocks". The claims file does not mention this. Three of the 80 deposited adults fit the description. The notebook runs both 80 and 77. The conclusions hold except for the knife edge in item 6.

9. **[does not affect a conclusion] Which map entered 3dMVM is uncertain.**
   - The claims file reads the input as the unmodulated pre-rating coefficient (#0). The script names sub-brick 37.
   - By my count, assuming afni_proc's default output, the deposited script puts the pre-rating regressor at 31 to 35. Sub-brick 37 therefore does not come from that script as printed.
   - The intercept correlation of 0.74 supports an average-activation map but does not single out #0. The notebook tried #1 for the covariates only, and they still did not match.

10. **[does not affect a conclusion] Brain weights.** The example rows in the deposited 3dMVM script have gamma of 0.8013 and 0.8016. This looks like the stronger code penalty, not Equation 13. The notebook ran that penalty as a variant and the beta_E outcomes are the same. With it, Recency gamma has a 147-voxel cluster (Brain [19]), which matters if "parameters" is read broadly.

11. **[does not affect a conclusion] AFNI steps are re-implemented.** Alignment uses mutual information instead of lpc+ZZ, SyN replaces the AFNI warp, and despiking is approximate. This is disclosed, and mask overlap is 0.92 or more. The clock check fails for two participants (Brain [6]), and no group test leaves them out.

12. **[does not affect a conclusion] Decay models.** Only three of the five models are specified in the paper. The outcome covers those three.

**Checks that passed**
- `predict` equals a brute-force sum.
- The Newton fit reaches the same minimum as L-BFGS-B from two starts, for Primacy and Recency.
- `stream` errors do not change when later ratings are altered, so there is no leakage.
- `lme` agrees with statsmodels REML.
- `gam`, `ols` and `tshift` are correct on synthetic input.
- The deposited package does apply the penalty per fitted trial, judging from its printed objective and loss.

## C. What I could not check

- **Registration, motion correction and warping:** I did not run these. Group-average EPI and T1 images on the template, or per-participant overlays, would help.
- **Sub-brick identity:** correlate the deposited intercept F with our intercept F for `prerate#1`, `rate#0`, `choice1#0` and the pre-rating t map. `subject()` already returns these maps.
- **Power of the brain nulls:** add the smallest effect detectable with n = 51, or a simulation that injects the deposited beta_E effect.
- **Repeated structured participants:** rerun Beh [30], [46] and [48] with one file per participant number.
- **The two participants with an unclear clock:** rerun the group tests without sub-23613 and sub-23937.
- **Per-participant fits against the authors':** the deposited Primacy notebook prints weights for most of the 80 adults. Correlating them with `fullcode` weights would test the fit more strongly than the medians in Beh [14].
- **Lab mood scale:** print `targetHappiness` and the slider limits for all online tables beside the lab targets. That would help settle item 1.
