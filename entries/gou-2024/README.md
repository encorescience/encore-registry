# Gou, Matulis and Clark (2024) from dandiset 001205

Tests the findings of [Gou et al. (2024)](https://doi.org/10.1016/j.cub.2024.10.053) on
[DANDI:001205](https://dandiarchive.org/dandiset/001205/0.250602.0251), which holds one raw
two-photon movie per fly for 282 flies (Mi1, L1, L3, L5, Tm1, Tm2, Tm3, T4 and T5).

| Claim | Outcome |
|---|---|
| A simple LN model does not change its filters with sparsity (simulation) | Reproduced, resting on an assumption about the simulated stimulus length |
| An LNL model reproduces several features of sparsity adaptation (simulation) | Reproduced, seed sensitive at the experiments' stimulus length |
| Sparsity varies across natural scenes (outside image database) | Blocked: the database's site refuses scripted access |
| The 39 findings on the recordings | Blocked: dataset missing |

The files hold no stimulus, epochs, regions of interest or traces, so no finding on the recordings
can be tested on the dandiset. The paper's Dryad deposit
([doi:10.5061/dryad.t1g1jwtbs](https://doi.org/10.5061/dryad.t1g1jwtbs)), which says it holds the
data behind every figure, could not be read in this run. The two model claims need no data and are
counted apart from the dataset.

Checks made on the data: every file was opened and its contents listed; subject, session and
identifier counts; cell types, indicators and genotypes against the paper's genotype table; fly
counts against the paper's legends; frame sizes and data types; recordings deposited twice (two
chunks of every movie compared, and start times); the frame rate against the recording lengths and
the flash probe's period; the unit of the movie against its values. The problems found are in the
attempt record, [`attempts/gou-2024-01.yaml`](../../attempts/gou-2024-01.yaml), with the reasons and
the differences from the paper's method.

- `reproduce_gou_2024.ipynb`: the survey of the dandiset and the two model claims. It takes about
  15 minutes, most of it streaming parts of the files.
- `sparsity.py`: listing and reading the files, the data checks, the paper's LN and LNL models,
  OLS filters, impulse responses and the shape index. Other notebooks on this dandiset can import
  it.
