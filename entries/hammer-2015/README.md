# Hammer, Tennekoon, Cooke, Gayda, Stein & Booth (2015) from OpenNeuro ds002424

Tests the findings of [Hammer et al. (2015)](https://doi.org/10.1016/j.dcn.2015.06.002) on [OpenNeuro ds002424](https://openneuro.org/datasets/ds002424/versions/1.2.0), snapshot 1.2.0. Boys with and without ADHD did a visuospatial 2-back task in the scanner, with large or small reward and with or without feedback. The notebook goes from the raw images and event files to the paper's tables and figures.

Of 55 claims, 19 are reproduced, 9 partially reproduced and 27 not reproduced.

| Claim | Outcome |
|---|---|
| table1-adhd-symptoms | Partially reproduced |
| table1-iq-lower-in-adhd | Partially reproduced (assumption) |
| table1-age-matched | Partially reproduced |
| table1-no-head-movement-difference | Reproduced (assumption) |
| head-displacement-below-voxel | Reproduced |
| fixation-near-ceiling | Reproduced |
| table2-aprime-means | Not reproduced (assumption) |
| aprime-three-way-interaction | Not reproduced |
| aprime-group-by-feedback | Not reproduced |
| aprime-reward-main-effect | Reproduced (assumption) |
| aprime-group-main-effect | Reproduced |
| fig2a-adhd-best-with-large-reward-feedback | Not reproduced |
| fig2a-adhd-single-factor-no-gain | Reproduced |
| fig2a-nc-best-with-large-reward-no-feedback | Not reproduced (assumption) |
| fig2a-nc-above-adhd-three-conditions | Partially reproduced (assumption) |
| fig2a-large-reward-feedback-near-significant | Reproduced (assumption) |
| table2-hit-rate-means | Not reproduced (assumption) |
| hit-rate-three-way-interaction | Not reproduced (assumption) |
| hit-rate-group-by-feedback | Not reproduced |
| hit-rate-group-main-effect | Reproduced |
| fig2b-group-differences-except-large-reward-feedback | Partially reproduced (assumption) |
| fig2b-adhd-highest-with-large-reward-feedback | Partially reproduced |
| fig2b-nc-no-condition-differences | Reproduced |
| hit-rate-nc-above-chance | Reproduced (assumption) |
| hit-rate-adhd-above-chance-only-large-reward-feedback | Not reproduced |
| table3-symptoms-predict-accuracy | Not reproduced (assumption) |
| table3-iq-does-not-predict-accuracy | Reproduced (assumption) |
| reaction-time-no-differences | Reproduced (assumption) |
| table4-activated-network-nc | Partially reproduced (assumption) |
| table4-deactivated-network-nc | Partially reproduced (assumption) |
| fig3ab-nc-broader-task-response | Reproduced |
| fig3b-adhd-greater-posterior-deactivation | Not reproduced |
| table5-mfg-group-by-feedback | Not reproduced |
| table5-meofc-group-reward-feedback | Not reproduced |
| table5-right-insula-three-way | Not reproduced |
| table5-other-frontal-no-effects | Not reproduced (assumption) |
| fig3c-mfg-group-difference-without-feedback | Reproduced (assumption) |
| fig3c-meofc-group-difference-small-reward-feedback | Not reproduced |
| fig3c-right-insula-group-difference-large-reward-no-feedback | Not reproduced |
| fig3c-six-frontal-group-differences | Not reproduced (assumption) |
| rena-three-way-interaction | Not reproduced (assumption) |
| rena-group-by-feedback | Not reproduced |
| rena-group-by-reward | Not reproduced |
| rena-group-main-effect | Reproduced |
| fig4a-adhd-highest-with-large-reward-feedback | Not reproduced (assumption) |
| fig4a-nc-no-condition-differences | Reproduced (assumption) |
| fig4a-group-differences-except-large-reward-feedback | Partially reproduced (assumption) |
| fig4b-no-within-group-correlation | Reproduced |
| all-trials-qualitatively-similar | Reproduced |
| fig5a-right-spl-group-difference | Not reproduced |
| fig5c-left-temporal-group-difference | Not reproduced (assumption) |
| fig5-no-group-difference-large-reward-feedback | Reproduced (assumption) |
| fig5-group-differences-other-conditions | Not reproduced (assumption) |
| fig5-prefrontal-differences-restricted | Not reproduced (assumption) |
| fig5e-parietal-temporal-patterns | Not reproduced (assumption) |

"(assumption)" marks an outcome that rests on a choice the paper leaves open. A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

## Differences from the paper

- **Sample.** The 34 boys cannot be identified. The main sample is every boy who meets the paper's criteria (19 ADHD, 20 NC). Several outcomes change in the wider sample or in the 17 and 17 boys closest to Table 1.
- **Software.** SPM8, ArtRepair and SPSS are replaced by Python code after SPM8's algorithms, and by ANTs for coregistration and normalisation.
- **1-back.** Every scan also has a 1-back block, which the paper does not mention. It is modelled as a condition of its own.
- **Open readings.** Event duration, fixation trials, movement regressors, the group models, the mask's use and the outlier rule are not fixed by the paper. The literal reading is the main one and each alternative is shown. The group model matters most for Figure 5. With two-sample tests no group difference passes. With one Group by Reward by Feedback model a left temporal cluster passes at p[FWE] = 0.024, and two of the three conditions the paper names show a group difference.
- **Regions.** The regions of Tables 4 and 5 are this attempt's own clusters near the printed peaks, so they are not the paper's exact voxels.
- **Registration.** The registration tool samples at random. The whole analysis was run under one seed, and its results near a threshold can move with another. Four outcomes, marked in the attempt record as seed sensitive, came out differently in an earlier run without a controlled seed.

## About the dataset

- Nothing marks the 34 boys of this paper among the 79 subjects.
- The K-SADS-PL table of session 1 cannot be fetched from its listed address (HTTP 500), and one byte in it is not valid UTF-8. The same git object was read from the dataset's GitHub mirror.
- Scans hold 139 volumes, where the paper reports 145. The sidecar says that six were discarded, which accounts for the difference.
- The events sidecar describes position BL as bottom right and BR as bottom left.
- `ADHD_diagnosis` is an earlier diagnosis reported by the parent, not the study's group. Two boys with 0 there are ADHD combined type in the clinician's summary.

## Checks made

- 2-back targets match the letter positions two trials back in every scan.
- No image is deposited twice (checksums).
- Event onsets fit the images best at a shift of 0 s, tested in four scans.
- Response times, trial counts and volumes per scan agree with the sidecars.
- One seed gives the same registration each time. Five seeds place the brain voxels of two boys a median of 0.3 to 1.0 mm apart.

## Files

- `reproduce_hammer_2015.ipynb`: the analysis, about 30 minutes, most of it preprocessing 45 boys.
- `hammer.py`: reading the dataset, behavioural measures, ANOVA, preprocessing and first-level models.
- `spmstats.py`: group maps, random field theory p-values, atlas masks, regions and the rescaled network activity.

The attempt record is [`attempts/hammer-2015-01.yaml`](../../attempts/hammer-2015-01.yaml).
