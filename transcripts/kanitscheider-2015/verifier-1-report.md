**A. Outcomes** (27 claims in the claims file: 15 reproduced, 2 partially reproduced, 1 not reproduced, 9 blocked)

| Claim | Outcome | Reason |
|---|---|---|
| fig6-decoder-gap-7deg | reproduced | Training is above validation at every T, and the gap shrinks from 178.6 to 26.1 (v1 cell 17). The gap at T = 900 is 17.90% (asymptote a) or 18.10% (asymptote b) with the mean-of-100 decoder, inside 16.2–19.8. All 5 seeds agree. |
| fig6-bc-100-trials-7deg | reproduced | The first T within 10% is 100 under asymptote (a) and under (b) with the mean-of-100 decoder; BC/asymptote is 0.863 at 75 and 0.932 at 100 (cell 21). The result depends on the seed: 2 of 5 seeds give 75, which would be partial. |
| fig6-asymptote-between-bounds | reproduced | With the mean-of-100 decoder, 131.21 < 145.82 < 157.32 (cell 23). The single-split reading fails (validation 148.34). All four conditions hold with the mean-of-100 decoder. |
| fig6-decoder-gap-all-conditions | reproduced | With the mean-of-100 decoder the gaps run from 8.36% to 93.74%, inside 8.1–104.5% (cell 25), in all 5 seeds. The smallest gap (21 deg, no noise) is just below the paper's 9%. |
| fig6-bc-50-150-trials | reproduced | First T is 100, 75, 75 and 50 under reading (a) (cell 27). All 5 seeds give between 4 and 6 matching readings. |
| fig6-firing-rates | reproduced | Reading (a) gives 0.701, 0.681, 2.170 and 2.157, all within tolerance (cell 29). |
| fig6-percent-correct | reproduced | Reading (a) gives 77.0, 60.8, 92.4 and 69.8%, and 21 deg is above 7 deg at both noise levels (cell 31). I recomputed 77.0% from BC = 145.82. |
| s4-mse-cortical | reproduced | BC has the lower MSE in 3 of 4 conditions, and in 25 of 28 condition × T pairs (cell 33). All 5 seeds agree. |
| s5-shuffle-diag-cortical | reproduced (weak) | Only reading (a)(ii) passes, in all 5 seeds. Reading (i) fails for I_diag in every condition, because the decoder has the lower I_diag MSE, and (b)(ii) fails at seed 0 (BC I_diag at T = 150 is 32.4 against 11.5) (cell 35). See problem 2. |
| fig7c-50ms-low-counts | blocked (data_missing) | The bucket listing, which I checked myself, holds only V1data.mat (one count per unit and trial, no spike times) plus the code zip, so 50 ms counts cannot be formed. The one testable part, silent trials at 250 ms, comes out at 0.389%, 0.407% or 0.204% against 0.07% (cell 12), so the claim could not be reproduced in any case. |
| fig7c-50ms-bc-biased | blocked (data_missing) | Same archive limit: no 50 ms counts. |
| fig7c-100ms-unbiased-2n | blocked (data_missing) | Same archive limit: no 100 ms counts. |
| fig1b-decoder-underestimates | partially_reproduced | The decoder underestimates at every T, but the 90% crossing is at T/N = 20.55 (18.45–20.55 across seeds), outside 22.5–27.5 (model cell 8). |
| fig1c-naive-overestimates | reproduced | The excess over the truth falls from 524 to 4.6, and the naive mean is close to Eq 12 (738 against 725 at T = 50) (cell 10). |
| fig1d-bc-unbiased | reproduced | The bias is at most 2.96% (at most 4.10% across seeds), and the SD falls with T (cell 12). The two-standard-error reading fails at T = 2500 and 4000, which fits the deposited truth being an approximation (all-trial I is 215.3). |
| fig2a-relative-error-250 | not_reproduced | BC relative error is 12.14% against 11 ± 1.1, so just outside; it is 12.14–12.96% across all seeds. The decoder's 24.92% and the matching T of 929 are within tolerance (cell 14). |
| fig2a-bc-better-all-t | reproduced | The decoder/BC MSE ratio is at least 2.01 for T from 100 to 4000, and at least 1.59 across seeds (cell 16). |
| fig2bcd-population-size | blocked (data_missing) | The only deposited simulation is N = 50 (zip listing). |
| fig3-crossed-information | blocked (data_missing) | Populations A and B are not deposited. |
| fig4-ishuffle | reproduced | BC has the lower MSE at T from 100 to 4000, and the I_shuffle gap is larger below T = 1000 under both gap readings and both truths (cell 18). All 5 seeds agree. |
| fig5-idiag | reproduced | Relative errors are 5.80, 5.68 and 4.83%, and BC is lower at T ≥ 100 (cell 20). Seed +1000 fails the tolerance (I_shuffle 5.95%), so 4 of 5 seeds pass. |
| fig7ab-low-counts-model | partially_reproduced | The g = 30 count is 11.196, within 11.3 ± 1.13 (cell 22). The g = 1 simulation is not in the archive. |
| s1-variance-formula | blocked (data_missing) | The S1 Text model is not deposited. |
| s2-ishuffle-population-size | blocked (data_missing) | N = 250 is not deposited. |
| s3-unbiased-other-model | blocked (data_missing) | The S1 Text model is not deposited. |
| s6-von-mises-poisson | blocked (data_missing) | Not deposited. |
| s7-other-decoders | reproduced | Every decoder's MSE is above BC's at every T, neither alternative decoder beats early stopping at every T, and log10 run-time ratios are 1.24–1.90, inside 0.9–4.4 (other_decoders cell 7). All 5 seeds agree. |

**B. Problems**

1. [affects a conclusion] `early_stopping` starts the weights at zero (`w0_scale=0`), following the deposited code. The paper ("We initialize the weights randomly", Methods 2) and the claims file's fixed method both say random initialization.
   - The only variant run was v1 cell 19, on fig6 7 deg, and it shows the start matters. Validation at T = 50 falls from 62.6 to 7.6, and the T = 900 gap/BC moves from 15.5% to 18.6% to 27.6%.
   - No random-start variant was run on the model claims. A lower validation estimate would push the fig1b crossing up from T/N ≈ 20.6, possibly into 22.5–27.5, and would shift the decoder figures in fig2a, fig4 and fig5.
   - In cell 19, k = 0 with only 10 runs gives 15.5%, outside tolerance. So the fig6-gap result also depends on averaging many runs.
2. [affects a conclusion, plausibly not the outcome] In s5 test (ii) (`eval_s5`, cell 35), the I_diag decoder's "training value" is `shuf_tr`, which is information on the shuffled training data, i.e. I_shuffle.
   - The "gap" for I_diag (149.6 − 63.0 at 7 deg, no noise) therefore includes the I_shuffle − I_diag difference (~30) as well as overfitting.
   - s5 passes only under (a)(ii), so this choice carries the outcome. A cleaner test would use the shuffle-trained decoder evaluated on the original training trials.
   - The I_diag ground truth in test (i) is the validation value only. This is stated as an assumption, and (i) fails under both truths anyway.
3. [does not affect a conclusion] Cell 36 and the overview table call fig7c-50ms-low-counts blocked but do not record that its one testable conjunct fails. That conjunct is the 250 ms silent-trial share: 0.389%, 0.407% or 0.204% against 0.07%, where 2/2700 = 0.074% would have matched reading (b).
   - The file has 51 units where the paper and the data descriptor say 52 (cell 8). A missing unit could explain part of the gap.
4. [does not affect a conclusion] Some outcomes change with the seed:
   - fig6-bc-100-trials-7deg: 3 of 5 seeds give 100 (reproduced), 2 give 75 (partial).
   - fig5-idiag: 4 of 5 seeds pass.

   The outcomes above use the main seed, as the protocol does, but neither notebook flags this fragility.
5. [does not affect a conclusion] fig2a-relative-error-250 fails by 0.04 points.
   - With the information of all 100,000 deposited trials as truth (215.30, cell 3), from which the experiments are actually drawn, the main seed gives sqrt(25.94² + 1.91²)/215.30 ≈ 12.08%, inside tolerance.
   - The claims file fixes the deposited value as the truth for I, and other seeds reach 12.96%, so not_reproduced stands.
6. [does not affect a conclusion] `eval_gapall` (cell 25) reports the range [9.12, 76.18] from the first matching combination (asymptote a, single split). The mean-of-100 range, 8.36–93.74, is the one comparable with the paper's 9–95.
7. [does not affect a conclusion] The S7 run times come from a Python port running in 4 parallel processes. BC takes under a millisecond, where interpreter overhead dominates, so the ratios are not the paper's MATLAB timings. The pass is a range check only.
8. [does not affect a conclusion] For the simulation claims (fig2bcd, s2 and fig7ab at g = 1), the claims file allows reading (b), regenerating responses from the Methods section 8 model with the parameters of Tables 1 and 2. The notebook declined to do so. "data_missing" is accurate for the archive, but these claims were testable by simulation. fig3, s1, s3 and s6 also depend on parameters the paper leaves open.

Synthetic checks I ran on Gaussian data (N = 20, T = 30, 60, 200):
- `bc_fisher` is unbiased within about 1.5 SE, and its SD matches Eq 19 (39.95 against 42.18 at T = 30; 7.23 against 7.27 at T = 200).
- `bc_shuffle` and `bc_diag` converge to their analytic values by T = 200.
- `early_stopping` brackets the truth and converges as T grows (T = 3000: validation 15.6, truth 17.6, training 20.1).
- `fi_to_pc` reproduces 77.0% and 69.8%.
- The test-set second moment is normalised by 2·ntr rather than 2·nte, but ntr = nte always, so this has no effect.

**C. Could not check**

- **Fidelity of the ports to the deposited MATLAB code.** I did not download the zip, so I could not confirm the zero initialization, the step size of 1/(10 λmax), the stopping rule, the NT/NP/NR values, FI2Pcorrect.m (the formula that decides the percent-correct reading), or that main_CompareEstimators_V1Data.m uses V1data.mat as the Fig 6 counts. Printing the relevant lines of EarlyStopping.m, FI2Pcorrect.m and both main scripts in the notebook would settle this.
- **Random initialization on the model data.** The effect on fig1b, fig2a, fig4 and fig5 is unknown. Model runs with w0_scale > 0 (at least T = 500–2500 for the fig1b crossing) would show it.
- **s5 (ii) with a proper training value for I_diag.** This needs the shuffle-trained decoder's information on the original training trials.
- **Count window and missing unit.** The window behind the deposited counts, and the identity of the 52nd unit, cannot be determined from the archive. Only the descriptor or the authors could resolve this, so no notebook output would help.
- **How fragile fig6-bc-100 is.** The per-subsample SD of BC at T = 75 and 100 (the standard error of the mean) was not printed. It would show whether 75 against 100 is within sampling noise.
