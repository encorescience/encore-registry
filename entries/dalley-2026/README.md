# Dalley et al. (2026) on DANDI:002018

Tests the claims of "Human neocortical glutamatergic neurons revealed through multimodal profiling" (Cell Reports 45, 118269, doi:10.1016/j.celrep.2026.118269) on DANDI:002018, version 0.261117.2218, and on the tables the authors published at github.com/AllenInstitute/human_patchseq_excitatory (commit a80766e28a480cd151761df6d50de6663987419d).

- `recordings.ipynb` streams the 163 recordings, computes the paper's features and tests the claims on electrophysiology.
- `published_tables.ipynb` tests the claims on morphology, spatial data, abundance and species differences.
- `ephys.py` reads the files and computes features. `common.py` holds labels, tables and statistics.

## Outcomes

Of the paper's 100 claims, 40 are reproduced, 9 partially reproduced, 8 not reproduced and 43 blocked. The claims on the recordings (`recordings.ipynb`) give 43 blocked, 8 partially reproduced, 7 reproduced, 7 not reproduced. Those on published tables give 33 reproduced, 1 partially reproduced, 1 not reproduced.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The dataset holds 163 of the 1044 cells the paper recorded and no L5 ET cell, which blocks 42 claims. For the claims that could be tested, the notebook shows how often a sample of the same size from the paper's own table would pass. Often it would not, so most outcomes that are not reproduced say little about the paper.

## Checks made

- Every file is matched to one cell of the paper's tables. Recording date, age, sex, donor grouping and feature values agree.
- Units and ranges of every feature, sampling rates, and the share of sweeps that pass the Methods' criteria.
- No recording is deposited twice (feature values, spike waveforms and start times).
- Each outcome with every donor left out in turn, and under four versions of the features.

## Main findings

- Data: most cells are missing, no file holds a cell identifier or type, and few hold the voltage clamp data.
- Paper: missing values were imputed within the subclass that the classifiers predict, the supertype column of one published table is wrong, and the published code applies the human layer 1 border to all species.
