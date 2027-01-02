The attempt on Shao et al. (2024) is finished: all 39 claims were tested and none is blocked. 18 are reproduced, 18 partially reproduced and 3 not reproduced. The entry is locked, its clean run passed, `tools/entry.py check` gives 0 errors, and the handover is built. Nothing is committed or pushed.

## 1. Outcomes

`A` means the outcome rests on an assumption. `S` means it changes with the random seed.

| Claim | Outcome | Key numbers (paper in brackets) |
|---|---|---|
| fig1b-gm-kw-decline-after-62 | partial | -0.82 per year after 62 (-0.82) |
| fig1b-gm-kw-no-sex-difference | **not reproduced** | significant age x sex term in 24 of 24 readings |
| fig1c-gm-att-longer-in-males | partial | +90 ms (83) |
| fig1c-gm-att-rise-after-36 | partial | 5.5 ms per year (5.55) |
| fig1d-gm-cbf-higher-in-females | partial | males -9.3 (-8.9) |
| fig1d-gm-cbf-decline-slows-after-22 | partial | -1.71, then -0.37 (-1.39, -0.39) |
| fig2a-parietal-kw-age-by-sex | partial, A | -0.31 (-0.20) |
| fig2b-temporal-kw-age-by-sex | partial, A | -0.20 (-0.22) |
| fig2c-mtl-kw-age-by-sex | partial, A | -0.15 (-0.15) |
| fig2d-hippocampus-kw-age-by-sex | partial, A | -0.19 (-0.14) |
| fig2e-phg-kw-age-by-sex | partial, A | -0.15 (-0.15) |
| fig2f-hippocampus-cbf-age-by-sex | partial, A, S | -0.10 (-0.10) |
| supp1a-other-regions-kw-no-sex-difference | partial, A, S | 8 of 9 regions; 3 to 8 over seeds |
| supp1a-regional-kw-decline-onset-varies | partial | all five slopes agree, threshold ages do not |
| supp1a-frontal-putamen-amygdala-kw-stable | partial, A, S | 2 of 3 regions |
| fig2-cbf-att-rates-similar-between-sexes | **not reproduced** | 10 of 27 models without an age x sex term |
| supp1b-regional-cbf-lower-in-males | partial | 12 of 12 with the paper's terms put in |
| supp1c-regional-att-longer-in-males | partial | 6 of 6 with the paper's terms put in |
| fig3a, fig3b, fig3c group means (3 claims) | reproduced | equal the printed means |
| fig3-att-longer-males-by-age-group | reproduced, A | 8.7, 3.7, 4.0% (8.6, 3.7, 3.9) |
| fig3-cbf-lower-males-by-age-group | reproduced | -15.0, -14.2, -19.6% (-14.8, -14.3, -19.4) |
| fig3-kw-lower-older-males | reproduced | -14.7% (-14.7) |
| fig3-kw-similar-young-middle-aged | reproduced | -0.9 and -1.2% |
| discussion-male-kw-decline-18pct | reproduced | 18.9, 16.7 or 17.8%, by reading |
| figs3-1ab-older-kw-distribution | reproduced, A | mean kw 115 in females, 98 in males |
| figs3-1c-kw-difference-not-from-att | reproduced, A | 115 rises to 125 |
| fig4a, fig4b, fig4c age effects (3 claims) | reproduced | 6 of 6 regions; 110 and 101 of 110 atlas regions |
| fig4-kw-decrease-with-cbf-att-change | partial | CBF 99.9%, ATT 39% of voxels |
| fig5a-kw-age-by-sex-regions | reproduced, A | 3 of 3 regions |
| fig5b-cbf-age-by-sex-clusters | reproduced | 3 of 3 regions |
| fig5c-att-age-by-sex-clusters | **not reproduced** | same regions, opposite sign |
| supp1f-kw-cbf-negative-8-61 | partial | 4 of 5; putamen p = 0.07 |
| supp1f-kw-cbf-none-62-92 | reproduced, A | 0 of 14 significant |
| supp1f-kw-att-negative-8-61 | reproduced, A | 3 of 3 |
| supp1f-kw-att-negative-62-92 | reproduced | 11 of 11 |

- **Partial outcomes on the regional models:** the effects match once the paper's terms and threshold ages are put in, but MARS (the spline method) does not choose those models by itself. When the paper's gray matter models are the truth, this code recovers them in at most 7 of 40 made-up data sets, so these outcomes say little against the paper.
- **Similar CBF and ATT rates:** this failure is probably caused by the test. MARS also finds false age x sex terms in 17 to 29 of 40 made-up data sets that have none.

## 2. Dataset, assumptions and questions

**Problems in the dataset (both published versions)**
- **Critical:** sub-169 to sub-186 are 18 scans of 8 persons, so there are 176 persons, not 186.
- **Major:** in 14 subjects the M0 header places the image 18 to 101 mm away from the maps.
- **Minor:**
  - Race code 0 is undefined (6 subjects).
  - kw is cut at 200 without a note (104 scans).
  - Five scans have 3.75 mm voxels.
  - The T1w images are skull-stripped without a note, and there is no `participants.tsv`.

**Main assumptions**
- The refit has no added sex main effect.
- Model size is chosen by 10-fold cross-validation, with race always in the model.
- The ATT comparison by age group was run on voxels.
- The voxel-wise mask is the voxels covered in more than half of the scans.
- The perfusion signal ratio can be recovered from the kw and ATT maps.

**Questions for the paper's authors**
- Which MARS procedure and settings were used, and was sex a main effect in the refit?
- How was race coded, and how were the code 0 participants treated?
- Which atlas labels, tissue thresholds and voxel-wise mask were used?
- Was the ANOVA run on participants or voxels? The printed p < 0.001 is not reached on participants.
- Which voxels do the distributions in Figure 3-figure supplement 1 hold, and were measured signals used in its simulation?
- Is the sign in Figure 5C reversed? The paper's own means show the male excess in ATT shrinking from 105.6 to 58.6 ms with age.

No question was asked of a reader.

## 3. Protocol points

1. **Software that cannot be installed:** it is unclear when a substitute is a deviation and when the claim is `not_runnable`. I replaced SPM12 with ANTs and SPM12's own tissue priors, and recorded a deviation.
2. **Atlas and priors:** it is unclear whether such tools make a claim `with_inputs`. I left the claims as `dataset` and listed both under `inputs`.
3. **Inputs without a version:** the AAL atlas has no DOI or commit. I pinned it by checksum.
4. **supp1b and supp1c:** the criterion lets the fixed model stand in, while the method block caps it at partial. I applied the cap.
5. **`assumed`:** it is unclear whether to set it when one reading is enough to match but others disagree. I set it where the outcome depends on the choice.
6. **Criteria that a true finding would rarely meet:** nothing asks for a check of this. I added the simulation above.
7. **Repeat scans:** "count each recording once" does not cover two scans of one person. I kept all 186, as the paper did, and showed most results with one scan per person.
8. **`measured`:** nothing says what to give when the threshold was put in by hand. I gave the age MARS chose, and left the list out for supp1a-regional-kw-decline-onset-varies.
9. **File ids:** listing 1,488 of them is impractical. I printed one subject's ids and a checksum over all.

## 4. Runtime and failures

- The clean run took 43 minutes, mostly normalization, and matched my development run exactly. I looked at all 42 plots in the executed copy.
- In early attempts some normalizations failed or were wrong. After fixes, all 186 passed the checks.
- I could not read Shao et al. (2019), which holds the kw model's equations, so I derived the model from the Methods' description.
- The repository's own tests were not run, because `pytest` is not installed here.
