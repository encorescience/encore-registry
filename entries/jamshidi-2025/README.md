# Jamshidi et al. (2025) from OpenNeuro ds007020

Tests the findings of [Jamshidi et al. (2025)](https://doi.org/10.1016/j.prdoa.2025.100409) on
[OpenNeuro ds007020](https://openneuro.org/datasets/ds007020/versions/1.0.0), which holds one resting-state EEG and a
living or deceased label for each of 94 patients with Parkinson's disease.

| Claim | Outcome |
|---|---|
| Single-channel leave-one-out accuracy, most channels at 100% and the lowest about 93% | Not reproduced |
| Five channels stay strong when recordings are shortened | Not reproduced |
| FCz accuracy at four lengths | Not reproduced |
| P5 accuracy at four lengths | Not reproduced |
| P5 ROC areas at four lengths | Not reproduced |
| Five-channel out-of-sample accuracy of 83% | Not reproduced |
| Five-channel out-of-sample ROC area of 0.80 | Not reproduced |
| Channels that correlate with time to death classify almost without error | Not reproduced |
| Clinical differences between the groups (three claims) | Blocked: data missing |
| Correlations with time to death (five claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

The paper does not say which living patients formed its balanced set of 44 or its training set of 30, and the
dataset does not mark them, so results are medians over random draws. The best accuracy the search finds is
about what it finds with shuffled groups. The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/jamshidi-2025-01.yaml`](../../attempts/jamshidi-2025-01.yaml).

Checks made on the data: counts of patients, sampling rate, reference, units and amplitude ranges, recording lengths and
dates, recordings deposited twice (none), electrode names against the signals, and whether the classifier finds
differences that are there (simulated groups, and electrodes at different sites).

- `reproduce_jamshidi_2025.ipynb`: the analysis, about 45 minutes.
- `first_120_s.ipynb`: the searches again on the first 120 s of each recording, about 35 minutes.
- `wide_grid.ipynb`: the single-channel search on a wider grid of filters, with its chance level, other readings of the filter for
  every tested claim, and the effect of rounding, about 40 minutes.
- `wide_grid_exact.ipynb`: eight channels filtered exactly on the whole wide grid, which bounds the lowest channel, about 50 minutes.
- `leapd.py`: loading, the linear prediction features, the classifier and its exhaustive search. Other notebooks on
  this dataset can import it.
