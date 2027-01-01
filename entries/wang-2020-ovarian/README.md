# Wang et al. (2020) from OpenNeuro ds003114

Tests the findings of [Wang et al. (2020)](https://doi.org/10.1371/journal.pone.0237032) on
[OPENNEURO:ds003114](https://openneuro.org/datasets/ds003114/versions/1.0.1), snapshot 1.0.1: hormone levels, BIS/BAS scores, T1 images
and resting-state fMRI of 49 women.

| Claim | Outcome |
|---|---|
| demographics-age-no-difference | Reproduced |
| fig1-prog-higher-in-lp | Reproduced |
| fig1-e2-similar | Reproduced |
| tab3-e2-prog-correlated | Reproduced |
| panas-no-difference | Blocked: data missing |
| tab2-bisbas-no-group-difference | Reproduced |
| tab3-subscale-intercorrelations | Reproduced |
| tab3-prog-bas-drive-trend | Reproduced |
| tab3-no-other-hormone-correlations | Reproduced |
| fig2-prog-moderates-e2-bis | Reproduced |
| fig2-conditional-e2-bis-tendencies | Reproduced |
| no-other-bisbas-moderation | Reproduced |
| rsfc-no-group-difference | Reproduced, on an assumption |
| tab4-prog-rsn-parietal-positive | Not reproduced, on an assumption |
| tab4-e2-vta-ifg-negative | Reproduced, on an assumption |
| tab4-e2-rsn-negative | Partially reproduced, on assumptions |
| tab4-opposite-hormone-parietal | Not reproduced, on an assumption |
| tab5-bas-drive-vta-reward | Not reproduced |
| tab5-bas-reward-rsn-negative | Not reproduced |
| tab5-bis-rsn-dlpfc-positive | Not reproduced |
| tab5-bis-rsn-thalamus-putamen | Not reproduced |
| bas-vta-bis-sn-dissociation | Not reproduced |
| fig3-prog-vta-ofc-negative | Not reproduced, on an assumption |
| fig4-prog-moderates-e2-sn-dlpfc | Not reproduced |
| fig4-conditional-e2-sn-dlpfc | Not reproduced, on an assumption |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Two problems in the images bear on the results. sub-223 and sub-232 hold the same recording, and in sub-117, sub-121 and sub-238 part of the
front of the brain is missing, most likely removed with the face. The deciding analyses of the images leave out the first two, and the other three where a claim needs the part they lack
(47 or 44 women); the notebook shows every sample. One outcome, tab4-e2-rsn-negative, depends on this choice.

Checks made: group sizes, ages and score ranges against the paper; image dimensions, TR and run length; motion against the paper's limits; identical
recordings; voxels without signal; alignment of every normalised image and the place of the seeds in it; what the EPI normalisation does to the cut runs (it stretches them, so those readings carry no weight); the cluster-level correction against a permutation test; whether the effects of
estradiol are specific or general; and the effect of the registrations' random seed in one participant.

- `reproduce_wang_2020_ovarian.ipynb`: the analysis, about 64 minutes on 4 CPUs, 58 of them preprocessing.
- `midbrain_fc.py`: reading the snapshot, preprocessing, the three normalisations and seed connectivity.
- `group_stats.py`: the behavioural tests, voxelwise regression and cluster inference after SPM.

The attempt record is [`attempts/wang-2020-ovarian-01.yaml`](../../attempts/wang-2020-ovarian-01.yaml).
