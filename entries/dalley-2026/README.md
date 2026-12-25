# Dalley et al. (2026) on DANDI:002018

Tests the claims of "Human neocortical glutamatergic neurons revealed through multimodal profiling" (Cell Reports 45, 118269, doi:10.1016/j.celrep.2026.118269) on DANDI:002018, version 0.261117.2218, and on the tables the authors published at github.com/AllenInstitute/human_patchseq_excitatory (commit a80766e28a480cd151761df6d50de6663987419d).

- `recordings.ipynb` streams the 163 recordings, computes the paper's features and tests the claims on electrophysiology.
- `published_tables.ipynb` tests the claims on morphology, spatial data, abundance and species differences.
- `ephys.py` reads the files and computes features. `common.py` holds labels, tables and statistics.

## Outcomes

Of the paper's 100 claims, 46 are reproduced, 10 partially reproduced, 11 not reproduced and 33 blocked. The claims in `recordings.ipynb` give 13 reproduced, 10 partially reproduced, 9 not reproduced and 33 blocked. Those on published tables give 33 reproduced and 2 not reproduced. Two claims on the composition of the sample are in `recordings.ipynb` but use the paper's metadata table.

One rule decides which claims are tested. The data must be there, with at least one cell of every type the claim names. The method's own minimum must be met. At least 5% of samples of the same size, drawn from the paper's own table, must meet at least the partial criterion. No claim it depends on may be blocked. The header of `recordings.ipynb` gives the rule in full and says when it was adopted.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The dataset holds 163 of the 1044 cells the paper recorded and no L5 ET cell, which blocks most of the blocked claims. For the claims that could be tested, the notebook shows how often a sample of the same size from the paper's own table would pass. Often it would not, so most outcomes that are not reproduced say little about the paper. The same holds for the three claims on d', where shuffled supertype labels give values about as large.

## Checks made

- Every file is matched to one cell of the paper's tables. Recording date, age, sex, donor grouping and feature values agree.
- Units and ranges of every feature, sampling rates, and the share of sweeps that pass the Methods' criteria.
- No recording is deposited twice (feature values, spike waveforms and start times).
- Sweeps of three cells plotted with the detected features, and a count of every stimulus code in the files.
- d' with the supertype labels shuffled.
- Each outcome with every donor left out in turn, and under four versions of the features.

## Main findings

- Data: most cells are missing, no file holds a cell identifier or type, and few hold the voltage clamp data, none with the patch area.
- Paper: missing values were imputed within the subclass that the classifiers predict, the supertype column of one published table is wrong, and the published code applies the human layer 1 border to all species and bins F-I curves by the current itself where the legend says current above rheobase.
