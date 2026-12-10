# Dard et al. (2022) from dandiset 000219

Tests the findings of [Dard et al. (2022)](https://doi.org/10.7554/elife.78116) that can be
tested on [DANDI:000219](https://dandiarchive.org/dandiset/000219/0.260826.1155), which holds
the 62 two-photon imaging sessions of CA1 in 35 mouse pups (P5 to P12): binary activity rasters,
cell types, raw fluorescence traces and annotated movements. The electrophysiology, histology
and the LIF model of the paper are not testable here.

| Claim | Outcome |
|---|---|
| The dandiset holds the 62 sessions and 33,412 cells of Supplementary file 1 | Reproduced |
| The fraction of transients in SCEs falls linearly with age (55% to 33%) | Reproduced |
| Transient frequency has a local minimum near P10 | Reproduced |
| No effect of age on the number of cells per field (KW = 11.45) | Reproduced |
| Activity is stable over the recording (0.08 transients/min) | Partially reproduced |
| P5-6 pups spend 74% of their time in active sleep | Reproduced |
| eSW rate, theta peak and bilateral eSW synchrony (three claims) | Blocked: data missing |
| Ipsilateral and contralateral limb movements both raise CA1 activity | Blocked: metadata insufficient |
| Movements raise activity before P9 and lower it after (Figure 2A) | Reproduced (assumption) |
| Post-movement activity per age (Figure 2B) | Reproduced |
| Proportion of inhibiting movements follows a sigmoid (V50 9.0) | Partially reproduced |
| Fraction of immobility-associated cells follows a sigmoid | Partially reproduced |
| DF/F rises after movement before P9 and falls after | Not reproduced (assumption) |
| Twitches and complex movements do not differ | Not reproduced (assumption) |
| Movements in REM sleep and wake both raise activity in a P5 pup | Reproduced |
| P5-8: pyramidal cells and interneurons both activated | Reproduced |
| P10-12: pyramidal cells inhibited, interneurons activated | Reproduced |
| Labelled and inferred interneurons both activated (DF/F) | Reproduced |
| Rabies tracing, Syt2 histology, axons before P9 (three claims) | Blocked: data missing |
| GABAergic axons in the pyramidal layer active after movement at P9-10 | Reproduced |
| The interneuron-pyramidal correlogram drops at positive lags at P9-12 | Partially reproduced |
| Movement durations are log-normal | Reproduced |
| Rate and LIF models (two claims) | Blocked: not runnable |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: the session table against the files (ages, cell counts), the frame
rates, frame counts and pauses of each file, the raster values, the cell types, the frame
timestamps against the frame triggers, the behavioural labels and their start and stop pairs,
recordings deposited twice (none), and the clock of the behaviour against the imaging (movement
onsets with true and shifted times).

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/dard-2022-02.yaml`](../../attempts/dard-2022-02.yaml).

- `reproduce_dard_2022.ipynb`: the data checks and the claims on the activity rasters; about ten
  minutes.
- `reproduce_dard_2022_dff.ipynb`: the DF/F claims and the rate model; about 25 minutes, most of
  it the DF/F surrogates.
- `dard.py`: loading, the session tables of Supplementary files 1 and 2, and the measures of the
  paper's code (CICADA and somatic-inhibition), with where each parameter comes from.
