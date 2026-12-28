# Verifier report, round 1: doi:10.1073/pnas.2410768122

The claims file lists 38 claims, including the link claim. My outcomes are 34 reproduced, 4 partially reproduced, 0 not reproduced and 0 blocked. "p_i" is the code's correction and "p_ii" is Holm with 6 tests, readings (i) and (ii) of (T5).

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| stimulus-label-link | reproduced | Cell 13: 22 stimuli agree with the published per-fly values, and S15 and S16 agree with the raw second run (difference 0.0). The best match has the same name for 24 of 24. |
| fig1e-sinusoid-obeys-symmetry | reproduced, open to dispute (B1) | Cell 17: the claim's own seed gives p = 0.046. Only 4.2% of 1000 further splits have p < 0.05 (median p 0.47), which is the false-positive rate expected if the symmetry holds. |
| fig1f-stationary-sawtooth | reproduced | Cell 19: p = 0.011, and 0.0095 to 0.025 over the other seeds; n = 12. |
| fig1g-light-edges | reproduced | Cell 21: +63.8 and −44.9 deg/s; the sum is 19.0, p = 0.0032. Light edges are stronger. |
| fig1h-uneven-square-wave | reproduced | Cell 23: +47.1 and −55.1 deg/s; the sum is −8.0, p = 0.0099. |
| figs2a-drifting-sawtooth | reproduced | Cell 25: the sum is 9.6, p = 0.0088, n = 17. It depends on the fly selection (B3). |
| figs2b-jittered-sawtooth | reproduced | Cell 27: p = 0.0002; all 12 flies are positive. |
| figs2cd-opposing-alternating-edges | reproduced | Cell 29: p = 0.011 (opposing) and 0.00017 (alternating). |
| figs2cd-opposite-directions | reproduced | Cell 31: +10.4 and −13.9 deg/s, both significant. |
| fig3-symmetry-suite | reproduced | Cell 34: 24 of 24 classed as expected, none space-reversal symmetric. |
| figs3-mean-responses | reproduced | Cell 39: all six means are within tolerance. S4, S16 and S12 are the three largest. |
| fig4a-s2-time | reproduced | Cell 41: mean 13.3, corrected p = 0.0165. |
| fig4b-s20-time | reproduced | Cell 43: pooled mean −4.77, p_i = 0.036. It is not significant under reading (a) or under p_ii (B4). |
| fig4-s2-s20-contrast-and-contrast-time | reproduced | Cell 45: all four conditions hold under both corrections. |
| fig5a-many-break-time | reproduced | Cell 47: 10 significant against 9 ± 1 (S16 is extra), and all three means are within tolerance. |
| fig5b-many-break-contrast-time | reproduced | Cell 49: 9 significant against 8 ± 1 (S16 is extra). |
| figs4c-many-break-contrast | reproduced | Cell 51: 9 significant, 5 of them with no net edges. |
| fig5a-s14-net-zero-edges | reproduced | Cell 53: net counts (0, 0), p_i = 5.7e-5, rank 2 of 32. |
| fig5a-contrast-symmetric-stimuli-break-time | partially_reproduced | Cell 55: S14 is significant. S4 is not (p_i = 0.092, uncorrected p = 0.023), as in Figure S4A. |
| fig5b-strongest-contrast-time-net-zero | partially_reproduced | Cell 57: the first five have no net edges, but the sixth is S8 (+2, +2), as in Figure S4B. |
| fig5c-edge-model-time | reproduced | Cell 61: r2 = 0.231 (0.236 ± 0.024). Dark weight +1.81, p = 4.6e-5; light weight not significant. |
| fig5e-edge-model-contrast-time | reproduced | Cell 63: p = 0.62 and 0.27. The r2 of 0.0020 does not round to the printed 0.001, but the criterion only asks for it to be reported. |
| fig5d-symmetry-model-time | partially_reproduced | Cell 65: the XCT weight is −3.59, p = 0.016, the smallest p. The r2 of 0.210 is below 0.252 ± 0.025. |
| fig5f-symmetry-model-contrast-time | reproduced | Cell 67: r2 = 0.490. CT weight +5.83, p = 1.7e-6, the smallest p. |
| fig5f-net-turning-to-contrast-time-symmetric | reproduced | Cell 69: S5, S6, S14, S19 and S20 each have a significant measurement in every variant. |
| figs4cf-contrast-models | reproduced | Cell 71: r2 = 0.0776 and 0.452, both within tolerance. The three weights are negative and significant. |
| appendix2-space-time-symmetric-null | reproduced | Cell 73: the smallest doubly corrected p is 0.178. With a single correction over the eight it is 0.0595. |
| fig6-model-performance | reproduced, stored outputs | Cell 77: the median test r2 is 0.91 under both readings. |
| fig6g-models-edges | reproduced, stored outputs | Cell 79: median metric +6.56, and all networks share the sign. |
| fig6hi-models-sawtooth-s14 | reproduced, stored outputs | Cell 81: MAD 94.6 against 2.25 (sawtooth) and 9.47 against 2.68 (S14). 99.8% of networks share the sign. |
| fig6-models-same-direction-as-flies | reproduced, stored outputs | Cell 83: three of three signs agree at contrast 0.05. The sign changes with contrast for edges and sawtooth. |
| fig7bc-contrast-reversed-training | reproduced, stored outputs | Cell 85: +6.56 and −6.53 (edges), +94.1 and −93.4 (sawtooth). |
| fig7ef-symmetric-training-preserves | reproduced, stored outputs | Cell 87: MAD ratios are 0.02 to 0.12. |
| fig7dg-s14-training | reproduced, stored outputs | Cell 89: medians 10.15 and 10.12. MAD 9.5 for both, against 3.2 and 2.7. |
| fig7ij-depth-restores-symmetry | partially_reproduced, stored outputs | Cell 92: part 1 holds in 8 of 8 cases. Part 2 fails in 1 of 32: Gaussian, 4 channels, 1 layer, sawtooth, MAD 16.37 against a bound of 5.46. The criterion requires every depth. |
| fig7k-depth-s14 | reproduced, stored outputs | Cell 94: at 4 layers the other three sets are 7.6 to 15.6 times the Gaussian MAD. |
| appendix1-classical-models-obey | reproduced | Cell 97: the sums are at most 5e-16, with responses up to 0.9. |
| appendix2-pairwise-estimators-obey | reproduced | Cells 97 and 99: the second-order sum is about 1e-16. The third-order sum is nonzero for 12 of 24 stimuli. |

**Blocked claims.** The notebook treats none as blocked.

**Archive check.** Version 0.250125.0601 is the only published version and has 220 assets. Half are in folders named by group and half in folders named by number only, consistent with the duplication in cell 6. All nine C-XT-XCT assets come from the sessions of 2022-10-19 15:29:34 and 2022-10-26 17:07:34, so the first runs behind S15 and S16 are absent.

## B. Problems

1. **[affects a conclusion]** Cell 17, fig1e.
   - The pre-set seed gives p = 0.046, which read literally is "not reproduced". The criterion does not say whether the first seed or the share of splits decides. The conclusion must state this and must not quote only the favourable seeds.
   - The test is also close to empty. The reversed grating is the mirror image, so the metric compares two random halves of the same mirror-symmetrized trials. Its expected value is 0 whatever the fly does. This limit comes from the paper's own method.

2. **[affects a conclusion]** Cells 74 to 94, `network_outputs`.
   - The Figure 6 and 7 claims are computed from the authors' stored network responses and stored test r2. This checks the summary step, not the training or the simulated stimuli.
   - fig6-model-performance only re-reads the authors' rounded r2.
   - The notebook says so in cells 0 and 74. Each outcome should carry the same qualification.

3. **[affects a conclusion]** Cell 25, `responsive`, figs2a. The result needs a fly filter that the paper never mentions. With all 20 flies p = 0.17, and with the 17 kept p = 0.0088. The filter is in the authors' code and the variant is shown, but the dependence should be stated. The other Figure 1 and S2 breaking results survive without the filter.

4. **[affects a conclusion]** Cells 43, 47 and 49, choice of correction.
   - The Figure 5 legend and the SI describe Holm for 6 comparisons, which is p_ii. Under it S20 is not significant (0.144).
   - The time count under p_ii is 7 of 32, outside 9 ± 1. The contrast-time count is 8 and still passes.
   - The claims file makes p_i the main result, so my outcomes stand. fig4b and fig5a-many hold only under the code's correction.

5. **[affects a conclusion]** Cells 7 and 65, missing runs for S15 and S16. With both runs, the fig5d r2 is 0.2524 and XCT has p = 0.0065, matching the paper. The partial outcome therefore reflects an incomplete deposit, not a failed analysis. The same gap explains the extra S16 in cells 47 and 49.

6. **[does not affect a conclusion]** `measurements`, pooled values.
   - Two values from one fly are treated as independent, which inflates n (for example 16 for 8 flies). This follows the authors' code.
   - Averaging within fly gives counts of 8 (time), 5 (contrast-time) and 7 (contrast). The last two would fall outside tolerance.
   - In fig5d the smallest p then moves from XCT (0.058) to T (0.048).

7. **[does not affect a conclusion]** Cell 57. In the "first trial" variant the sixth-ranked response is S6 rather than S8, so the sentence in the paper would hold. The partial outcome rests on a near tie (7.27 against 7.09).

8. **[does not affect a conclusion]** Cell 15, fly numbers.
   - The notebook has 10, 12, 17 and 14 flies where the legends say 9, 8, 8 and 8.
   - The repository's sine panel shows about 10 flies. Its uneven-square panel shows clearly more than 8, with means near 47 and −55, matching cell 23. The legend numbers look wrong, not the selection.

9. **[does not affect a conclusion]** `EXPERIMENTS`, genotype. The drifting sawtooth recordings are in a folder named `w_+;+;+(empty single)`, and the other sawtooth recordings in `IsoD1_margarida`. The claims file header calls all flies wild type Oregon R. The notebook does not mention the difference.

10. **[does not affect a conclusion]** Cell 74, reading (N). The claims file names "reversed in space and time" as a variant for the training counterparts. It was not run, and the notebook does not say so. It cannot be run without retraining.

11. **[does not affect a conclusion]** Cell 83. The sawtooth orientation is asserted from a drawing "not shown here". I checked the repository's panel and `sawtooth_gradient.py`: contrast rises left to right in both, so the assumption is correct.

**Misreadings of the paper in the claims file.** None that changes a test. The header's strain statement (B9) is the only mismatch I found.

**Checks that passed**
- **Response window and trial filter:** both match `PlotTimeTraces_Nathan.m`, `GetProcessedTrials.m` and `FilterStartTimes.m`. The durations used are the longest epoch of each experiment.
- **Epoch pairs:** they match `figure1.m`.
- **Pooling signs:** they match (T5) for all 24 stimuli and all three metrics.
- **`transform` and `movie`:** they agree exactly for T, X and C on all 24 stimuli.
- **`holm_six` and `trial_means`:** both are correct on synthetic input.
- **Network indexing:** it matches `figure6.ipynb` and `figure7.ipynb`, and my recomputed 1-layer MADs match cell 90.
- **Leakage:** no model is trained here, so train and test leakage does not arise in this notebook.
- **Chance level:** the paper states none for a selection.

## C. What I could not check

- **Network training, test split and leakage in the authors' data.** This needs the images or the stored predictions (`y_test_all`, `y_pred_all`). A cell recomputing r2 from those would have helped.
- **The stated closure of the image library.** My request to the record returned HTTP 403, which fits "could not be fetched", but the dates are unsupported. The output of the attempted download would have shown it.
- **The paper's own random split for Figure 1E (MATLAB seed 14).** An emulation of that random stream, or a stated rule for deciding over splits, would settle B1.
- **The failing case in fig7ij.** The notebook prints only the MAD. My own check gives a median of −0.8 and a 5 to 95% range of −50 to +50, so these networks scatter around 0 rather than share a bias. The median and percentiles from `depth` should be printed.
- **Printed panels of Figures 1, 4, 6 and 7.** They are not in the supplied text. I compared only three Figure 1 image files from the repository.
