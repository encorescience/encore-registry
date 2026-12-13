# Kanitscheider, Coen-Cagli, Kohn & Pouget (2015) from CRCNS infe-1

Tests the findings of [Kanitscheider et al. (2015)](https://doi.org/10.1371/journal.pcbi.1004218), "Measuring
Fisher Information Accurately in Correlated Neural Populations", on
[CRCNS infe-1](https://doi.org/10.6080/K0PK0D3B). The data set holds the spike counts of 51 macaque V1 units to
gratings at three orientations, with and without pixel noise (900 trials each), the synthetic responses of the
paper's model (50 neurons, 100,000 trials per orientation, with the ground-truth information) and the authors'
MATLAB code. It is read in place from the public S3 bucket `crcnsarchive`; CRCNS does not version data sets, so the
MD5 sums of the files read are given in the notebooks.

| Claim | Outcome |
|---|---|
| Fig 6: decoder gap of 18% at 900 trials (7 deg, no noise) | Reproduced (rests on the decoder's small random start) |
| Fig 6: bias-corrected estimate within 10% with 100 trials | Reproduced (seed sensitive) |
| Fig 6: asymptote between the decoder's bounds | Reproduced |
| Fig 6: decoder gap 9% to 95% in all conditions | Reproduced |
| Fig 6: bias-corrected estimate within 10% with 50 to 150 trials | Reproduced |
| Fig 6: firing rates 0.7, 0.7, 2.2, 2.1 | Reproduced |
| Fig 6: percent correct 77, 61, 92, 70% | Reproduced |
| S4 Fig: lower MSE than the decoder in most conditions | Reproduced |
| S5 Fig: I_shuffle and I_diag on V1 as in the simulations | Reproduced (rests on assumptions) |
| Fig 1B: decoder needs 25 times as many trials as neurons for 90% | Partially reproduced (21.3; rests on the decoder's start scale) |
| Fig 1C: naive estimate overestimates | Reproduced |
| Fig 1D: bias-corrected estimate unbiased | Reproduced |
| Fig 2A: relative errors 11% and 24% at 250 trials | Not reproduced (BC 12.14%) |
| Fig 2A: direct estimator better for T > N | Reproduced |
| Fig 4: I_shuffle | Reproduced |
| Fig 5: I_diag | Reproduced (seed sensitive) |
| Fig 7A-B: low counts in the model | Partially reproduced (only the g = 30 count) |
| S7 Fig: other decoders | Reproduced |
| Fig 7C (three claims): shorter count windows | Blocked: data missing |
| Fig 2B-D, Fig 3, S1, S2, S3, S6 Figs: other simulations | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The deposited V1 counts have 51 units where the paper reports 52, only one count window (no spike times), and more
silent trials than the paper states. The decoder starts from small random weights, as the paper's Methods say;
the deposited code starts from zero, and the scale of the start is an assumption (the zero start and a large start
are shown for every claim that uses the decoder). Only one of the paper's simulations is deposited. The attempt record, with the
reasons and the differences from the paper's method, is
[`attempts/kanitscheider-2015-01.yaml`](../../attempts/kanitscheider-2015-01.yaml).

Checks made on the data: the bucket listing and checksums; every variable's shape, type and range; counts of
units, trials and conditions; the orientation values against the paper's offsets; duplicate conditions, units and
trials; that the counts carry the stimulus labels (information with the labels against labels shuffled); the
model data's count, neurons and ground truths against moments of all its trials. The lines of the deposited MATLAB code that the
ports follow are printed in `v1_data.ipynb`.

- `v1_data.ipynb`: the V1 claims (Fig 6, S4, S5, Fig 7C). About 25 minutes.
- `model_data.ipynb`: the claims on the deposited simulation (Figs 1, 2A, 4, 5, 7A). About 30 minutes.
- `other_decoders.ipynb`: S7 Fig, variational Bayes and ridge decoders against early stopping. About 22 minutes.
- `fisherinfo.py`: loading the files, and Python ports of the authors' estimators and decoders (Eqs 2, 6, 29,
  early stopping, variational Bayes, ridge LOOCV), each with where its details come from. Other notebooks on this
  data set can import it.
