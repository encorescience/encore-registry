# Gow et al. (2017) from PhysioNet taichidb 1.0.2

Tests the findings of [Gow et al. (2017)](https://doi.org/10.1371/journal.pone.0186212) on
[PhysioNet taichidb 1.0.2](https://physionet.org/content/taichidb/1.0.2/), which holds the footswitch
and EMG recordings of the 10-minute walks of 27 Tai Chi experts and of 60 Tai Chi-naive adults
randomized to six months of Tai Chi or usual care (three visits), with a table of covariates.

| Claim | Outcome |
|---|---|
| Stride series length (mean 527, SD 46, minimum 425) | Partially reproduced |
| Table 1, experts against naive adults | Reproduced (race and MMSE not in the dataset) |
| Table 1, randomized arms | Reproduced |
| Retention at 6 months | Reproduced |
| Experts have higher alpha in all five cross-sectional models | Reproduced |
| Cross-sectional Model 1 and Model 2 | Partially reproduced |
| Cross-sectional Models 3 to 5 (significant expert advantage) | Not reproduced |
| Gait speed and executive function, experts against naive | Reproduced |
| Tai Chi slope of alpha greater in all longitudinal models | Reproduced, only under one reading of the DFA integration |
| Longitudinal Models 1 to 3 | Partially reproduced, only under that reading |
| Change in gait speed and executive function | Reproduced |
| Dose response to Tai Chi hours | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The dataset has no stride times, so stride intervals are computed from the left footswitch channel,
whose coding is not documented and differs between records. The method details the paper leaves
open (the discontinuity filter, the DFA integration and box sizes, age and adjusted means in the
models, the time unit) are run under every reading. The attempt record, with the reasons and the
differences from the paper's method, is [`attempts/gow-2017-01.yaml`](../../attempts/gow-2017-01.yaml).

Checks made on the data (in the notebook's `sanity` cell): counts by group and visit against the
paper, record lengths, the footswitch value sets of every record, ranges of every variable used, lap
lengths from distance and laps against the two hallways, and a clock check between footswitch stride
times and the table's walking speed.

- `reproduce_gow_2017.ipynb`: the analysis. It takes about 35 minutes, almost all of it streaming
  2.2 GB of records from PhysioNet.
- `taichi.py`: reading the records and the subject table, heel strikes, the discontinuity filter,
  DFA, and the models. Other notebooks on this dataset can import it.
