# Hartoyo, Cadusch, Liley & Hicks (2020) from PhysioNet eegmmidb

Tests the findings of [Hartoyo et al. (2020)](https://doi.org/10.1371/journal.pcbi.1007662) on
[PhysioNet eegmmidb 1.0.0](https://physionet.org/content/eegmmidb/1.0.0/): the eyes-closed and eyes-open EEG spectra of 82
subjects, the refit of the paper's neural population model to each pair, and how the fitted parameters change with alpha
blocking.

| Claim | Outcome |
|---|---|
| link-spectra | Reproduced |
| fig1-djs-values | Reproduced |
| fig1-degrees-of-blocking | Reproduced |
| figa-variability | Reproduced |
| djs-tracks-alpha-blocking | Reproduced |
| fig2-good-fits | Not reproduced (seed sensitive) |
| fig3-pei-distributions | Not reproduced (seed sensitive) |
| fig3-other-distributions | Not reproduced (seed sensitive) |
| fig4-pei-slope | Partially reproduced |
| fig4-no-response | Not reproduced |
| fig4-pee-weak-trend | Partially reproduced |
| fig4-pei-dominant | Not reproduced |
| figb-unregularized | Reproduced |
| figb-slopes | Partially reproduced |
| figc-manhattan-distance | Partially reproduced |
| figd-optimal-lambda | Reproduced |
| fig5-pei-most-sensitive | Not reproduced (seed sensitive) |
| fig5-pee-reversed | Not reproduced (seed sensitive) |
| fig5-gamma-frequency | Reproduced (seed sensitive) |
| gamma-i-identifiable-eyes-open | Partially reproduced (assumption) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

The spectra computed from the dataset equal those the authors deposited, to rounding error. The regularized fits give a slope of
the p_ei response on alpha blocking of 0.10, and 0.23 to 0.26 with the penalty of the authors' code, against 0.58 in the paper. The
authors' deposited fits give 0.58 by the same calculation.

The outcomes marked seed sensitive rest on one best fit (Fig 5), or on the best fits (Fig 2) or the 100 kept fits (Fig 3) of five subjects,
and change between seeds even with the paper's 1000 fits. For `fig5-pei-most-sensitive` the own seed is the only one of five that does not
reproduce the paper; one of the other four, +1000, reproduces it with its second-lowest-cost fit, as the lowest-cost one has no stable fixed point
after a perturbation and is skipped. With the penalty of the authors' code, half of the one Eq 12 states, six outcomes change, and a seventh,
`fig4-no-response`, changes in one of two draws of 100 fits per subject. The summary of the main notebook lists them.

`gamma-i-identifiable-eyes-open` rests on the assumption that the swarm of the earlier study (ref 33) was used. With the swarm of the 2020 code
the criterion as written would be met, by a margin judged too small to support the claim.

Checks made on the data: SHA-256 of every file, sampling rate against the 60 Hz mains line, units and channel counts, run length,
annotations, the order of the eyes-open and eyes-closed runs, and recordings deposited twice. The engine that computes the model
is checked against a plain port of the authors' code.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/hartoyo-2020-01.yaml`](../../attempts/hartoyo-2020-01.yaml).

- `reproduce_hartoyo_2020.ipynb`: the data checks, the claims on the spectra and on the parameter responses of the 82 subjects, and the
  summary of all claims. About 40 to 50 minutes on 4 CPUs, depending on the machine, nearly all of it model fits.
- `best_fits_five_subjects.ipynb`: the claims on the five example subjects (Figs 2, 3 and 5) and on gamma_i in the eyes-open data. About
  25 to 30 minutes.
- `choice_of_lambda.ipynb`: the choice of the regularization parameter, with 100 and 1000 seeds. About 40 to 55 minutes.
- `alphafit.py`: loading the baseline runs, spectra, D_JS, the model and its fits, responses and slopes. Other notebooks can import
  it.
