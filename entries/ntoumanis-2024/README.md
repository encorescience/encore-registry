# Ntoumanis et al. (2024) from OpenNeuro ds005518

Tests the findings of [Ntoumanis et al. (2024)](https://doi.org/10.1073/pnas.2401317121) on [OPENNEURO:ds005518](https://openneuro.org/datasets/ds005518/versions/1.0.1), version 1.0.1: raw fMRI of 50 participants who heard a healthy eating call between two blocks of bidding.

| Claim | Outcome |
|---|---|
| repository-participants-link | Reproduced |
| fig1-condition-effect | Reproduced |
| fig1-sugarfree-above-containing | Reproduced |
| fig1-sugarfree-above-nonedible | Reproduced |
| fig1-containing-nonedible-same | Reproduced |
| tables1-effect-survives-rtm | Reproduced |
| table1-sugarfree-tasty-nonsweet | Reproduced |
| table1-sugarcontaining-no-moderation | Reproduced |
| tables2-no-trait-moderation | Reproduced |
| median-split-groups | Not reproduced |
| fig2-auditory-isc-highest | Not reproduced |
| fig2-higher-order-isc | Not reproduced |
| tables3-significant-rois | Partially reproduced |
| fig3-unpersuaded-more-synchronized | Not reproduced |
| fig3-none-higher-in-persuaded | Reproduced |
| figs1-isc-negative-correlation | Not reproduced |
| figs1-acc-rol-not-significant | Not reproduced |
| fig4-anna-karenina | Partially reproduced |
| spatial-isc-no-group-difference | Reproduced |
| figs2-dynamic-spatial-isc-isolated | Reproduced |
| figs5-alignment-improves-spatial-isc | Not reproduced |
| fig5-unpersuaded-stronger-isfc | Reproduced |
| isfc-vmpfc-no-group-difference | Not reproduced |
| table2-groups-matched | Reproduced |
| bmi-isc-no-correlation | Reproduced |
| figs4a-head-motion-low | Reproduced |
| tsnr-level | Not reproduced |
| figs4c-tsnr-dorsal-ventral | Reproduced |
| figs3-no-group-effect-food-images | Blocked: data missing |
| glm-condition-roi-interaction | Blocked: data missing |
| glm-sog-habituation | Blocked: data missing |
| glm-wtp-correlates-vmpfc | Blocked: data missing |
| glm-wtp-nacc-none | Blocked: data missing |
| glm-dwtp-no-correlation | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Preprocessing was written again in Python in place of fMRIPrep 22.0.2, which needs a container and hours per participant. Realignment is a least squares fit in place of mcflirt, smoothing is Gaussian in place of SUSAN, the normalisation is ANTs SyN at a lower resolution, and ICA-AROMA is a re-implementation. It flags a mean of 164 of 200 components as noise where the paper's run flagged 159; the variant with the paper's own components is shown. Agreement in number is not agreement in content: 0.64 of the variance of the components found here lies in the space of the paper's. The first version damped fast signals in its slice timing and found far fewer components; the first verification round in the attempt record lists the outcomes that changed with the correction.

The dataset has no bids, ratings or questionnaires. They come from the paper's repository at commit c7b0b80, and the link claim checks that its participants are the dataset's. The six claims on responses to product images are blocked, because the trial onsets are in no public file.

Checks made on the data: the two versions hold the same images and events; age, sex and group agree with the repository for all 50 participants; the motion of each scan matches the repository's confounds of the same number; the temporal cortex of the participants is aligned by the stored narrative onsets on average, though not shown for each participant; the paper's code and the auditory response suggest, and do not prove, that the stored onsets are about one TR late.

Two outcomes rest on a choice. With a window of 204 volumes in place of 207, figs1-isc-negative-correlation would be partially reproduced, and with the paper's own noise components tables3-significant-rois would be not reproduced. The absence of a group difference in spatial ISC is weak evidence, as the spatial ISC after alignment is close to zero.

- `reproduce_ntoumanis_2024.ipynb`: the analysis. Most of its time, about 35 to 45 minutes, goes into streaming (29 GB) and preprocessing the 50 runs, with four processes of about 3 GB each.
- `narrative.py`: reading a run as a stream and preprocessing it in memory.
- `stats.py`: intersubject correlation, connectivity, representational similarity and the shared response model.

The attempt record is [`attempts/ntoumanis-2024-01.yaml`](../../attempts/ntoumanis-2024-01.yaml).
