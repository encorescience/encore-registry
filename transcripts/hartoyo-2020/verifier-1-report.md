## A. Outcomes

All 20 claims were tested in the notebook and none is treated as blocked. "Own seed" is the claim's main seed. I ran my own fits only on the 82 spectra in the authors' repository, which cell 10 shows equal the dataset's to about 1e-16. I did not download the dataset or re-run the notebook.

| Claim | My outcome | Reason |
|---|---|---|
| link-spectra | reproduced | Cell 10: D_JS is within 10% for 82 of 82 subjects under every reading. Without detrending, spectra differ by at most 2.5e-16. |
| fig1-djs-values | reproduced | Cell 12: all five values match to four decimals and the order holds. |
| fig1-degrees-of-blocking | reproduced | Cell 14: EO/EC band power is 1.02 (S34), 0.65 (S25) and 0.30 (S80), and the peak-PSD reading also passes. The plot shows an EO peak in S25 and none in S80. |
| figa-variability | reproduced | Cell 16: the range is 0.00898 to 0.3119, against 0.009 and 0.312. |
| djs-tracks-alpha-blocking | reproduced | Cell 18: Spearman 0.975, p = 5e-54, n = 82. |
| fig2-good-fits | not_reproduced | Cell 28: the pooled share of bins inside the quantiles is 0.49, and four of ten spectra are below 0.5, so both readings fail. This is borderline: other seeds give 0.43 to 0.54, and the code's penalty gives 0.64 pooled. |
| fig3-pei-distributions | not_reproduced | Cell 30: p_ei falls from S66 (0.0327) to S80 (0.0232), and p_ee has the largest mean size (0.0249 against 0.0218). One other seed and the code's penalty give partial. |
| fig3-other-distributions | not_reproduced | Cell 32: p_ee is larger than p_ei, so the first condition fails, although all seven other parameters are below p_ee. The code's penalty meets the criterion. |
| fig4-pei-slope | partially_reproduced | Cell 34: slope 0.109 ± 0.038 against 0.58 ± 0.077, Spearman 0.49. The increase holds under both readings, but the size is about five times too small. It is 0.262 with the code's penalty. |
| fig4-no-response | not_reproduced | Cell 36: Gamma_e is -0.038 against a limit of 0.011. All four slopes are within two errors of zero, so the failure comes largely from the small p_ei slope that sets the limit. |
| fig4-pee-weak-trend | partially_reproduced | Cell 38: slope -0.108 ± 0.032 is outside tolerance but negative by more than its error, and (a) and (b) both hold. "Weaker than p_ei" is nearly a tie (0.48 against 0.49). |
| fig4-pei-dominant | not_reproduced | Cell 40: p_ei exceeds only 5 of 8 parameters by the margin, and p_ee is equal in size (-0.108 against 0.109). Dominance fails for every seed, the pooled fits and the code's penalty. |
| figb-unregularized | reproduced | Cell 42: the interquartile range and slope error are both larger without regularization for 9 of 9 parameters, for all seeds. |
| figb-slopes | partially_reproduced | Cell 44: 7 of 9 are within tolerance; gamma_e and Gamma_e fail. With those labels exchanged it is 9 of 9 (see B2). |
| figc-manhattan-distance | partially_reproduced | Cell 46: slope 0.553 ± 0.037 against 1.2 ± 0.09, Spearman 0.93. |
| figd-optimal-lambda | reproduced, under reading (a) only | Cell 48: at 0.1 the median error is 0.00223, below the quantile of 0.00226; at 0.5 it is 0.00269, above it. The error rises from 0.0015 to 0.0066 across the grid. Reading (b) is not settled (B3), and the best-fit quantile variant gives 0.05. |
| fig5-pei-most-sensitive | not_reproduced | Cell 50: p_ee is largest under both readings (0.227 against 0.206; 0.418 against 0.401). Raising p_ei does lower alpha. p_ei is largest in 34 of 87 stable kept fits. |
| fig5-pee-reversed | not_reproduced | Cell 52: the reversed sign holds, but the p_ee effect is larger than that of p_ei in the best fit. |
| fig5-gamma-frequency | reproduced | Cell 54: frequency shifts are -0.675 and +0.650 Hz against 0.250 Hz for p_ei, and both power changes are smaller. It is fragile: only 54 of 87 stable fits pass for both constants. |
| gamma-i-identifiable-eyes-open | partially_reproduced | Cell 56: with eta fitted (b), it holds in all six runs (own seed 2.00 against 0.35). Without eta (a), it fails for all five seeds with the ref 33 swarm (1.62 against 1.85). The criterion asks for both and defines no partial outcome, so "partial" is my judgement. |

## B. Problems

1. **[affects a conclusion] Penalty: Eq 12 against the authors' code (cells 20 to 25).**
   - The notebook follows the claims file and uses Eq 12 with λ = 0.1. The printed figures come from half that penalty; the deposited fits are in cost order only at 0.05.
   - Under the code's penalty, fig3-other-distributions would be reproduced and fig3-pei-distributions partial. fig2-good-fits would pass reading (a) only.
   - The main p_ei conclusions do not flip: the slope is still only 0.262 and dominance still fails.
   - Failures of the regularized claims should be reported with this variant beside them.

2. **[affects a conclusion] Exchanged labels in the paper (cells 25, 26, 44).**
   - The deposited fits reproduce the slopes printed in Fig 4 only if gamma_e/Gamma_e and gamma_i/Gamma_i are exchanged. I recomputed these slopes and agree.
   - The claims file takes the printed labels without noting this.
   - figb-slopes is partial only because of it. Even the authors' own fits fail fig4-no-response under the printed labels.

3. **[affects a conclusion] λ scan is short of the criterion's seeds (cell 48).**
   - Reading (b) needs 1000 seeds per λ. The notebook stops at 250 for λ = 0.5 and 600 for λ = 0.1.
   - The median error at 0.5 is still falling: 0.00269 at 100 seeds and 0.00249 at 250, against a quantile of 0.00226. My separate run gave 0.00284 at 40 seeds.
   - At 1000 seeds it could reach the threshold, which would make the rule give 0.5 and the outcome partial under (b).

4. **[does not affect a conclusion] The line "(a) 100 seeds" is inaccurate (cell 48).** Only λ = 0.05, 0.1 and 0.5 had 100 seeds; the others had 12 or 25. The rule turns on 0.1 and 0.5, and the rise across the grid is large.

5. **[does not affect a conclusion] Swarm choice for gamma_i (cell 56).**
   - The 2020 swarm was run with one seed, where reading (a) passes narrowly (1.61 against 1.55) and the cell prints "both readings: True".
   - I ran four more seed sets of 500 fits, best 50 kept. S25 gave 1.61 each time and S80 gave 1.53 to 1.69, so the pass is a tie. The single "True" should not be used as support.

6. **[does not affect a conclusion] Fewer fits than [F] (cell 22).** The 82 subjects had 200 fits with 20 kept, not 1000 with 100. The kept share is the same, and 600 pooled fits give the same slopes (p_ei 0.107).

7. **[does not affect a conclusion] Seed comparisons for the best-fit claims are unequal (cells 28, 50 to 54).** The own seed uses the best of 1000 fits; the other seeds and the code's penalty use the best of 100. Their disagreement overstates seed variation at the specified size.

8. **[does not affect a conclusion] Unstable perturbed fits are skipped (cell 50).** This rule is the author's own and is printed but not stated as an assumption. It drops 13 of 100 kept fits from the shares and changes the fit used for seed +4000. The own-seed best fit is unaffected.

9. **[does not affect a conclusion] "60 s" and "whole run" are not distinct readings (cells 8 to 18).** A 61 s run gives the same 29 Welch windows as 60 s. The notebook presents four readings without saying that two are identical.

10. **[does not affect a conclusion] Engine and reference disagree slightly (cell 20).** One of 3000 sets is classed differently and the largest cost difference is 3.7%. For 82 best fits I found differences below 2e-7.

**Checks that passed**
- **Swarm loop:** it follows `RunPSOJointFitting.m` step by step. A plain loop I wrote, with no pruning and another random generator, gave matching cost distributions for the five example subjects (KS p 0.12 to 0.64). It shares the engine's cost function.
- **Low p_ei slope:** my own fits gave 0.115 with Eq 12 and 0.274 with the code's penalty, so the low slope is not a seed artefact.
- **Deposited fits:** the authors' own λ scan at their 0.1 gives a p_ei slope of about 0.91, against 0.58 from their main set. This supports cell 24's remark that the deposited regularized fits are not a plain sample from the published code.
- **Helpers:** `djs`, `slope`, `kld` and `spectrum_of` behave correctly on synthetic inputs.
- **Data flow:** the deposited files are used only for the link claim and for comparison. There is no train/test split, so no leakage, and the paper states no chance level.

## C. What I could not check

- **figd reading (b):** I did not run 1000 seeds, as it would take roughly 25 minutes or more here. Median errors at λ = 0.1 and 0.5 from 1000 seeds per subject would settle it.
- **Best-fit claims under the code's penalty (fig2, fig5):** only the best of 100 is shown. A run of 1000 seeds for the five example subjects at Eq 12 λ = 0.05 would allow a like-for-like comparison.
- **Seed stability of fig2 and fig5 at the specified size:** this needs the best of 1000 for at least one more seed.
- **EDF reading and file hashes:** I relied on cells 1 to 10 for these. The exact match with the deposited spectra makes an error in channel, run order, scaling or subject numbering very unlikely.
- **Numbers printed inside the figures:** the supplied text does not contain them, so I took the claims file's values. The deposited fits reproduce the Fig 4, Fig B and Fig C slopes, apart from the label exchange in B2.
