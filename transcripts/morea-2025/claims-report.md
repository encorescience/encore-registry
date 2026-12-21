I wrote `claims/morea-2025.yaml` with 24 claims. The quote checker reports no problems: every quote and all 40 recorded statistical values were found in the text. Nothing is committed.

**Text read.** The version of record, open access, from Europe PMC (PMC12517361): the main text with General methods, each experiment's Methods, the figure legends and Table 1. The paper cites no supplement and links no analysis code, so there was no code to read. Its Data availability statement points to OSF 4rn7p for the data and the model simulations. That project ("Preview crowding") describes itself as holding the simulation code and its results. I did not open it, because it is part of the dataset.

**Claims.**
- **Counts:** all 24 have quotes; 18 carry statistics, all 24 have a criterion, and 15 have expected values with 10% tolerances (F, partial η², d, Pearson r). None are `inferred`, and all use `data: dataset`.
- **Behaviour (18 claims):** Experiment 1 (crowding at 160 and 20 ms, the duration × flanker interaction, less crowding with Cubes and Rectangles than Lines at 160 ms, no flanker difference at 20 ms, the drop from 20 to 160 ms). Experiment 2 (crowding at 20 ms, interaction, Cubes preview reduces crowding, no effect of a Lines preview or of postview, preview comparable to 160 ms). Experiment 3 (effect of ISI, preview effect up to 1,000 ms). Experiment 4 (effect of intermediate flanker, Cubes and Rectangles, Triangles and Central-Rectangle, no effect of Scrambled Cubes and Lines, the Table 1 pairs).
- **Model (6 claims):** the LAMINART pattern for Experiments 1 to 4, the segmentation mechanism in Figures 3 and 4, and the correlations of r = −0.83 and −0.81 with behavioural thresholds.

**Details the paper leaves open, and the readings named:**
- **Threshold fit:** the fitting method, the lapse rate, and whether the two 80-trial blocks are pooled. The readings are one maximum-likelihood fit to all 160 trials, or one fit per block with the thresholds averaged. Per-observer thresholds in the dataset take precedence if present. Statistics run on arcsec, with log thresholds as a variant.
- **Exclusions:** the paper gives no numeric rule. The criteria use the dataset's own exclusion marks if it has any; otherwise they name what is done and record it as a deviation.
- **Effect size d:** the paper never defines it. Every reported value equals |t|/√n; this is read from the numbers, not stated, and is recorded as such.
- **Post hoc tests in Experiments 1 and 2:** the degrees of freedom are fractional (t(51.8), t(37.2), t(35.9)), yet the figure legends say "paired t-tests". The readings are mixed-model contrasts with Satterthwaite degrees of freedom, contrasts from the ANOVA with pooled error, or paired t-tests. The Bonferroni family is either all 15 pairs or only the reported contrasts.
- **Vernier-alone tests in Experiment 1:** the Bonferroni family is either 3 or 6 tests.
- **Experiment 3 model:** F(7, 64) does not fit 10 observers × 8 levels, which gives 63. The readings are a repeated-measures ANOVA or a linear mixed model. The post hoc tests are either model contrasts or paired one-tailed t-tests.
- **Experiment 4 tests:** the FDR family is all 21 pairs or 6 tests against the baseline, each read one- and two-tailed.
- **Borderline p-values:** the paper calls 600 ms significant at a printed p = 0.05 but calls Scrambled Cubes not significant at the same printed value. The criteria follow the paper's own reading for each and report the exact p.
- **Correlations with the model:** which conditions enter is not stated. The readings are with the baseline, without it, or also with the unflanked vernier.
- **Model evidence:** it is summed over steps that "generally" span 20 to 100 ms. The criteria use that window, with the deposited summary values taking precedence where present.
- **"Comparable" (Experiment 2 against Experiment 1):** the paper gives no measure. The criterion names two readings: a ratio within a factor of 1.5, and a Welch test.
- **Model segmentation (Figures 3 and 4):** the paper gives no measure. The criterion uses a 0.5 split of contour activity between layers, a choice made here and stated as one. This claim can be tested only if layer activity is among the deposited results.

**Missing from the paper:** a numeric exclusion rule, a definition of d, and the exact statistical model behind the fractional degrees of freedom and Experiment 3's F(7, 64). No claim was blocked for lack of text.
