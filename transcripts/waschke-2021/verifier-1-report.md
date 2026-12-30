# Verification report, round 1: doi:10.7554/elife.70068 against ds004010 v1.0.0

The code is largely sound, and the numbers I traced come from loaded data. Two problems matter most:
- **Unused author data (B1):** the authors' own cleaned epochs, spectra and single-trial exponents are public, and the notebook neither uses nor mentions them. The claims file says such data are to be preferred. The notebook's exponents differ clearly from the authors' values, so the negative results on EEG exponents may come from the re-done preprocessing.
- **PLS test (B2):** the permutation test used for the PLS gives far too many false positives on random data.

## A. Outcomes

Outcomes use the "main" reading and the claim's criterion. The 38 claims in the claims file come out as 14 reproduced, 9 partially reproduced, 11 not reproduced and 4 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| link-osf-trials | reproduced | Cell 21: all 24 participants pass every test; the largest clock residual is 1.61 ms. |
| fig1b-propofol-increases-exponent | blocked (data_missing) | Zenodo 806176 is restricted and lists no files; ds004010 has no anaesthesia recordings. |
| fig1b-ketamine-decreases-exponent | blocked (data_missing) | Same. |
| fig1a-anaesthesia-oscillatory-power | blocked (data_missing) | Same. |
| fig1s2-anaesthesia-topography | blocked (data_missing) | Same. |
| fig2c-visual-more-accurate | reproduced | Cell 23: 70.4% against 73.2%, t = 5.16, p = 3e-5; reading (b) agrees. |
| fig3b-attention-main-effect | reproduced | Cell 27: F(1,92) = 12.57, p = 0.0006; F(1,23) = 12.05, p = 0.002. Exponents are lower under visual attention, and all variants agree. |
| fig3b-attention-roi-interaction | partially_reproduced | Cell 29: the direction is right, but p = 0.046 under form (a) and 0.060 under form (b). The criterion does not say which decides. If the Methods' form decides, it is barely reproduced. |
| fig3b-occipital-flattening | reproduced | Cell 31: t = 4.60, p = 0.00013, d = 0.94 (paper 1.52). |
| fig3b-central-weaker-flattening | partially_reproduced | Cell 33: lower, and d = 0.26 against 0.94, but p = 0.21. Significant in "volt" and "noica". |
| fig3a-attention-clusters | not_reproduced | Cell 35: no occipital positive cluster in any reading. The central negative cluster has p = 0.047 to 0.074 over five seeds, below 0.05 in one. |
| fig4a-auditory-tracking-electrodes | not_reproduced | Cell 39: no electrode survives Holm (best FC2, p = 0.14). Voltage gives 3 of 4, which would meet the criterion. |
| fig4a-visual-tracking-electrodes | not_reproduced | Cell 41: none survives (POz, p = 0.20). POz passes in "volt" and "attended". |
| supp1-cz-tracking-model | partially_reproduced | Cell 43: auditory +0.0074, p = 0.027, within tolerance. Attention is +0.002, p = 0.84, against -0.013. Voltage meets every part. |
| supp2-oz-tracking-model | not_reproduced | Cell 45: visual +0.0063, p = 0.084, just outside 0.013 ± 0.006. |
| fig4a-single-subject-auditory-tracking | reproduced | Cell 47: t = 3.27, p = 0.003, d = 0.67. |
| fig4a-single-subject-visual-tracking | reproduced | Cell 49: t = 2.10, p = 0.047. Fragile: "quarter", "fixed" and "noica" fail. |
| fig4s2-parameterization-fit | not_reproduced | Cell 51: lowest electrode 0.648, below the 0.756 needed for partial. |
| fig4b-interaction-topographies | reproduced | Cell 53: auditory +0.58 against +0.18, visual +1.08 against +0.98. The visual margin is trivial and reverses in "quarter" and "fixed". |
| fig4b-auditory-attention-improves-tracking | not_reproduced | Cell 55: p = 0.199 (a) and 0.179 (b). |
| fig4b-visual-attention-no-improvement | reproduced | Cell 57: p = 0.148, in the paper's direction. |
| fig4s7-tracking-controlled-for-performance | not_reproduced | Cell 59: no electrode in either modality. Voltage has both. |
| methods-am-exponents-uncorrelated | reproduced | Cell 61: mean r = -0.009, p = 0.48. |
| fig4s1-erps-do-not-track-exponents | reproduced (fragile) | Cell 93: auditory p > 0.5. The visual cluster has p = 0.048 to 0.064 over five seeds, mean 0.055. Current density gives p = 0.001. |
| fig4s6-exponent-models-fit-better | not_reproduced | Cell 65: power is significantly better somewhere in all three comparisons, so (a) fails throughout. (b) holds only for auditory against alpha. |
| fig4s6-alpha-visual-one-electrode | not_reproduced | Cell 67: (a) 16 electrodes, including Oz; (b) Oz only, which is a tracking electrode. |
| fig5a-pls-latent-variable | not_reproduced | Cell 71: p = 0.066 to 0.076 over seeds; the script variant gives 0.01. See B2. |
| fig5b-latent-correlations | partially_reproduced | Cell 73: auditory 0.450, p = 0.027, within tolerance; visual 0.263, p = 0.21. See B2. |
| fig5a-auditory-tracking-and-performance | partially_reproduced | Cell 75: both speed correlations (+0.42, -0.44) pass; visual accuracy is +0.07, the wrong sign. |
| fig5a-visual-tracking-and-performance | partially_reproduced | Cell 77: visual accuracy +0.47 passes; visual speed is +0.14, with an interval that includes 0. |
| fig3s1-visual-attention-oz-erp | reproduced | Cell 89: voltage, 82 to 138 ms, larger under visual attention. Only current density over the long range fails. |
| fig3s1-no-attention-effect-cz-erp | reproduced | Cell 91: lowest corrected p = 0.070; no reading is significant. |
| alpha-attention-main-effect | reproduced | Cell 79: F(1,92) = 35.4 and F(1,23) = 34.0, higher under auditory attention. |
| alpha-attention-roi-interaction | reproduced | Cell 81: F(1,92) = 23.3 and F(1,23) = 22.4, larger at occipital electrodes. |
| alpha-and-exponent-attention-effects-uncorrelated | not_reproduced | Cell 83: FC1 (corrected p = 0.001) and AF4. None in "volt" or "noica". |
| fig4s3-trf-shapes | partially_reproduced | Cell 95: visual functions are more consistent (0.46 against 0.10), but the auditory peak is at 4 ms, not 200. |
| fig4s4-backward-model-visual-only | partially_reproduced | Cell 97, ridge 1000: visual 24 of 24. Auditory is 4 of 24 under (a), not significant, but p = 6e-6 under (b), with r = 0.004. Under (a) alone it is reproduced. |
| fig4s5-canonical-trf-predicts-exponents | partially_reproduced | Cell 99: both slopes are positive. Z-scored, 0.66 and 0.90 are both out of tolerance; raw, 0.315 is in and 0.439 is just out. |

## B. Problems

1. **[affects a conclusion] The authors' processed data are public but unused and unmentioned** (cells 0 and 3; `mavis.OSF_NODES`, `clean_matrix`).
   - OSF wyzrg, the address in the paper's Data availability, has these public components:
     - 6qbgu: epoched EEG, 24 files
     - udg4p: spectra, 24 files
     - jea95: single-trial fooof results, 24 files plus resting exponents
     - pv5jz: ERPs
   - The authors' main script loads the spectra and the fooof results directly.
   - The claims file says deposited preprocessed data are "to be preferred, and otherwise the choice is an assumption". Its author saw wyzrg by name only.
   - The notebook replaces the authors' cleaning with ICLabel at 0.9. It says that no component list is deposited, but not that the cleaned epochs are.
   - All EEG-exponent, alpha, tracking, model-comparison and PLS claims should be run on jea95 and udg4p, at least as a reading.

2. **[affects a conclusion] The PLS permutation p-value is not valid** (`stats.behavioural_pls`, cells 69 to 73).
   - On random, spatially correlated data (24 participants, 64 electrodes, 200 simulated datasets), the rotated p was below 0.05 in 82 to 90% of cases. With uncorrelated electrodes it was 57%.
   - The unrotated p was close to nominal, at 2 to 6%. On the real data it is 0.645.
   - Neither 0.07 nor the variants' 0.01 is therefore evidence for a latent variable. If the toolbox rotates as the docstring says, the paper's p = 0.03 has the same weakness.
   - The latent correlations are circular. In the same random data at least one had p < 0.05 in 92 to 100% of cases, and both did in 34 to 54%. A "partial" on fig5b therefore carries almost no evidence.

3. **[affects a conclusion] The main exponents do not match the authors', and the notebook does not say so** (cells 8, 43, 45, 51, 63).

   | Quantity | Notebook, main | Notebook, voltage | Paper |
   |---|---|---|---|
   | Intercept at Cz | 1.225 | 1.653 | 1.743 |
   | Intercept at Oz | 0.779 | 1.123 | 1.152 |
   | Attention at Cz | +0.002 | -0.0136 | -0.013 |
   | Attention at Oz | -0.030 | -0.036 | -0.040 |
   | Observations | 9003 | 9555 | 9940 |
   | No alpha peak | 38.0% | 26.1% | 11.2% |

   - I compared three deposited files with cell 8. Median exponents for participants 10, 16 and 28 are 1.61, 0.95 and 0.92 in the authors' files, against 1.34, 0.31 and 0.28 here.
   - Trials with R2 below 0.2 at any electrode number 0, 5 and 13 in those files. The notebook averages about 41 per participant.
   - The window rule itself looks right: 9979 trials less the paper's 0.4% gives about 9940.
   - Current density is what the Methods state, so "main" is defensible. But voltage reverses several outcomes, so those negatives should not be read as evidence against the paper.

4. **[affects a conclusion] Several outcomes rest on a margin smaller than the choice of reading or seed.** These are the fig3b interaction, fig3a's central cluster, fig4s1 visual, fig4a single-subject visual and fig4b topographies. The cluster tests use only 1000 permutations; more would settle the seed dependence.

5. **[affects a conclusion] The scale of the ridge parameter is an assumption** (`evoked.py`, cells 95 and 97).
   - It depends on the z-scoring and on toolbox normalization, which the paper does not give.
   - At 1e6 the auditory peak moves to 220 ms (voltage) or 140 to 228 ms (density), so the 4 ms result is not robust. The largest absolute weight is then at 0 or 500 ms, which looks like an edge effect.
   - The 0 to 500 ms lag range was not varied.

6. **[does not affect a conclusion] Alpha power mixes units** (`model.Study`, `RADIUS_MM`). The 95 mm radius is the author's assumption. The null alpha results in "volt" and "density unit sphere" come from substituting linear power on another scale, and "one scale" was not run for voltage.

7. **[does not affect a conclusion] fig4s5 has a variant outside the criterion** (cell 99). Counting bins 1 to 4 gives 0.278 and 0.531, both within tolerance. This is neither of the criterion's two readings, so it should not upgrade the outcome.

8. **[does not affect a conclusion] Channel order for eight participants is inferred** (cell 16). The support is weak for participant 3 (r = 0.32, shuffled maximum 0.28). The tracking electrode numbers do match the names in the participant 28 channel file.

9. **[does not affect a conclusion] An unexplained mismatch** (cell 8). The authors' list rejects 10.0 ± 6.8 trials per participant and the paper says 5 ± 7. The notebook prints both without comment.

10. **[does not affect a conclusion] Claims file.** I found no misreading of the paper that changes an outcome. Its main gap is not opening wyzrg (B1). It also labels the four anaesthesia claims `data: dataset`, although ds004010 does not hold those recordings.

**Checks that passed**
- On synthetic input: the current density operator, Welch scaling, fooof recovery, the mixed model, FDR and response-function lag.
- By reading the code: the backward models leave out the tested participant, and the shifted-trial control is near zero (visual mean r = 0.002).

## C. What I could not check

- **Effect of the authors' own exponents on the outcomes.** I opened only three of the 24 fooof files. Needed: the attention, tracking and PLS cells run on jea95 and udg4p, plus a per-participant correlation of the notebook's exponents with the deposited ones.
- **Whether ICLabel removed neural activity.** It removed 21 of 63 components in participant 28. Needed: topographies and spectra of removed components, or a comparison with 6qbgu.
- **Whether the PLS toolbox behaves as coded here.** Needed: the toolbox's own output on the same matrices, and a null simulation in the notebook.
- **Stability of p-values near 0.05.** Needed: 10,000 or more permutations for fig3a and fig4s1.
- **Details shown only in figures.** These are the electrodes in Figure 4 supplement 3 and the parietal electrode in Figure 4 supplement 6; no figures were supplied.
- **The archive page and protocol under `docs/`.** They were not in my directory. I queried OpenNeuro, Zenodo and OSF directly.

Besides those three files, I downloaded the authors' resting-exponent file and scripts from OSF, but nothing from the ds004010 recordings.
