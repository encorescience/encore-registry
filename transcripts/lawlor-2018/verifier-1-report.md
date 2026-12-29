**A. Outcomes**

There are 21 claims in `lawlor-2018.yaml`: 17 were tested and 4 are blocked. Reach set (ii) is the dataset's `visualize_data.m` rules. Cell 7 shows it is identical to the paper's own reach file, 368 of 368 reaches, so I take outcomes from (ii). The Methods widths are the main analysis and the code widths are a variant.

| Claim | Outcome | Reason |
|---|---|---|
| code-reach-set-link | reproduced | Cell 7: 368 and 368 reaches, 94 and 94 units. Spike counts, onset bins, directions and kinematics are all identical. |
| units-after-exclusion | reproduced | Cell 8: 48 units (MM) and 38 (MT), expected 48 ± 4.8 and 38 ± 3.8. The dataset holds 94 PMd units for MM where the paper says 95; MT matches at 49. |
| fig7-single-reach-corrections | reproduced | Cell 16, set (ii): LNP+DTW is better in 251 of 368 reaches. The panels show reach 154 shifted (+6.4 bins) and reach 315 stretched (spread ratio 1.21). Set (i) gives 40 of 81 (0.49), but set (i) is not the paper's reach set. |
| fig8-warp-paths | not_reproduced | Cell 17, Methods widths: reach 28 has the *smallest* diagonal share (0.033, against 0.10 and 0.067), so its test fails. The 154 and 315 tests pass. With code widths it passes only on a tie (0.133 = 0.133). The plotted path of reach 28 has long flat runs; it is not "relatively diagonal". |
| fig9-basic-sig-neurons | partially_reproduced | Cell 12, (ii): MM 24 (a) / 25 (b) and MT 23 significant, expected 28 ± 2.8. All are outside tolerance under every reading and both widths. "More than half" holds for MT, and for MM only under (b) (25 > 24). The criterion has no partial clause, so strictly this is a fail. |
| tab1-basic-time-warp-median | partially_reproduced | Cell 14, (ii): MM 0.00571 (inside, by 1e-5), MT 0.00783 (outside 0.0054–0.0066). Both are above zero. |
| tab1-shuffle-control | partially_reproduced | Cell 15, (ii): all medians are negative. MT is within tolerance (−0.0069 / −0.0065). MM is −0.0084 / −0.0078 / −0.0080, outside −0.0109 to −0.0089 under every grouping and seed. Counts (a) are 0–1, within tolerance. |
| tab1-comprehensive-time-warp | partially_reproduced | Cell 23, (ii) Methods widths: MM 0.00460 (just outside), MT 0.00517 (on the bound), counts 24 (within) and 23 (outside, range 18–22). Code widths miss as well. Both medians are above zero. |
| tab1-spike-history | partially_reproduced | Cell 24, (ii): medians 0.01300 and 0.01369 and the MM count of 40 are within tolerance. The MT count of 31 (32 with code widths) is outside 36 ± 3.6. Three of four values match; the criterion is all-or-nothing. |
| tab1-directional-tuning | partially_reproduced | Cell 25. With the code's model_num 10: Methods widths give MM 0.0105 and MT 0.0114 (both outside), counts 32 and 29 (within). Code widths with reading (b) put all four within tolerance. With the claims file's own description (only the 40 tuned columns removed), medians are 0.0016 and 0.0015, far off. The outcome rests on the choice of untuned model (problem 1). |
| tab1-effect-ordering | reproduced | Cell 26, (ii): all three conditions hold in both monkeys and both widths with the code's untuned model. They fail with the claims file's description, so this claim inherits problem 1. |
| prior-selection | reproduced | Cell 27, (ii): reading (b), summed held-out LL, puts 1:1:1 best (−192231 against −192444 for 2:1:1). Reading (a) puts 2:1:1 best, so the result is fragile and comes from a single fit. |
| lambda-insensitivity | not_reproduced | Cell 28, (ii): the median at λ 0.5 is 50% of the median at 0.05; the threshold is within 25%. The mean is 63%. |
| figs3-gain | reproduced | Cell 18/22: Monkey T has mean 1.000 and s.d. 0.093; pooled has s.d. 0.0988, which is within tolerance. Monkey M, the code's default, has s.d. 0.103, outside. "Nearly normal" is not tested: skew is about 0.9 and excess kurtosis about 4–5. |
| figs4-speed-threshold | reproduced | Cell 29, (ii): all medians are above zero. The 6 cm/s median (0.00400) lies inside the 8 cm/s CI, but only by about 3e-5. The 10 and 12 cm/s medians are above the 8 cm/s median. |
| figs5-bin-duration | reproduced | Cell 30, (ii): ratios to the 10 ms median are 0.99, 1, 1.52 and 1.92, all positive. The 40 ms ratio is close to the factor-of-two limit (problem 5). |
| figs6-convergence | partially_reproduced | Cell 20, MM (ii) Methods widths: stops at iteration 7 (in range), but training LL drops once by 1.5e-6, which fails "does not decrease". Code widths stop at 4, below 4.5. |
| figs1-warp-recovery-neurons | blocked (data_missing) | Simulations are not deposited. The S3 listing has only `data_and_scripts.tar.gz`, `docs/`, `checksums.md5` and `filelist.txt`, and the tar members in cell 3 contain no simulation files. |
| figs1-no-spurious-improvement | blocked (data_missing) | Same as above. |
| figs1-prior-effect | blocked (data_missing) | Same as above. |
| figs2-receptive-field-recovery | blocked (data_missing) | Same as above. |

The paper states no chance level. The shuffle control acts as the null: 0–1 significant neurons under reading (a), against the paper's 1 and 0. That supports reading (a): under reading (b), 28–39 neurons have intervals wholly below zero.

**B. Problems**

1. [affects a conclusion] Cells 21, 25 and 26, `build_design` 'untuned' vs 'untuned_code'. The directional-tuning criterion contradicts itself:
   - it names model_num 10 / `do_untuned_model`, which the notebook says leaves out velocity and acceleration too;
   - it also describes the model as "the 40 direction-tuned covariates left out", and the paper ("predictive power lost by leaving it out") supports that description.

   This is a claims-file misreading. The two models give medians about 7× apart. The outcomes of tab1-directional-tuning and tab1-effect-ordering rest on the code's model, whose contents I could not verify (the code is not in my materials). The tuning effect as reproduced therefore includes the loss of the velocity and acceleration terms.
2. [affects a conclusion] Cell 17, `path_stats` (fig8 criterion). "Share of diagonal steps" is a poor proxy for "relatively diagonal". Under the uniform prior the paths are mostly 0/+2 steps: the median diagonal share over all reaches is 0.07. The 315 "stretch" test passes for 100% of reaches, so it discriminates nothing; 43% of reaches pass the 154 test. This is a claims-file problem. Even so, the plotted path of reach 28 is not near-diagonal either.
3. [affects a conclusion] Cells 15, 23 and 29, boundary margins. These pass or fail by less than the printed precision or the seed spread:
   - basic-median MM: 0.00571 against an upper bound of 0.00572;
   - comprehensive MT: 0.00517 against a bound of 0.00517, with `MED` never printed at full precision;
   - comprehensive MT count: seeds 21–23 straddle the bound of 22;
   - figs4: 0.00400 against a CI lower bound of 0.00391–0.00397.
4. [does not affect a conclusion] `methods_reach_rules`, reading (i). It counts any local maximum of raw 10 ms speed, which keeps 81 of 368 MM reaches. The link claim shows the paper used the 368-reach set. Reading (i) is the claims file's, but the paper's own data file contradicts it, so set-(i) failures should not count against the paper.
5. [affects a conclusion] `movement_widths` / `build_design` at 20 and 40 ms (cell 30). Widths and shifts are rounded to whole bins, so they are not "kept fixed in milliseconds" as the criterion says. At 40 ms the Methods widths come out at about 80, 160 and 240 ms where they should be 100, 150 and 200. With code widths, two columns are identical. The 40 ms ratio of 1.92 is close enough to the limit that this could flip the outcome.
6. [does not affect a conclusion] `movement_widths`: `mround(0.075/0.01)` = 8, so the "150 ms" basis is actually 160 ms in both readings. The first Methods width is left unrounded (3.75). The paper's garbled formula, (1+cos 2π(t−c)/w)/2, could mean w is the full support. That reading was not run. The FWHM reading is reasonable because it makes the code and the Methods agree on 3 of 4 widths.
7. [does not affect a conclusion] figs6, cells 19–20, `fit_lntwp`. The stopping rule uses held-out LL (the code's `LLHD_mean`), while the claims file says training LL. Applied to the printed training values, the claims file's rule would stop MM (ii) at iteration 5 instead of 7; both are in range.
8. [does not affect a conclusion] `fit_lntwp` / `stdize` standardise covariates over all bins, held-out reaches included, before cross validation. This uses covariates only, not responses, and glum rescales on the training bins. 12 GLM fits warned of non-convergence (cell 31). glum's equivalence to `lassoglm` was argued but never checked numerically.
9. [does not affect a conclusion] `remove_duplicate_neurons` drops both units if their rates tie exactly. That never happens here.
10. [does not affect a conclusion] Cell 32 still holds the author's outcome table and "differences" text, which the brief said had been removed. I derived my outcomes from the cell outputs.

Synthetic tests on the helpers all passed:
- `bootci_rpr2` matches scipy's BCa (0.1004–0.1095 against 0.1004–0.1091).
- `dtw_paths` recovers a 6-bin shift near the response peak.
- The movement filter centres run from −300 to +100 ms around onset.
- The kinematic filter offsets are 0 and −150 ms.
- The spike-history basis peaks at lags 1, 3, 4, 7 and 12 bins.
- `pseudo_r2` gives 1 for a perfect prediction and 0 for the mean.

**C. Not checked**

- **The LNTWP code** (model_num 10 contents, filter offsets, `LLHD_mean`, bootci call) is not in my materials. A cell printing the relevant lines of `TW_define_filters.m`, `fit_model.m` and `main.m` at the pinned commit would settle problem 1 and the stopping metric.
- **Fig8 path shape:** per-reach max and mean |τ−t| and the overall slope for reaches 28, 154, 276 and 315, against the distribution over all reaches.
- **Exact boundary values:** the medians in cells 14 and 23 at full precision, and the iteration at which the 1.5e-6 training-LL dip occurs.
- **figs5 with fixed widths:** a run with bin widths kept exactly in milliseconds at 20 and 40 ms.
- **Per-neuron Fig 9 comparison:** the significance indicators against the paper's Fig. 9/10 left panel, which would show whether the misses come from the same neurons.
