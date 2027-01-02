# Verifier report, round 1: Goueytes et al. 2025, ds006253 v1.0.3

My outcomes for the 50 claims are 30 reproduced, 12 partially reproduced, 6 not reproduced and 2 blocked. Cell indices are `B[n]` for `behaviour_and_race_model.ipynb` and `H[n]` for `high_gamma.ipynb`.

**How I checked**
- I read both notebooks, the helper modules, the claims file, the main text and the supplement's extracted text.
- I queried the OpenNeuro API for the file list and README.
- I read the authors' linked code at commit 4c3c988e.
- I tested the helpers on synthetic data.
- I ran one extra race-model check: 5 new seeds on the authors' public trial table, without change-of-mind (CoM) trials. I did not download the dataset or re-run the notebooks.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| behaviour-descriptives | reproduced | B[12] reading (a): 78.77%, 78.82%, 1.44 s, 2.89 s. All four are within 10%. |
| behaviour-long-decision-times | reproduced | B[14] reading (a): 17.03%. The other readings give 21 to 25%. |
| behaviour-accuracy-decision-time | reproduced | B[16]: gamma model β = -0.085, p = 4e-5; binomial model β = -0.204, p = 0.037. Both are in tolerance. The binomial model matches the printed -0.2, but its p is not < 0.001. |
| behaviour-accuracy-confidence | reproduced | B[18]: the binomial reading gives 2.32 (17 patients) and 1.84 (21 patients), both in tolerance. The gamma model printed in the Methods gives 0.049, far outside it. |
| behaviour-auroc | reproduced | B[20]: 0.604 (SE 0.020), and 0.60 to 0.63 under most other readings. |
| behaviour-patients-controls | partially_reproduced | B[22]: accuracy and decision times (DT) show no difference (p ≥ 0.32). The six low/mid/high confidence tests cannot be made because the controls' table has only two bins (data_missing for that part). |
| fig1c-model-fit | partially_reproduced | B[32], claim's seed: 4 of 5 correlations pass, accuracy ρ = 0.475. All five pass in 2 of 5 seeds, and in 5 of 5 with CoM trials kept. |
| model-postdecisional-better | not_reproduced | B[34], claim's seed: 7 of 15. Main-reading seeds give 7, 11, 8, 12, 13 and my five give 9, 12, 13, 11, 8, so 4 of 10 reach 12 to 14. With CoM trials kept it is 12 to 13 in every seed (see problem 1). |
| model-readout-time | reproduced, seed-dependent | B[36]: the claim's seed gives 0.131 s, which fails. I judge over seeds: 8 of 10 (3 of 5 theirs, 5 of 5 mine) lie in 0.21 to 0.39 s, mean 0.24 s. On the claim's seed alone it is not reproduced. |
| model-parameters | partially_reproduced, seed-dependent | B[38]: 0, 2, 3, 4, 4 values in tolerance by seed; my seeds give 4, 4, 3, 4, 3. On the claim's seed alone it is not reproduced. |
| model-readout-auroc | partially_reproduced | B[40]: both correlations are positive with p < 0.05 in all 5 main seeds. At the claim's seed the values (0.69 and 0.52, Spearman, ratings) are outside tolerance. |
| figs2-model-controls | partially_reproduced | B[42], claim's seed: 4 of 5 pass, accuracy ρ = 0.594. All five pass in 3 of 5 seeds. |
| fig5-simulated-confidence-traces | reproduced | B[44], all 15 patients: the first simulation peaks at -177 ms and ends at 0. The second peaks at +264 ms and is at 90% of its peak at 500 ms. Both hold in 5 of 5 seeds. |
| fig6b-com-timing-model | partially_reproduced, weak | B[46]: 5 of 9 bins overlap; seeds give 5, 6, 5, 4, 3. Simulated onsets are later than observed (1.38 against 1.07 s). |
| figs1d-com-timing-not-correlated | reproduced | B[48]: p > 0.05 in every seed and patient set. With n = 13 only \|R\| above about 0.55 is detectable. |
| com-proportion | reproduced | B[24]: 9.64%, mean over the 21 patients. |
| figs4-com-accuracy | reproduced | B[26]: β = -0.307, p = 0.018. |
| com-confidence | reproduced | B[28]: β = -4.871, p < 1e-15. |
| responsive-channels | reproduced | H[14]: 1138, 412 and 103 under (a), 102 under (c). |
| channels-higher-for-correct | partially_reproduced | H[16]: 8 higher for correct (permutation p = 0.001), but 3 higher for errors. The run-of-five rule gives 4 and 1. Neither gives 6 and 0. |
| ea-candidate-channels | partially_reproduced | H[18]: the count is 41. Against null (a), the one the paper describes, the shuffled mean is 35.7 and p = 0.09 to 0.13. Only null (b) gives p = 0.001 (see problem 2). |
| fig2-ea-channels-all-regions | reproduced | H[20]: all seven regions have at least one channel. |
| figs14-no-positive-correlation-at-decision | reproduced | H[22]: 0 of 41, smallest p = 0.166. |
| confidence-channels-before-decision | reproduced | H[26]: 9 channels, p = 0.001, each named region has one. Five of the 9 lie outside those regions (4 insula, 1 OFC). |
| fig3-confidence-channels-after-decision | reproduced | H[28]: 11 channels, p = 0.001 under both nulls. |
| confidence-channels-after-decision-frontal | reproduced | H[30]: 9 of 11 (81.8%), 7 insula and 2 OFC. |
| confidence-channels-overlap-windows | reproduced | H[32]: 5. |
| confidence-channels-outside-ea | reproduced | H[34]: 10 and 5 further channels; all responsive channels, p = 0.001 in both windows. The 5 alone give p ≈ 0.016 against non-EA shuffles and ≈ 0.07 against all. |
| confidence-stronger-than-decision-time | reproduced | H[36]: 0.294 against 0.189, p = 0.0067. The same test before the decision fails (p = 0.15), against the supplement. |
| fig4-roi-evidence-accumulation | partially_reproduced | H[38], main filing: pSMA and insula yes, IFC no (corrected p = 0.71). All three hold under the code's filing. |
| table1-roi-no-evidence-accumulation | reproduced | H[40]: no corrected point after the stimulus in the three regions. Visual and parietal effects do appear aligned to movement. |
| fig4d-peak-latency-after-stimulus | reproduced | H[42]: 531 ms in both regions. |
| fig4d-peak-before-or-after-decision | reproduced | H[44]: pSMA -141 ms, insula +344 ms, both significant. |
| table1-roi-ea-postdecisional | partially_reproduced | H[46]: pSMA and insula yes. The IFC has none under either filing; its effect ends at -16 ms under the code's. |
| fig5-roi-confidence | reproduced | H[48]: all four regions, movement-aligned. |
| table1-roi-no-confidence | not_reproduced | H[50]: the visual cortex has 22 corrected points (smallest p = 0.005) under every channel set. This rests on 2 channels of one patient. |
| fig5-confidence-early-profile | reproduced | H[52]: mean peak -250 ms, last significant points at -188 and -125 ms. |
| fig5-confidence-late-profile | reproduced | H[54]: mean +133 ms fits reading (b), and effects last to 375 ms. The mean averages OFC -94 and insula +359 ms, so neither region peaks near 134 ms. |
| roi-both-markers-psma-insula | reproduced | H[56]: exactly pSMA and insula in every variant. |
| roi-effects-with-decision-time-interaction | reproduced | H[58]: confidence stays positive with p < 0.001 in all four regions; no interaction reaches p < 0.05. |
| roi-effects-with-mouse-velocity | not_reproduced | H[60], main filing: the IFC lacks the DT effect and the visual cortex shows confidence. The region lists are the same with and without velocity, so the substance holds. The code's filing gives partial. |
| figs7-sensory-evidence-covariate | not_reproduced | H[62], main filing: no DT effect in the IFC, which the criterion requires. Coherence acts in the insula only and there is no interaction. Everything holds under the code's filing. |
| results-without-exclusions | not_reproduced | H[64], main filing: the IFC fails in both (i) and (ii), as it does in the main analysis. Both hold under the code's filing. 40 of 41 channels are shared. |
| standardized-confidence-effects | reproduced | H[66], reading (a)(ii): 0.178 and 0.189. This is one of 8 combinations. |
| figs5-roi-accuracy | reproduced | H[68]: no error effect in the pSMA; OFC (31 points) and insula (8) are higher for correct. Three regions show an effect of accuracy, not four. |
| channels-outside-rois | partially_reproduced | H[70]: 724, 66, 30 and 3 are all in tolerance, and confidence p = 0.11. EA p = 0.001 with fixed slopes but 0.28 with null (a). |
| fig6c-roi-com | partially_reproduced | H[72]: pSMA, OFC and insula meet both conditions under (ii) in all 5 seeds. The text's list is matched in only 2 of 5, and not at the claim's seed. |
| com-ea-channels-no-effect | not_reproduced | H[74]: the insula has 4 to 6 corrected points in every seed (smallest p = 0.026 at the claim's seed). See problem 4. |
| no-signature-of-motion-direction | blocked (methods_underspecified) | See below. |
| no-common-code-ea-com | blocked (methods_underspecified) | See below. |

**Blocked claims.** The archive holds high gamma, `stim_dir`, `ch_mind` and `rt_chmind` for every patient, so data are not the obstacle. The README describes no such analysis. A keyword search of the linked code found no classifier or decoder. A direction or cross-decoding test could be run as exploration, but it would not be the paper's own test, so neither claim can be partly decided.

## B. Problems

1. **[affects a conclusion] Model trial set (claims file Method I; B[30]).** The claims file fits the model without CoM trials.
   - The authors' `step1_fitrt.m` fits every trial in their table, which includes 295 CoM trials, using the direction at movement onset. The claims file does not say so.
   - The notebook runs this as a variant, and it changes the result: 12 to 13 of 15 patients, readout 0.22 to 0.30 s, and five of five correlations, in all seeds.
   - It makes model-readout-auroc worse (p > 0.05 for observed data at the claim's seed).
2. **[affects a conclusion] Ambiguous criterion for ea-candidate-channels (H[18], H[70]).** It says "reproduced under one reading", then that (a) is better supported when the two disagree.
   - Read literally, the claim is reproduced through null (b).
   - Null (b) does not remove the built-in link of slope and DT, which the paper says its test rules out. I therefore gave partial.
   - The conclusion should state that the count is not above chance under null (a). The same applies to channels-outside-rois.
3. **[affects a conclusion] Seed dependence of the race model (B[30] to B[48]).** The claim's seed is atypical.
   - For sub-06 it gives a degenerate fit: bound 139.8, drift 0.002, and apparently the 12 of 1000 simulated trials kept. This raises the mean bound from 42.6 to 49.1.
   - Any verdict from that seed alone is fragile, so the spread over seeds should be stated.
4. **[affects a conclusion] CoM-like draws are pooled (`regions._com`, `com_region`).** The 50 draws are summed and treated as independent trials, as in the authors' code.
   - The Methods say the procedure was "repeated 50 times to test the robustness", which also allows one test per draw. That reading was not run, and the pooling is not stated as an assumption.
   - I estimate standard errors about 7% larger with single draws, which could remove the 4 to 6 insula points in H[74].
   - The variant with 10 or more CoM of any outcome gives 30 insula points, so my outcome probably stands.
5. **[affects a conclusion] IFC filing (claims file Method D; H[38], H[60], H[62], H[64]).** The code's filing gives exactly the paper's Table 1 counts (IFC 6, insula 11); the main filing gives 3 and 14. Four outcomes depend on this choice alone. The criteria make the Methods filing decisive, so I followed it.
6. **[affects a conclusion] Criterion of roi-effects-with-mouse-velocity.** The claim says the effects were unchanged, but the criterion compares with Table S2 rather than with the model without velocity. That turns an unchanged result into "not reproduced".
7. **[does not affect a conclusion] CoM patient set (H[72], H[74]).** The main set has 11 patients and the variant 15. The paper's 14 is obtained with more than 10 CoM trials of any outcome (B[26]), which was not run on high gamma.
8. **[does not affect a conclusion] Patients against controls (B[22]).** CoM trials are removed from patients but cannot be removed from controls, whose table has no CoM column. This is not stated. With CoM trials kept in patients I still find p ≥ 0.17.
9. **[does not affect a conclusion] confidence-channels-before-decision.** The statement places the 9 channels in three regions, but the criterion does not hold the other 5 against it. The conclusion should say the location is not reproduced.
10. **[does not affect a conclusion] First simulation in B[44].** `traces(cut=True)` sets the difference to 0 after the decision, so "back near zero at 500 ms" is true by construction. Only the peak time is a real test.
11. **[does not affect a conclusion] EA permutation (`regions._permute`).** Null (a) uses only trials with 2.5 s of signal, while the observed count uses trials with 2 s. This follows the code, but the number of trials lost is not printed.
12. **[does not affect a conclusion] Mixed-model check (H[11]).** The agreement with lme4 is stated but not shown.

**Checks that passed**
- `gamma_glmm` rejects a true null at 4.9% (1,500 simulations) and recovers a known effect with correct standard errors.
- `glm2` equals statsmodels. `ks_p` and `auroc` agree with scipy, closely and exactly respectively.
- `binom_glmm`, `epochs` and `align` behave correctly.
- All reported numbers derive from loaded data. I found no train/test leakage, because nothing is cross-validated.

## C. What I could not check

- **lme4 equivalence on the real designs.** A table of coefficients, standard errors and p from `glmer` beside `gamma_glmm` for a few region models would settle it.
- **com-ea-channels-no-effect per draw.** Needed: the share of the 50 draws in which each region has a corrected point.
- **CoM results with the paper's 14 patients.** Needed: H[72] and H[74] with more than 10 CoM trials.
- **Trials behind null (a).** Needed: trials per participant with 2.5 s of signal, and the observed count on those trials.
- **Cause of the seed spread.** Needed: the 24 starting-point likelihoods and the number of simulated trials kept, per patient and seed.
- **Main figures 4 to 6.** They are not among the materials, so readings taken from them rest on legends and text.
- **Preprocessing.** The raw signals are not in the archive, so the deposited high gamma is taken as given. The README says five non-overlapping bands, while the paper says seven half-overlapping ones.
