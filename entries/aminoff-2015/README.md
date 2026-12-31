# Aminoff & Tarr (2015) from OpenNeuro ds000149

Tests the fMRI findings of [Aminoff & Tarr (2015)](https://doi.org/10.1371/journal.pone.0128840) on
[OpenNeuro ds000149](https://openneuro.org/datasets/ds000149/versions/1.0.0), snapshot 1.0.0. It holds two of the six
experimental runs, a scene localizer and a T1 image of the 15 participants. Runs 3 to 6 and the tests of learning are not in it.

| Claim | Outcome |
|---|---|
| behav-association-learning | blocked: data missing |
| fig2a-overlap-scene-regions | not reproduced |
| fig2a-overlap-other-regions | not reproduced |
| scenes-more-extensive | reproduced |
| spid-unique-regions | not reproduced |
| fig2b-association-main-effect | reproduced, on an assumption |
| fig2b-sp-above-na | partially reproduced, on an assumption |
| fig2b-spid-above-na | reproduced, on an assumption |
| fig2b-id-not-above-na | not reproduced, on an assumption |
| fig2b-no-roi-prefers-na | reproduced, on an assumption |
| rsc-learning-correlation | blocked: data missing |
| opa-learning-negative-correlation | blocked: data missing |
| rh-ppa-learning-one-participant | blocked: data missing |
| group-effect-rsc-opa | blocked: data missing |
| fig2b-above-chance-group | blocked: data missing |
| pattern-association-scene-correlation | reproduced, on an assumption |
| pattern-scenes-over-objects | partially reproduced, on an assumption |
| lh-ppa-average-gradient | not reproduced, on an assumption |
| rh-ppa-average-no-gradient | reproduced, on an assumption |
| fig3a-lh-pattern-gradient | not reproduced, on an assumption, seed sensitive |
| s1fig-rh-pattern-no-interaction | reproduced, on an assumption |
| s1fig-rh-spatial-gradient | partially reproduced, on an assumption |
| fig3b-cumulative-extent | reproduced, on an assumption, seed sensitive |
| fig3a-gradient-within-halves | reproduced, on an assumption, seed sensitive |
| gradient-individual-participants | not reproduced, on an assumption, seed sensitive |
| ppa-subregion-voxel-counts | not reproduced, on an assumption |
| tables2-missed-trials-runs-1-2 | partially reproduced |
| tables3-movement-runs | partially reproduced |
| figs2-adaptation-decrease | blocked: data missing |
| figs2-adaptation-lh-opa | blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

"On an assumption" means that the outcome rests on a rule for the regions or subregions that the paper does not give. "Seed
sensitive" means that another seed of the image registration gives another outcome.

After the first verification the sections of the PPA were limited to voxels that are significant in the localizer, as the paper
describes. Two outcomes changed: `fig3a-lh-pattern-gradient` (from partially to not reproduced) and `gradient-individual-participants`
(from reproduced to not reproduced). The new rule was adopted when the results of the earlier one were already known.

Checks of the data: participants, blocks and conditions match the paper; no functional file is deposited twice; the images follow the
events in visual cortex in all 30 experimental runs; the T1 images match the template after registration.

- `reproduce_aminoff_2015.ipynb`: the analysis, about 20 minutes with four processes, most of it reading and modelling the images.
- `scenes.py`: reading the files, realignment, the models, registration, regions and tests. Other notebooks on this dataset can
  import it.

The attempt record is [`attempts/aminoff-2015-01.yaml`](../../attempts/aminoff-2015-01.yaml).
