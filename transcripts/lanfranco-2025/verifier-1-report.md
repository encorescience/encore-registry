**Verifier report, round 1: Lanfranco et al. (2025), OSF:fm96c**

The claims file holds 35 claims. The notebook tests 21 and marks 14 blocked. Through the OSF API I confirmed the archive holds exactly the 12 files the notebook reads: no components, no other storage, one wiki page, every file at version 1, project modified 2025-11-20T00:22:42.583151. Python lacked the notebook's libraries (numpy, scipy, pandas), so I installed them in a temporary environment. There I checked two helpers on synthetic inputs:
- **`rhi.bf_ttest` (two-sided):** matches an independent integration over g (Rouder 2009) to about 1e-12. The one-sided BF+0 is the same integral over δ>0 doubled, which is correct.
- **`rhi.bf_rm_anova`:** matches a brute-force matrix integration of the Rouder 2012 model (orthonormal sum-to-zero contrasts, random participant effect, flat intercept, Jeffreys prior on σ): 19.29434 against 19.29434.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| exp1-dprime-increases | reproduced | Cell 20: F(4,124)=56.195, partial η²=0.644, p_GG=5.8e-16. |
| exp1-dprime-above-chance-from-31ms | reproduced | Cell 22: at 31 ms t=4.788, d=0.847. All four p<1e-4; BF+0 ranges from 1,194 to 5.5e8. The 31 ms BF+0 of 1,194 is inside the Fig. 2C range. The 52, 88 and 150 ms BF+0 fall below the Fig. 2C ranges, but the criterion only reports these. |
| exp1-dprime-chance-at-18ms | reproduced | Cell 22: t=1.014, p=0.159, d=0.179, BF0+=1.99 (anecdotal support for the null). |
| exp1-metad-increases | reproduced | Cell 24: F=10.004, partial η²=0.244, p_GG=1.6e-5. |
| exp1-metad-above-chance-from-31ms | partially_reproduced | Cell 26: at 31 ms t=2.823, d=0.499, and all four p<0.015. But BF+0 at 52 ms is 3.54, outside 4.5±0.45. The criterion makes this partial. 3.54 is inside the Fig. 2F range of 2.18 to 4.53. |
| exp1-metad-chance-at-18ms | reproduced | Cell 26: t=−0.346, p=0.634, d=−0.061. |
| exp1-table-s2-means | reproduced | Cell 28: all 10 means within tolerance, and the SDs match too. These are the deposited per-participant values. |
| exp1-table-s2-mratio | reproduced | Cell 29: all 5 means within tolerance; SDs within 0.004 of Table S2. |
| exp1-mratio-bayes-anova | not_reproduced | Cell 31: BF01=1.430 with the stated priors (0.5 fixed, 1 random). That is ≤3, and the helper is verified. Only the variant with a fixed scale of 1 gives 6.382, which would be in tolerance, but the paper states 0.5. |
| exp1-bias-left | reproduced | Cell 33: F=0.375, p=0.826, matching the paper exactly. All five means are positive. Largest p is 0.0019 one-sided and 0.0038 two-sided. |
| exp1-pas-bias-none | reproduced | Cell 35: the GG-corrected F(2.28, 70.53) gives p=0.0913, matching the paper exactly. Smallest t-test p is 0.0565 two-sided (paper: all p>0.057) and 0.134 one-sided ("greater"). |
| ce1-dprime-chance | reproduced | Cell 37: F=0.027, p=0.999; smallest one-sided p is 0.3287. Largest BF+0 is 0.276, just over the paper's bound of 0.27, which the criterion only reports. |
| ce1-pas-unclear | reproduced | Cell 39: under both readings, rating 1 is 74 to 77% of ratings at every asynchrony. |
| ce2-simultaneity-dprime | blocked (data_missing) | No Control Experiment 2 data in the archive (confirmed by API). Cells 7 and 13 show the one control folder is Control Experiment 1: d'≈0 everywhere, 60 trials per cell. |
| ce2-metad-flat | blocked (data_missing) | Same reason. |
| ce2-metad-above-chance-52-88 | blocked (data_missing) | Same reason. |
| ce2-mratio-88-above-52 | blocked (data_missing) | Same reason. |
| exp1-vs-ce2-mratio | blocked (data_missing) | Needs Control Experiment 2 values. |
| exp1-vs-ce2-dprime | blocked (data_missing) | Same reason. |
| exp1-vs-ce2-metad-same | blocked (data_missing) | Same reason. |
| exp1-mratio-constant | blocked (data_missing) | HMeta-d needs per-participant counts of stimulus × response × PAS rating. Only summary indices are deposited. |
| exp2-dprime-touches | reproduced | Cells 41/43: F=22.323 on GG df (1.615, 69.442), partial η²=0.342. Six touches above three: Tukey p=2.9e-5, paired t-test p=6e-6. |
| exp2-dprime-asynchrony | reproduced | Cell 45: F=43.179 on GG df (1.955, 84.044), partial η²=0.501, matching the paper exactly. |
| exp2-dprime-no-interaction | reproduced | Cell 47: F(6,258)=1.631, p=0.139. |
| exp2-metad-touches | reproduced | Cell 49: F=4.202 (within 4.02±0.402), partial η²=0.089, p=0.018. Six above three: Tukey p=0.014, paired t-test p=0.002. |
| exp2-metad-asynchrony | reproduced | Cell 51: F=22.004, partial η²=0.3385; GG df (2.022, 86.951) on 44 participants. |
| exp2-metad-no-interaction | reproduced | Cell 53: F=1.027, p=0.408. |
| exp2-above-zero-each-touch | reproduced | Cell 55, under reading b: all 6 tests have p<3e-5. Reading a cannot be run without trials. |
| exp2-mratio-touches-constant | blocked (data_missing) | The HDI part needs trial counts. Per-touch maximum likelihood M-ratio under reading a also needs pooled trials, and 34 of the 528 d' cells are exactly zero, so per-cell ratios are undefined. |
| exp2-mratio-asynchrony-constant | blocked (data_missing) | The hierarchical fit needs trial counts. |
| exp3-drift-increases | blocked (data_missing) | HDDM needs trial choices and response times; only per-participant mean decision times are deposited. |
| exp3-boundary-increases | blocked (data_missing) | Same as exp3-drift-increases. |
| exp3-vratio-constant | reproduced | Cell 57: between-groups F(3,156)=0.313, p=0.816; repeated measures p=0.794. The inverse ratio is also not significant. 40 participants, not 41. |
| exp3-vratio-drift-increases | blocked (data_missing) | Per-participant drift rates are not deposited. |
| exp3-rt-no-asynchrony-effect | blocked (data_missing) | Post-decision times are missing. The decision-time half can be tested and splits by reading; see B1. |

### B. Problems

1. **[affects a conclusion] Cells 58–59, exp3-rt-no-asynchrony-effect.** The notebook marks the claim blocked, yet runs the decision-time half and leaves the result unjudged. The result is not neutral:
   - Between-groups (reading a): p=0.053, 0.119 and 0.382 for the three subsets, so the decision-time part holds.
   - Repeated measures (reading b): F(3,120) is 26.7 on rows 25–65 and 20.4 on rows 1–41, with p_GG≤4e-6. Reading b is the design whose degrees of freedom match the paper's printed F(3,120). Mean decision time falls from 8.26 to 7.13 s, and 53 of 65 participants are faster at 144 than at 18 ms.

   The decision-time part is therefore not reproduced under the reading the printed degrees of freedom fit. This should be stated, not folded into "blocked". A between-groups design with 31 per group would also give 120, so the reading is not certain. Using rows 25–65 as "the 41" is an unverified assumption, though both subsets agree.
2. **[affects a conclusion] Cell 31, exp1-mratio-bayes-anova.** The computation is correct under the paper's stated scales (helper verified on synthetic data). It is worth recording that only a fixed-effect scale of 1 reproduces 6.199. The paper ran Experiment 1 in MATLAB, so its toolbox's defaults may differ from the stated 0.5. The outcome stays not_reproduced under the criterion.
3. **[does not affect a conclusion] Readings not run.** The edge-correction, 1/√2 and fit-padding readings (cells 19, 23, 27) and the two metacognitive-bias definitions (cell 34) cannot be run without trial data. The notebook states this as a deviation, and it is justified: the deposited d', meta-d' and their ratio match Table S2 to the third decimal (cell 5), and the bias ANOVAs match the paper's F and GG degrees of freedom exactly.
4. **[does not affect a conclusion] Cell 6 understates row alignment.** It says the weak correlations "neither confirm nor refute" that rows are the same participants across files. In fact, the match of the M-ratio SDs (2.191 against 2.194, 3.085 against 3.086) is only possible if the d' and meta-d' rows are aligned. That confirms alignment for Experiment 1.
5. **[does not affect a conclusion] Cell 35, sidedness of the bias tests.** The notebook chose "greater" as the one-sided direction for the metacognitive bias. The "less" variant is significant at 31, 88 and 150 ms. The two-sided reading reproduces the paper's minimum p (0.0565 against ">0.057"), so the outcome holds either way.
6. **[does not affect a conclusion] Claims-file misreadings (reported, not corrected).**
   - **exp2-metad-asynchrony:** the claims file says the printed degrees of freedom (2.22, 86.95) do not fit 44 participants. The recomputed denominator, 86.951, matches exactly, so "2.22" is a typo for 2.02, and 44 participants fit.
   - **exp2-metad-touches:** the printed F=4.02 is inconsistent with the printed partial η²=0.089 on (2, 86), which implies F≈4.20, the value found.
7. **[does not affect a conclusion] `rm_anova_2way`, interaction sphericity.** Mauchly's test is applied to the 3×4 interaction via pingouin, which I could not run. Both interaction outcomes stay non-significant with or without the GG correction (p_GG=0.147 and 0.405).
8. **[does not affect a conclusion] Cell 57, v-ratio direction.** The file does not say which way the ratio is taken, and it has 40 rows against the paper's 41. The notebook runs both directions, and both are non-significant.

### C. What I could not check

- **Execution of the notebook's statistics.** Pingouin was not installed and the dataset was not downloaded, so I did not re-run `rm_anova_1way`, `rm_anova_2way` or the SHA-256 checks. The exact agreement of many F values and GG degrees of freedom with the paper makes errors unlikely.
- **Which rows of the response-time file are the v-ratio participants.** Neither file carries identifiers, so this cannot be resolved from the data.
- **The Bayes factor software the paper used for its MATLAB analyses.** The paper does not name it.

Outputs that would have helped:
- An explicit per-reading verdict for the decision-time half of exp3-rt-no-asynchrony-effect.
- A grid of BF01 over fixed-effect scales from 0.3 to 1.5 for exp1-mratio-bayes-anova.
- Mauchly's p for the Experiment 2 interaction, with the pingouin version printed.
