**Scope.** I read the notebook, helper module, claims file and paper, and did not re-run the notebook or download the dataset. I tested the helper on synthetic data only. The Figshare API shows one version with one file. Its MD5, the notebook's MD5 and the MD5 of the supplement under `paper/` are identical (`fba9b724…`). `docs/protocol.md` and `docs/archives/` were not in my directory, so I worked from your instructions.

## A. Outcomes

The claims file has 8 claims. My outcomes are 7 reproduced and 1 partially reproduced. The notebook treats none as blocked, and I agree.

| Claim | Outcome | Reason |
|---|---|---|
| large-brained-higher-death-hazard | **partially_reproduced** | All six readings give a positive coefficient with p between 0.0035 and 0.0067. All six coefficients (0.765 to 0.841) fall outside 0.348 to 0.740 (cell 11). The main model gives 0.841, s.e. 0.292, z = 2.88, p = 0.004. Only one of the two conditions holds, under every reading. |
| small-brained-live-22-percent-longer | **reproduced** | Over individual fish, divided by the large-brained mean, the value is 21.99% (cell 17). The other three readings (18.03, 24.22, 19.50) miss 19.8 to 24.2, but the criterion accepts any reading. The passing one matches the Results' wording. |
| group-mean-lifespans | **reproduced** | Means over fish are 1044.26 (s.e. 68.15) and 1273.89 (s.e. 94.56), against 1044 ± 68 and 1274 ± 95 (cell 15). Both reading (a) and reading (b) pass. The standard errors show the paper averaged over fish. |
| fig1b-effect-in-all-replicates | **reproduced** | The large-brained line is lower in 3 of 3 replicates by mean (-239, -201, -306 days) and by median (-243, -339, -418) (cell 19). |
| no-sex-difference-in-lifespan | **reproduced** | The main model gives z = -0.27, p = 0.785 (cell 21). All variants give p ≥ 0.767. |
| selection-effect-similar-in-both-sexes | **reproduced** | The interaction has Wald p = 0.552, against the paper's 0.56 (cell 23). The likelihood ratio p is 0.557, and all variants give p ≥ 0.547. |
| overall-mean-lifespan | **reproduced** | The mean is 1151.16 days against 1152 ± 115 (cell 25). |
| last-survivor-small-brained-male | **reproduced** | The longest-lived fish is ID 29: 1952 days, small-brained, sex code 1, which the key gives as male (cell 27). |

The paper states no chance level for a selection, and there is no training/test split to leak.

## B. Problems

1. **[affects a conclusion] Table 1's coefficient may not be on the 0/1 scale the criterion assumes (cells 12 and 13; claims file, first claim).**
   - The bound in cell 12 is correct: with a 0/1 covariate, the s.e. is at least 2/√D, or 0.263 for 58 deaths. The smallest s.e. in 100 synthetic datasets was 0.269. Table 1's 0.196 is therefore impossible for these fish under 0/1 coding.
   - With R's ordered-factor contrast (±0.707), reading (b) gives 0.541, s.e. 0.199, against the paper's 0.544 and 0.196. All three random-effect readings on days would then fall within tolerance.
   - The criterion fixes the coefficient as large relative to small, so my outcome stays partial. The miss probably reflects a scale difference in the paper, not a different effect in the data.
   - If this explanation holds, the paper's hazard ratio of 1.723 understates the large-to-small ratio, which would be about exp(0.544 × √2) = 2.16.
   - The contrast is the notebook's inference. The paper does not state its coding, and the notebook should present this as a likely explanation, not a finding.

2. **[does not affect a conclusion] The helper is not an exact copy of coxme's default (`fit_at`, `cox_mixed`; module docstring "Estimation: that of coxme").**
   - coxme's documented default, `sparse=c(50, .02)`, zeroes some off-diagonal information terms for a grouping with 50 or more levels that each hold a small share of the sample. The individual term has 58 levels at 1.7% each, so it qualifies. The helper uses the full matrix.
   - This applies only to reading (a). Readings (b) and (c) have no individual term and also miss the tolerance, so the outcome stands. The estimated individual variance (0.0175) could differ from coxme's.

3. **[does not affect a conclusion] The comparison with coxme 2.2.22 is asserted without output (cell 0).** The notebook shows only the check against statsmodels without random effects (cell 9), so the mixed part is unsupported by any output. My synthetic tests support it:
   - The fixed-effects fit with heavy ties matched statsmodels to about 1e-15.
   - At fixed variances, coefficients matched an independent implementation to about 3e-6, and the standard errors and Laplace value also agreed.
   - The variance optimiser matched or beat a 125-point grid in 3 of 3 datasets.

4. **[does not affect a conclusion] The random-effect variances do not match Table 1 (cell 11).** The individual variance is 0.0175 or 0.0000 against 0.4809, and replicate is 0.064 against 0.0106. With one death per fish, the individual term is weakly identified. Fixing the variances at Table 1's values moves the coefficient further away, to 0.979 (cell 13). The criterion says variances do not decide the outcome.

5. **[does not affect a conclusion] The sex coding is an assumption (cells 5 and 6).** The key says 1 and 2, but the column holds 1 and 0. Taking 1 as male is reasonable, and the notebook states it. It also agrees with the paper's male last survivor, though that makes the sex part of that claim partly circular. If the labels were swapped, that claim would drop to partially reproduced. The two absence claims would not change.

6. **[does not affect a conclusion] Seven IDs between 1 and 65 are absent, and the paper explains two exclusions (cells 7 and 8).** The notebook reports this openly. The 58 rows equal 60 less 2, and the means match exactly, so the file appears to be the analysed dataset.

7. **[does not affect a conclusion] Proportional hazards are never checked.** The raw curves cross early, at roughly 500 to 700 days (figure, cell 19). The paper reports no such check, and the criterion does not ask for one.

8. **[does not affect a conclusion] The per-replicate evidence is directional only (cell 19).** Mann-Whitney p-values are 0.079, 0.35 and 0.167. The notebook labels this test as not in the paper, and the claim is about a visible trend.

**Claims file against the paper.** I found no misreading that changes an outcome.
- The quotes, values and Table 1 entries match the text.
- The file correctly notes that the Methods and Table 1 disagree on random effects, and that the Abstract's "22% shorter" is 18% on the paper's own means.
- Its one weak point is the scale assumption in problem 1. The positive sign and the data key support the direction, but not a one-unit distance between regimes.

**Code.** All reported results derive from the loaded file, and the typed-in constants are the paper's values. All 58 fish are used, in days, with the weekly reading rounded up as the module states. Every reading the claims file lists was run.

## C. What I could not check

1. **Agreement with coxme on these fish.** A saved table of coxme 2.2.22 output for readings (a), (b) and (c), with the R code and both `sparse` settings, would settle problems 2 and 3.
2. **The coding behind Table 1.** coxme output with the regime and sex as ordered factors, next to Table 1, would test problem 1 more directly. Only the authors' script could confirm it.
3. **How well the individual variance is determined.** A profile of the integrated likelihood over that variance, with the selection coefficient at each value, would show whether 0.4809 is compatible with the data.
4. **The proportional hazards assumption.** A scaled Schoenfeld residual test for selection regime would show it.
5. **The paper's Figure 1.** Only its legend is in the supplied text, so I could not compare the plotted points or the replicate-controlled curves.
