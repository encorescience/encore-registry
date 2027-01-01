# Hammer, Tennekoon, Cooke, Gayda, Stein & Booth (2015) from OpenNeuro ds002424

Tests the findings of [Hammer et al. (2015)](https://doi.org/10.1016/j.dcn.2015.06.002) on [OpenNeuro ds002424](https://openneuro.org/datasets/ds002424/versions/1.2.0), snapshot 1.2.0. Boys with and without ADHD did a visuospatial 2-back task in the scanner, with large or small reward and with or without feedback. The notebooks go from the raw images and event files to the paper's tables and figures.

Of 55 claims, 19 are reproduced, 10 partially reproduced and 26 not reproduced.

| Claim | Outcome |
|---|---|
| table1-adhd-symptoms | Partially reproduced (assumption) |
| table1-iq-lower-in-adhd | Partially reproduced (assumption) |
| table1-age-matched | Partially reproduced (assumption) |
| table1-no-head-movement-difference | Reproduced (assumption) |
| head-displacement-below-voxel | Reproduced |
| fixation-near-ceiling | Reproduced |
| table2-aprime-means | Not reproduced (assumption) |
| aprime-three-way-interaction | Not reproduced (assumption) |
| aprime-group-by-feedback | Not reproduced |
| aprime-reward-main-effect | Reproduced (assumption) |
| aprime-group-main-effect | Reproduced |
| fig2a-adhd-best-with-large-reward-feedback | Not reproduced (assumption) |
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
| fig2b-nc-no-condition-differences | Reproduced (assumption) |
| hit-rate-nc-above-chance | Reproduced (assumption) |
| hit-rate-adhd-above-chance-only-large-reward-feedback | Not reproduced |
| table3-symptoms-predict-accuracy | Not reproduced (assumption) |
| table3-iq-does-not-predict-accuracy | Reproduced (assumption) |
| reaction-time-no-differences | Reproduced (assumption) |
| table4-activated-network-nc | Partially reproduced (assumption, seed sensitive) |
| table4-deactivated-network-nc | Partially reproduced (assumption, seed sensitive) |
| fig3ab-nc-broader-task-response | Reproduced |
| fig3b-adhd-greater-posterior-deactivation | Not reproduced |
| table5-mfg-group-by-feedback | Not reproduced (seed sensitive) |
| table5-meofc-group-reward-feedback | Not reproduced (assumption) |
| table5-right-insula-three-way | Not reproduced |
| table5-other-frontal-no-effects | Not reproduced (assumption) |
| fig3c-mfg-group-difference-without-feedback | Reproduced (assumption, seed sensitive) |
| fig3c-meofc-group-difference-small-reward-feedback | Not reproduced |
| fig3c-right-insula-group-difference-large-reward-no-feedback | Not reproduced |
| fig3c-six-frontal-group-differences | Not reproduced (assumption, seed sensitive) |
| rena-three-way-interaction | Not reproduced (seed sensitive) |
| rena-group-by-feedback | Not reproduced (assumption) |
| rena-group-by-reward | Not reproduced |
| rena-group-main-effect | Reproduced |
| fig4a-adhd-highest-with-large-reward-feedback | Not reproduced (assumption, seed sensitive) |
| fig4a-nc-no-condition-differences | Reproduced (assumption) |
| fig4a-group-differences-except-large-reward-feedback | Partially reproduced (assumption, seed sensitive) |
| fig4b-no-within-group-correlation | Reproduced |
| all-trials-qualitatively-similar | Reproduced (seed sensitive) |
| fig5a-right-spl-group-difference | Not reproduced |
| fig5c-left-temporal-group-difference | Not reproduced (assumption) |
| fig5-no-group-difference-large-reward-feedback | Reproduced (assumption, seed sensitive) |
| fig5-group-differences-other-conditions | Partially reproduced (assumption, seed sensitive) |
| fig5-prefrontal-differences-restricted | Not reproduced (assumption) |
| fig5e-parietal-temporal-patterns | Not reproduced |

"(assumption)" marks an outcome that rests on a choice the paper leaves open, and "(seed sensitive)" one that is not the same under five seeds of the registration tool. Two of the reproduced outcomes are weaker than the word suggests. `aprime-reward-main-effect` has p = 0.047 and fails in the wide sample and in the boys closest to Table 1. `fig3c-mfg-group-difference-without-feedback` holds under two of five registration seeds and changes in 5 of 10 variants. A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

## Differences from the paper

- **Sample.** The 34 boys cannot be identified. The main sample is every boy who meets the participant criteria that the paper states (20 ADHD, 20 NC). That is narrower than the list in reading (b) of O1 in the claims file, which is the wide sample (23 and 22). No boy is left out for movement, as the paper states no such exclusion. Many outcomes change with the sample. In the wide sample the three-way interactions on accuracy (p = 0.082, a trend as in the paper) and on hit-rate (p = 0.020) reproduce, and the Reward effect on accuracy does not. **The ADHD group of the main sample does not fit Table 1.** No 17 of its 20 boys with ADHD have all four means within one standard error of Table 1, while 5058 sets of 17 from the wide sample do. The K-SADS-PL score alone rules them out, as even the 17 lowest scores average 15.0 and the paper prints 14.4. So the paper's boys are probably not all in the main sample, if they were scored as here. This bears most on the two three-way interactions in behaviour and on the Reward effect on accuracy. Of 17-boy sets within one standard error of Table 1, 45 to 48% show the accuracy trend (p < 0.10), 68 to 69% the hit-rate interaction and 3.5 to 4.0% the Reward effect (p < 0.05).
- **Software.** SPM8, ArtRepair and SPSS are replaced by Python code after SPM8's algorithms, and by ANTs for coregistration and normalisation. No result was compared with SPM8 itself.
- **1-back.** Every scan also has a 1-back block, which the paper does not mention. It is assumed to be a condition of its own in the model. Left unmodelled, a group difference appears in all four conditions of Figure 5.
- **Open readings.** Event duration, fixation trials, movement regressors, the group models, the mask's use and the outlier rule are not fixed by the paper. The literal reading is the main one and each alternative is shown. The group model matters for Figure 5. With two-sample tests one of the three conditions that the paper names has a group difference. With one Group by Reward by Feedback model two have one, among them a left temporal cluster at p[FWE] = 0.0002.
- **Regions.** The regions of Tables 4 and 5 are this attempt's own clusters near the printed peaks, so they are not the paper's exact voxels. MeFG, l-AntI and r-AntOFC have no such cluster and are grown around the printed peak. Parts of the r-IOC, l-Angular and r-AntOFC neighbourhoods lie outside the search volume, which needs both the grey matter mask and every boy's first-level mask.
- **Outliers.** The rule for the rescaled activity, read literally, replaces values in 13 boys. The paper reports one.
- **Reference image.** Movement is measured from the 24th image of the file. Six volumes were discarded before it, so the paper's 24th image may be the file's 18th. Only the count of large movements was compared between the two.
- **Registration.** The registration tool samples at random. Eleven imaging outcomes differ under at least one of four other seeds, and six of these differ only under a seed that placed two boys' brains wrongly (`registration_seeds.ipynb`).

## About the dataset

- Nothing marks the 34 boys of this paper among the 79 subjects.
- The K-SADS-PL table of session 1 cannot be fetched from its listed address (HTTP 500), and one byte in it is not valid UTF-8. The same git object was read from the dataset's GitHub mirror.
- Scans hold 139 volumes, where the paper reports 145. The sidecar says that six were discarded, which accounts for the difference.
- The events sidecar describes position BL as bottom right and BR as bottom left.
- `ADHD_diagnosis` is an earlier diagnosis reported by the parent or guardian (`participants.json`), not the study's group. Two boys with 0 there are ADHD combined type in the clinician's summary.

## Checks made

- 2-back targets match the letter positions two trials back in every scan.
- No image is deposited twice (checksums).
- Event onsets fit the images best at a shift of -1 to 0 s, on average over all 180 scans.
- Trial counts agree with the sidecar (48 1-back, 48 2-back and 24 fixation trials). One 1-back and two 2-back letters open a block and are not scored, which leaves 47 and 46. The 139 volumes agree with the six that the sidecar says were discarded from the paper's 145.
- No response time is negative or longer than its trial. The sidecar gives no range to compare them with.
- The template's brain outline was drawn on every boy's normalised images and fits by eye.
- The imaging claims were judged again under four more registration seeds.

## Files

- `reproduce_hammer_2015.ipynb`: the analysis, 21 to 31 minutes in the runs so far, depending on the machine, most of it preprocessing 45 boys.
- `registration_seeds.ipynb`: the imaging claims under four more registration seeds, 39 to 58 minutes in the runs so far.
- `hammer.py`: reading the dataset, behavioural measures, ANOVA, preprocessing and first-level models.
- `spmstats.py`: group maps, random field theory p-values, atlas masks, regions and the rescaled network activity.
- `judge.py`: the criteria of the claims file as code.

The attempt record is [`attempts/hammer-2015-01.yaml`](../../attempts/hammer-2015-01.yaml).
