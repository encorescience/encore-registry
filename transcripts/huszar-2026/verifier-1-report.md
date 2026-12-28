**Report, round 1 verification, doi:10.1016/j.neuron.2026.07.023**

The claims file has 57 claims. The notebooks test 47 and block 10. My outcomes for the 47 are 27 reproduced, 8 partially_reproduced and 12 not_reproduced. "Seeds" means the claim's seed plus four more. Cell numbers refer to S (`subspaces_and_interneurons`), D (`decoders`) and A (`alternation`).

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| cell-counts | reproduced | All six counts are within tolerance; the largest difference is 5 units (S16). |
| light-responsive-counts | partially_reproduced | CA3 is 276 (paper 277). CA1 is 379, outside 330 ± 33. Dropping flagged long-latency cells gives 362, just inside (S18). |
| latency-classes | blocked (data_missing) | 14 of the 35 labelled sessions have no pulses, and the long-latency flag exists in 8 files (S14, S20). |
| fig1d-sbd-correlation-behavior | reproduced | The intervals are above zero in CA1, CA3-CA1 and CA3, under all seeds (S24). |
| figs1gh-sbd-correlation-spwr | reproduced | All 12 contrasts are above zero (S26). |
| figs1gh-spwr-correlation-unchanged | reproduced | Interaction p = 0.112 and 0.545. This is fragile, see B3. |
| figs1ij-robust-sample-firing | partially_reproduced | 15 of 18 contrasts are above zero. The failures are behavior in CA3-CA1 (both controls) and CA3 (rate-matched) (S30). |
| figs1efk-short-latency-correlation | blocked (data_missing) | It needs the latency classes. A partial test is possible, see B14. |
| trials-per-session | reproduced | 34.19 completed trials and 34.79 with aborted ones, against 34.8 ± 2.5 (S32). |
| fig2c-learning-curve | partially_reproduced | 4 of 6 comparisons hold. Rewarded fraction and angle do not change by trials 3-4 (S34). |
| fig2d-memory-retrieval | reproduced | +6.39 s [4.12, 8.69] (S36). |
| figs2abc-previous-day-memory | not_reproduced | +1.68 s [-0.66, 4.05] with only 13 day pairs, so power is low (S38). |
| fig3a-new-old-subspaces | partially_reproduced | Rule (b) finds both subspaces in 39 of 42 sessions, but 14 sessions have fewer than five components (paper 6). Rule (a) fails, with 446 components significant in both rests. See B1. |
| figs3e-no-arousal-information | reproduced | No contrastive subspace exceeds shuffled PCA, and PCA does (S42). |
| fig4b-new-subspace-grows | reproduced | Late minus early 0.196 [0.142, 0.251] (S46). |
| fig4c-probe-expression | reproduced | Probe 1 is -0.071 and Probe 2 is +0.120; both intervals leave out zero (S48). |
| fig4e-near-reward-learning | reproduced | 0.155 [0.079, 0.225], and it holds under every reading (S50). |
| fig4d-backward-shift | reproduced | Both measures hold under both bout readings (S52). z rises at every distance, so a general increase would also pass. |
| fig4d-no-interaction | reproduced | F = 0.516, p = 1 (S54). |
| fig4f-retrieval-correlation | not_reproduced | Slope 4.0 s [-14.9, 22.9], R2 0.005. The paper gives 52.1 and 0.11 (S56). |
| figs4b-no-correlation-other-subsessions | reproduced | Both slope intervals include zero (S58). This carries little weight, as the Probe 2 relation is also absent. |
| fig4f-near-reward-probe2 | reproduced | 0.188 [0.099, 0.280], 41 sessions (S60). |
| figs4d-alternation-grows | reproduced | Both readings are above zero (A6). |
| figs4e-alternation-no-distance | reproduced | -0.023 [-0.085, 0.042] (A8). |
| figs4ij-reward-component-probe2 | not_reproduced | The reward component is also above zero in Probe 1: 2.84 (a) and 2.31 (b) (S62). The Probe 2 effect is larger. |
| figs4l-reward-component-rest2 | not_reproduced | The intervals include zero: [-0.025, 0.138] and [-0.002, 0.133] (S64). Reading (b) is borderline, at 97.1% one-sided. |
| figs4k-reward-component-overlap | reproduced | New is above chance and old is not, under all four readings and all seeds (S66). |
| figs5b-components-not-place-tuned | not_reproduced | New and old are both above zero under both readings (S68). The PCA effect is about 6 to 22 times larger. |
| figs3fh-remapping | reproduced | 26.7% (a) and 79.7% (b), against an assumed 25% threshold (S70). |
| figs3i-learning-map-like-probe2 | reproduced | Reading (a) is 0.017 [0.006, 0.029]. Reading (b) shows nothing (S72). |
| figs3j-remapping-unrelated-to-retrieval | reproduced | Slope -2.7 [-42, 37] (S74). |
| figs2d-old-subspace-previous-day | not_reproduced | Slope -2.1 [-35.5, 31.2], n = 13 (S76). The interval is too wide to argue against the paper. |
| figs5a-pca-decodes-better | reproduced | New is +4.93 cm and old +6.06 cm over PCA (D6). |
| fig5c-new-decoder-near-reward | reproduced | Both parts hold under every reading (D8). "Only" the new decoder is weaker, see B10. |
| fig5d-no-interaction | reproduced | p = 1 for both decoders (D10). |
| fig6a-sbd-coordinated-new | not_reproduced | 0.0014 [-0.0013, 0.0040]; one seed of five passes (D12). See B2. |
| figs6b-no-difference-old | reproduced | [-0.0005, 0.0045]. Two of five seeds exclude zero, on the negative side (D14). |
| figs6cd-similar-loadings | reproduced | Both intervals of reading (a) include zero (D16). |
| fig6b-coordination-expands | not_reproduced | The early 0-5 cm effect is slightly negative, and the bin counts do not grow under distance reading (a) (D18). See B5. |
| fig6c-ca1-not-ca3 | partially_reproduced | CA1 is above zero, CA3-CA1 is not, and CA3 shows no effect. Four of five seeds agree (D20). |
| figs1l-short-latency-coordination | blocked (data_missing) | It needs the latency classes. See B14. |
| fig6d-region-order | not_reproduced | CA1 0.171, CA3 0.158, CA3-CA1 0.157, so CA3 is not lowest. Two seeds give partial (D22). |
| figs6e-shuffle-error | reproduced | Only control (b) passes. Under (a), CA3 is also below control (D24). |
| figs6fg-error-growth | reproduced | Reading (a) is -0.026 [-0.044, -0.011]. Reading (b) and the unpaired version include zero (D26). |
| fig7b-interneuron-modulation | not_reproduced | (a) gives 45.7% modulated, 0.3 points under the limit. (b) gives 52.9%, but 48.1% positive. Seeds give N, N, N, R, P (S78). |
| fig7d-convergence-by-modulation | partially_reproduced | The order holds in CA3-CA1 and CA3. CA1 is reversed: -4.2 positive, +4.0 negative (S80). |
| interneurons-with-sbd-input | partially_reproduced | 69.4% and 74.4%, against 38.4% and 47.5%. Only the order holds (S82). |
| fig7e-ca1-indegree | not_reproduced | Slope -0.020 [-0.153, 0.114]; all four readings fail (S86). |
| fig7e-ca3-indegree | not_reproduced | Slope 0.129 [0.050, 0.207] excludes zero (S88). See B4. |
| figs7d-convergence-coordination | partially_reproduced | Only CA1 is above zero, and CA3 shows no effect. Seeds give P, P, P, R, N (D28). See B6. |
| fig8a-pv-sst-fractions, fig8b-pv-convergence, fig8b-sst-convergence, pv-sst-with-sbd-input, fig8c-pv-ca1-indegree, fig8c-pv-ca3-indegree, fig8d-sst-indegree | blocked (data_missing) | The units tables have no PV or SST labels and no waveforms (S14). See B13. |

## B. Problems

1. **[affects a conclusion] S40, `subspaces`.** Under rule (b), "none significant in both rests" cannot fail. The code gives each component to one rest and hard-codes the overlap as zeros. The partial outcome for fig3a rests on this. The notebook should say the condition is met by construction.
2. **[affects a conclusion] D12, D20, `attribute`.** The integrated-gradients baseline decides fig6a.
   - The paper says "zero activity". The claims file follows the code's per-cell minimum.
   - With numerical zero, fig6a becomes positive, 0.0045 [0.0019, 0.0072]. CA3 also becomes positive in fig6c, which would then fail.
   - The variant is run under one seed only and has no stated outcome.
3. **[affects a conclusion] S28.** The ANOVA treats the same pairs in Rest 1 and Rest 2 as independent, which loses power. The paired bootstrap for reading (a) excludes zero (0.0011 [0.0001, 0.0020]), as do CA3-CA1 and CA3. "Unchanged" depends on the claims file's assumed test.
4. **[affects a conclusion] S82 to S88, `connected`.** The detector finds far more connections than the paper implies.
   - 16.9% of pairs count as connected, and in-degree reaches 38. The paper's fits imply about 6 to 8 points.
   - On independent synthetic trains I got about 1 to 2% false positives, so the function runs as designed. The cause of the excess is unknown.
   - fig7d, fig7e and figs7d inherit it. The CA3 slope rests on many in-degrees with one interneuron each. It includes zero at p < 1e-5 and in the reading (a, a) fit to single interneurons.
5. **[affects a conclusion] D18.** fig6b is judged only on distance reading (a) of M7. Reading (b), which the paper also allows, gives partially reproduced in the decile. It rests on one late bin of six.
6. **[affects a conclusion] D28.** The high-convergence cutoff comes out at 0.80 and 0.75, against the paper's "roughly > 0.5". Taking the percentile over all pairs gives 0.40, which is closer, and that variant meets the full criterion. The claims file's reason for its choice is not borne out.
7. **[affects a conclusion] S18, S30.** The notebook gives "partially reproduced" where the criteria for light-responsive-counts and figs1ij define no partial outcome. The rule is the author's and is not stated. I reached the same outcomes.
8. **[does not affect a conclusion] S30.** Control (a) uses one random draw of DBD pairs per seed. Averaging over many draws would separate lost power from a lost effect.
9. **[does not affect a conclusion] S5 to S7, D.** The stored speed lags position by 0.5 s in all 42 sessions. The corrected-speed variant is run for many claims in S. It is not run for the decoders, importance weights, shuffles, rate maps, demixed PCA or arousal classifiers. Effects there are unchecked.
10. **[does not affect a conclusion] Claims file, fig5c.** The statement says "only" the new decoder, but the criterion does not test this. Under reading (b) the old decoder is also better near reward (-2.94 [-4.25, -1.62]). PCA is too, under reading (a).
11. **[does not affect a conclusion] `session_two`, `GP`.**
    - Session 221102 trains on 4469 bins, not 5000, and this is not stated.
    - Mean test data is 7.3 ± 0.3 min per session, against the paper's 9.4 ± 0.84. The notebook does not mention this.
    - The docstring gives an active set of 1000 as the `fitrgp` default. MathWorks documents min(2000, n) for this fit method.
    - Random splits of smoothed, adjacent bins leak between training and test. This is the paper's own method, so absolute errors are optimistic.
12. **[does not affect a conclusion] A2, A4.** The notebook uses 64 sessions where the paper uses 52, and does not explain the difference. Five have fewer than the paper's minimum of 20 trials. The 100-ripple minimum is the author's own.
13. **[does not affect a conclusion] Claims file header and S89.** The paper names a second data source, `https://buzsakilab.nyumc.org/datasets/HuszarR/optotagCA1CA3/`. Neither the claims file nor the notebooks mention it. It might hold the missing labels, waveforms or pulses. "Blocked" is right for the DANDI version only.
14. **[does not affect a conclusion] S22, S89, `latencies`.**
    - 91 of 219 light-responsive cells show fewer than two spikes within 20 ms of light on their own shank. That is implausible for cells that passed the tests, and suggests a shank-to-LED mapping error.
    - figs1efk and figs1l could be tested in part, on the 21 sessions with pulses or the 8 with the flag. The notebook does not say so. Its "without long latency" variants (S24, S26, D20) already cover the flagged cells.
15. **[does not affect a conclusion] S8 to S10.** Ripple times in session 221102 are 3.34 s late and are used uncorrected. The correction is shown for that session only. It still has fewer than five components after correction, so the fig3a count does not change.
16. **[does not affect a conclusion] S68, D12, D20.** Pooled pairs are treated as independent, as in the paper. In fig6c the CA1 effect is negative in 5 of 7 mice while the pooled effect is positive. In figs5b the new-subspace effect disappears with one value per session.
17. **[does not affect a conclusion] S70.** There is no within-session reliability control, so "a field in one probe only" may partly reflect noisy maps.

**Helper checks on synthetic data**
- These agreed with independent calculations: `gcpca`, the r2 behind `expression`, `attributions` (against numerical integration, and completeness), the identity shuffler and `corr_pairs`.
- `dpca`, `glm` and `connected` recovered planted effects.
- The GLM's false-positive rate was 4% on independent data and 19% when rate and z were both autocorrelated. The 51.1% figure in the paper has the same weakness.

**Archive check**
- 001880 has one published version, with 42 NWB files matching the notebook's sessions per mouse. It holds no extra files and none of the 23 Kilosort4 sessions.
- The API metadata lists no waveform or cell-class data.
- 000552 has 115 files, 104 of them processed, as the notebook says.

## C. What I could not check

- **Paper's code:** claims about `gcPCA_hpc.m`, `run_gcpca.m`, `get_projDiff.m`, `dpca.py` and buzcode are unverified, as those files were not supplied. Quoting the cited lines would allow it.
- **Contents of the NWB files:** I relied on S14 for the missing labels and waveforms. A full listing of one file's groups would also show whether stored bout labels exist, which the fig2c criterion prefers.
- **Rate maps:** `rate_maps` clips positions to 0-95 cm, and the position range for 001880 is never printed. Only about 9% of cells have a field in a given subsession. Printing the range and a few maps would settle whether clipping matters.
- **Light-source readings:** the notebook does not say whether the stored labels follow own-shank or any-source light. Recomputed tests for the 21 sessions with pulses would show this.
- **fig6b sample sizes:** the number of sessions and bins behind each distance and epoch cell is not printed.
- **Connection excess:** example cross-correlograms and the connection rate per session, split by same and different shank, would help locate the cause.
- **Lab server:** I did not open it, as it is outside the materials I was given.
