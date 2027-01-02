# Wyngaarden et al. (2026) from ds004920

Tests the findings of [Wyngaarden et al. (2026)](https://doi.org/10.3758/s13415-025-01396-9) on
[OPENNEURO:ds004920](https://openneuro.org/datasets/ds004920/versions/1.1.3), snapshot 1.1.3, which holds the raw images and
questionnaires of 59 young adults, and logs of the task tested here for 57 of them.

| Claim | Outcome |
|---|---|
| Reaction times differ between the five conditions | Reproduced |
| Large Gain is faster than Neutral and Small Loss | Reproduced |
| Large Loss is faster than Neutral | Reproduced |
| No other pair of conditions differs in reaction time | Reproduced |
| The two pleasure subscales correlate at r = .55 | Partially reproduced |
| Motivation (HS>LS) does not correlate with anticipatory pleasure or reward sensitivity | Reproduced |
| Motivation (LG>N) correlates negatively with reward sensitivity | Not reproduced |
| Reward sensitivity and anticipatory pleasure interact on motivation | Reproduced |
| The slope changes sign from low to high anticipatory pleasure | Reproduced |
| Consummatory pleasure has a main effect on motivation | Not reproduced |
| Consummatory pleasure does not moderate | Reproduced |
| Ventral striatum activation differs between conditions | Reproduced |
| Activation is higher for Large Gain than for Neutral, Small Loss and Large Loss | Partially reproduced |
| Activation is lowest for Neutral | Reproduced |
| Small Gain, Small Loss and Large Loss do not differ | Reproduced |
| No interaction of the traits on activation | Reproduced |
| Very low and very high reward sensitivity go with less activation for large against small gains | Not reproduced |
| Reward sensitivity and motivation interact on DMN-striatum connectivity, HS>LS | Not reproduced |
| The same for LG>N | Not reproduced |
| The same for LL>N, with the opposite sign | Not reproduced |
| Slopes of that interaction, HS>LS | Not reproduced |
| Slopes, LG>N | Not reproduced |
| Slopes, LL>N | Not reproduced |
| The interactions hold with anticipatory pleasure controlled | Not reproduced |
| Anticipatory pleasure does not interact on connectivity | Reproduced |
| Motivation does not correlate with average reaction time | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The dataset has no processed images, and fMRIPrep and FSL cannot be installed from a Python lock file, so the images are
preprocessed and modelled here with ANTs, scipy and numpy. The network maps and the ventral striatum mask are outside inputs.

Checks made on the data: the task logs against the events files (onsets, durations, conditions), the events against the images
(shifting the task model in time), questionnaire totals against the lab's own totals, head motion and tSNR against the lab's MRIQC
values, registration by eye for four participants, the repetition of the processing for two participants, the direction of the field map correction, the hits and misses against the
events files, and a search for images stored twice. The imaging claims are repeated under four more registration seeds.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/wyngaarden-2026-01.yaml`](../../attempts/wyngaarden-2026-01.yaml).

- `reproduce_wyngaarden_2026.ipynb`: the analysis. It takes about 40 minutes on four CPUs, nearly all of it preprocessing.
- `registration_seeds_1.ipynb`, `registration_seeds_2.ipynb`: the main reading of the imaging claims under two more registration seeds
  each. They take about 50 minutes each.
- `mid_data.py`: the dataset's files, trials, questionnaire scores and reaction time measures, and the outside inputs.
- `mid_fmri.py`: preprocessing and first-level models in the ventral striatum.
- `mid_stats.py`: contrasts, repeated-measures ANOVA with Tukey's test, the reward sensitivity score, simple slopes, and the
  outcome of each imaging claim by its criterion.
