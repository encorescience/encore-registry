# Theis et al. (2016) from CRCNS cai-3

Tests the findings of [Theis et al. (2016)](https://doi.org/10.1016/j.neuron.2016.04.014),
"Benchmarking Spike Rate Inference in Population Calcium Imaging", that can be tested on
[CRCNS cai-3](https://doi.org/10.6080/K05D8PS8). The data set holds the training subset of the
paper's benchmark: 60 recordings of 50 cells with simultaneous calcium traces and spikes at 100 Hz,
in the paper's five datasets.

| Claim | Outcome |
|---|---|
| Table 1 counts and rates | Not reproduced (the data set is a subset) |
| The STM has the best correlation / information gain on each dataset | Partially reproduced (3 of 4) / Reproduced, against four of six competitors |
| Median improvement over SI08 and PP13 in correlation | Blocked: the SI08 and PP13 substitutes are far weaker than the paper's |
| Improvement in relative information gain | Blocked: as above |
| AUC about the same as SI08 and PP13 | Blocked: as above |
| An SVM on the STM features beats SI08 on 3 of 4 datasets | Partially reproduced (4 of 4; 3 of 4 under two of five seeds) |
| Correlation falls as bins get finer | Reproduced (five algorithms) |
| The STM best at fine bins; 0.4 reached at about 17 ms | Not reproduced |
| VP10 like the STM at coarse bins, like YF06 at fine ones | Partially reproduced (3 of 4) |
| The STM is significantly better than an LNP model | Partially reproduced (3 of 4 datasets) |
| A two-layer network improves only marginally on the STM | Reproduced (with the error bar of Figure 4) |
| The advantage does not depend on firing rate | Partially reproduced |
| Best correlation 0.4 to 0.6 | Reproduced |
| Two of the three best algorithms are supervised | Partially reproduced |
| Not sensitive to K and M | Blocked by choice (datasets 3 and 4 run, neither passes; datasets 1 and 2 not run) |
| Saturation with training set size and spikes (Figure 5a, b) | Blocked: too large |
| Generalization across datasets (Figure 6) | Reproduced, against four of six competitors |
| Generalization to awake data (Figure 7d,e) | Not reproduced (the rebuilt YF06 is significantly above the STM) |
| Performance during motion (Figure 7f) | Blocked: data missing (no ball velocity) |
| Svoboda lab data (Figure S6) | Blocked: the data were not loaded |
| Simulated data (Figure 8b, c) | Blocked: VP09 and OD13 not runnable |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper's STM code needs a C++ library (cmt) that was not built here, so the models are
re-implemented in numpy from the Methods and the paper's c2s code, with fewer optimiser iterations.
Of the six competing algorithms, VP10 and PP13 are run through OASIS (fast-oopsi's MAP problem, and
the published successor of PP13), YF06 and SI08 are rebuilt from the Methods, and VP09 and OD13,
Matlab code only, are not run. The substitutes for SI08 and PP13 come out much weaker than the
paper's, which drives the comparisons with them; the three claims that compare the STM with these two
alone are blocked for that reason. The attempt record, with the reasons and the
differences from the paper's method, is [`attempts/theis-2016-01.yaml`](../../attempts/theis-2016-01.yaml).

Checks made on the data: the MD5 of the zip against the data set's checksums, counts per dataset
against the descriptor and the paper, the 5th and 80th percentile normalisation of the traces, the
binned spike trains against the spike times, every pair of recordings for duplicates, and the lag
between spikes and calcium increments in every recording.

- `reproduce_theis_2016.ipynb`: the data check, Table 1, the STM against LNP and the networks, and
  the cost estimates; most of its run time goes to fitting the models with leave-one-cell-out
  cross-validation on four CPUs.
- `reproduce_theis_2016_checks.ipynb`: convergence of the fits, the effect of the random seed on
  dataset 4, and the K, M grid on datasets 3 and 4.
- `reproduce_theis_2016_competitors.ipynb`: the STM against VP10, PP13, YF06 and SI08, and SI08 and
  STM+ under five seeds.
- `reproduce_theis_2016_generalization.ipynb`: the STM and the competitors trained (or their settings
  chosen) on whole datasets and tested on another (Figures 6 and 7d,e).

Each notebook prints its run time in its last cell; the run times vary by about half between runners.
- `spikeinf.py`: streaming the data, the STM, LNP and network models, and the evaluation measures of
  c2s (correlation, information gain, AUC).
- `competitors.py`: the competing algorithms as run here, with the source of every choice.
