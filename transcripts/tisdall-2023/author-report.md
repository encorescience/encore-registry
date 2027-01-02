All 39 claims were tested and none is blocked: 26 reproduced, 11 partially reproduced, 2 not reproduced. The clean run passed from the locked environment, `entry.py check` gives 0 errors, and the handover package is built. I looked at all 46 plots in the executed copy. Nothing was committed or pushed.

## 1. Outcomes

"Paper" gives the paper's value where there is one.

| Claim | Outcome | Key numbers |
|---|---|---|
| osf-participant-link (added by me) | reproduced | 175 of 175 rows match one participant |
| tableb1-risk-taking-no-difference | reproduced | p 0.62, 0.77, 0.14 |
| tableb1-earnings | reproduced | 7.00 and 5.90 CHF |
| figb1-earnings-by-age-group | reproduced | 6.40, 6.45, 6.50 CHF |
| figb2-bart-index-correlations | reproduced | 0.84, 0.70, 0.43, -0.73 |
| fig4a, fig4c, fig4def, figb4 | reproduced (4) | all within tolerance |
| figb5-bart-average-map | partial | accumbens t 4.15, threshold 5.18 |
| figb5-bart-parametric-map | partial | accumbens shows no increase |
| figb5-linear-exponential-no-difference | **not reproduced** (assumed) | 4 voxels, FWE p 0.018 |
| figb5-immediacy-map | reproduced | all four regions found |
| figb5-delay-no-difference | **not reproduced** (assumed) | 4 white-matter voxels, FWE p 0.021 |
| fig5-behaviour-converges-within-task | reproduced | 0.91, 0.93, 0.70 |
| fig5-average-and-parametric-similar | partial (assumed) | right pattern, values too low |
| fig5-dd-contrasts-separate | reproduced (assumed) | 12 of 16 pairs across contrasts below 0.15 |
| fig5-pumps-sporadic-dd-choice-uncorrelated | reproduced | 16 of 36 and 1 of 8 pairs |
| fig5-age-bart-activation | reproduced | -0.16, 0.17, -0.23, 0.19 |
| fig5-age-no-association | reproduced | largest r 0.13 |
| fig5-age-covariates | reproduced | -0.23, -0.45, 0.55 |
| table1-mostly-null | reproduced | 646 null (paper 624) |
| table1-significant-effects | partial | 26 positive, 96 negative (paper 58, 86) |
| table1-permutation | reproduced | p 0.044; five seeds 0.032 to 0.046 |
| fig6 insula average, parametric | partial (2) | 11 and 32 of 32 (paper 8, 24) |
| fig6 MPFC average, parametric | partial (2) | 6 and 16 (paper 22, 32) |
| fig6 MPFC linear-exponential | partial | 7 (paper 16) |
| fig6 MPFC delay | partial (assumed) | 2 (paper 32) |
| fig6 accumbens average | partial | 24 (paper 6) |
| fig6-age-exponential-pumps | reproduced | 4 of 32 (paper 4) |
| fig6 no age effect: pumps, immediate choice, immediacy, accumbens (2) | reproduced (5) | 0 significant |
| fig6-no-age-effect-thalamus | reproduced (assumed) | 0 significant, smallest p 0.051 |
| fig6-outcome-matters-more-than-covariates | reproduced | SD 0.112 against 0.008 |

- **Fragile results:** the thalamus claim, the permutation test and both failed absence claims sit close to their thresholds.
- **Source of the age-effect differences:** the paper's own table run through my code gives its counts exactly (58, 86, 624). The differences therefore come from the activation values. Mine correlate 0.46 to 0.88 with the paper's.

## 2. Dataset, assumptions and questions

**Problems in the data**
- The images are skull-stripped. SPM12's default mask would keep only 28% of nucleus accumbens.
- `pumps_demean_type` is not the demeaned `pumps` its description states.
- Nothing says which participants the paper excluded. sub-042, sub-147 and sub-148 have all images but are not in its table.
- Education, income, numeracy and working memory are missing, and no identifier links the dataset to the paper's table.
- Five participants have fewer than 80 delay discounting trials.

**Problems in the paper**
- Linear balloons paid 0.10 CHF per pump, not the 0.05 CHF it states.
- Adjusted pumps in its table are means of run means, not means over trials.
- Its proportion of immediate choices leaves out trials without a response, against its text.
- The Results and Discussion give opposite signs for age and MPFC in linear against exponential balloons.

**Assumptions**
- SPM12 is replaced by a Python pipeline with the same steps, using ANTs for normalization.
- The analysis mask is 0.2 of the global mean, with 0.8 shown as a variant.
- Where readings disagree, the deciding ones named in the claims file are used.

**Questions for the paper's authors** (in the record)
- How was the pump number demeaned?
- Were the two runs modelled as one session or two?
- Which regressors did the delay discounting model have, and how were the removed 4 against 6 week trials handled?
- Which mask and voxel size were used?
- Which atlas labels were meant, and what is the sign of the ventromedial prefrontal effect of pump number?

No questions were asked of a reader.

## 3. Protocol points

1. **Link claim.** The claims file is fixed, but outside data needs a link claim. I added only `osf-participant-link`. The other claims cannot list it in `depends_on` without being changed, so the record says so under each.
2. **Sample membership.** Claims marked `dataset` also need the paper's table to know the 175 participants. I recorded this as a deviation.
3. **Seeds for a shared step.** One normalization serves many claims, and no rule covers its seed. I derived one shared seed. Repeating the pipeline under five seeds would take over four hours, so only the permutation test has five.
4. **Substituting SPM12.** The protocol does not say when replacing software is acceptable and when a claim is `not_runnable`. I substituted it and recorded the deviation.
5. **Conflicting rules for readings.** Some criteria accept any reading, others name a deciding one. I followed each criterion. `table1-significant-effects` is partial only because other readings match the negative count.
6. **Changes after seeing results.** No rule covers fixing the pipeline late. I found sub-013 misaligned by about 1 cm after seeing outcomes and added an automatic check that affects only that participant. It moved the thalamus claim from not reproduced (p 0.050) to reproduced (p 0.051). The notebook and record both say so.
7. **Caching.** "Do not download files to disk" does not mention derived results. During development I kept derived results in the temporary directory. The entry itself streams everything.
8. **Runtime target.** Under ten minutes is not reachable for whole-dataset fMRI preprocessing.

## 4. Runtime and failures

- **Runtime:** the clean run took 52.5 minutes, of which 51 were image processing. The limit is 60.
- **Failures:** no participant failed and no cell raised an error. One pandas deprecation warning appears in the last claim's cell.
- **Fixed during development:** unseeded normalization, misaligned coregistration, and specification counts that broke when one participant had no accumbens voxels at the 0.8 mask.
- **Not proven:** the events and images fit a common clock on average, but this could not be shown for every run. In 56 of 534 runs the best shift is more than 2 s.
