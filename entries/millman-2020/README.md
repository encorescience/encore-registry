# Millman et al. (2020) from dandiset 000039

Tests the findings of [Millman et al. (2020)](https://doi.org/10.7554/elife.55130) on
[DANDI:000039](https://dandiarchive.org/dandiset/000039/0.230223.1216), the two-photon imaging of
VIP, SST and layer 2/3 to 6 pyramidal neurons in mouse V1 during drifting gratings of eight
directions and six contrasts, and runs the paper's network model code for its Figure 5 claims.

| Claim | Outcome |
|---|---|
| The dandiset holds the 35 VISp sessions of the paper's code | Reproduced |
| Most neurons are responsive | Reproduced |
| Nearly all VIP neurons respond only at low contrast to front-to-back motion | Not reproduced |
| VIP has the greatest direction bias, pointing front-to-back | Not reproduced |
| The VIP bias is consistent across sessions | Not reproduced |
| Direction cannot be decoded from running | Reproduced |
| High contrast suppresses many VIP neurons, few others | Reproduced (assumption) |
| VIP dF/F rises at low and falls at high contrast | Reproduced |
| VIP low and SST high contrast preferring | Reproduced |
| Pyramidal contrast preference shifts with layer | Partially reproduced |
| Layer 4 holds both preferences | Reproduced |
| Layer 2/3 bias at low contrast, none deeper | Partially reproduced |
| SST weakly selective, varied preferences | Partially reproduced |
| Pyramidal neurons selective and tile directions | Partially reproduced |
| Concerted change near 20% contrast | Reproduced |
| Running raises activity | Reproduced |
| VIP running response tuned to low contrast front-to-back | Reproduced |
| Running raises SST high contrast response, broadly tuned | Partially reproduced |
| Cux2 responds more at low contrast | Reproduced |
| Rorb comparable across contrasts | Partially reproduced |
| Low contrast enhancement specific to Cux2 and VIP | Reproduced |
| Figure 4 GLM claims (four) | Blocked: too large for the run's time |
| Model VIP suppressed at high input, peaks at 0 degrees | Reproduced |
| Model VIP peak near 10 and ablation effect | Partially reproduced |
| Model PV then SST inhibition | Reproduced |
| Model ISN transition near 50 and critical weight | Partially reproduced (assumption) |
| Model gain enhancement grows with the VIP-to-SST weight | Partially reproduced |
| Model robust to the PV/SST ratio up to 0.8 | Partially reproduced (assumption) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The sessions and the list of cells imaged twice come from the paper's code (AllenInstitute/
Contrast_Analysis at 2994d41); the files do not mark re-imaged cells. The trial table's times are
frame indices described as seconds. The attempt record, with the reasons and the differences from the
paper's method, is [`attempts/millman-2020-01.yaml`](../../attempts/millman-2020-01.yaml).

Checks made in the notebook: the file list of both published versions, every file's genotype, area,
depth and identifiers against the code's session list, units and ranges of events and running speed,
trial durations and counts, a shared timestamp series for events, dF/F and running, and a clock check
(stimulus-explained event variance peaks 0 to 30 frames after the trial start in every session).

- `reproduce_millman_2020.ipynb`: the recorded-data claims (about 25 minutes).
- `ssn_millman_2020.ipynb`: the Figure 5 model claims (about 15 minutes).
- `millman.py`: loading, the responsiveness test, tuning metrics, contrast model fits and run-state
  splits, with the source of every parameter.
