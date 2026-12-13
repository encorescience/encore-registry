# Theis et al. (2016) from CRCNS cai-3

Tests the findings of [Theis et al. (2016)](https://doi.org/10.1016/j.neuron.2016.04.014),
"Benchmarking Spike Rate Inference in Population Calcium Imaging", that can be tested on
[CRCNS cai-3](https://doi.org/10.6080/K05D8PS8). The data set holds the training subset of the
paper's benchmark: 60 recordings of 50 cells with simultaneous calcium traces and spikes at 100 Hz,
in the paper's five datasets.

| Claim | Outcome |
|---|---|
| Table 1 counts and rates | Not reproduced (the data set is a subset) |
| Correlation falls as bins get finer | Reproduced (STM) |
| The STM is significantly better than an LNP model | Partially reproduced (3 of 4 datasets) |
| A two-layer network improves only marginally on the STM | Reproduced |
| Not sensitive to K and M | Blocked: too large (dataset 4 only run) |
| Saturation with training set size and spikes (Figure 5a, b) | Blocked: too large |
| Performance during motion (Figure 7f) | Blocked: data missing (no ball velocity) |
| Comparisons with the six other algorithms, and claims resting on them (14 claims) | Blocked: not runnable |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper's STM code needs a C++ library that does not build here, so the models are
re-implemented in numpy from the Methods and the paper's c2s code, with fewer optimiser iterations.
The competing algorithms are Matlab code or unpublished re-implementations and are not run. The
attempt record, with the reasons and the differences from the paper's method, is
[`attempts/theis-2016-01.yaml`](../../attempts/theis-2016-01.yaml).

Checks made on the data: the MD5 of the zip against the data set's checksums, counts per dataset
against the descriptor and the paper, the 5th and 80th percentile normalisation of the traces, the
binned spike trains against the spike times, every pair of recordings for duplicates, and the lag
between spikes and calcium increments in every recording.

- `reproduce_theis_2016.ipynb`: the data check and the claims; about 55 minutes, most of it fitting
  the models with leave-one-cell-out cross-validation on four CPUs.
- `reproduce_theis_2016_checks.ipynb`: convergence of the fits, the effect of the random seed on
  dataset 4, and the K, M grid on dataset 4; about 12 minutes.
- `spikeinf.py`: streaming the data, the STM, LNP and network models, and the evaluation measures of
  c2s (correlation, information gain, AUC).
