# Dalley et al. (2026) on DANDI:002018

Tests the claims of "Human neocortical glutamatergic neurons revealed through multimodal profiling" (Cell Reports 45, 118269, doi:10.1016/j.celrep.2026.118269) on DANDI:002018, version 0.261117.2218, and on the tables the authors published at github.com/AllenInstitute/human_patchseq_excitatory (commit a80766e28a480cd151761df6d50de6663987419d).

- `recordings.ipynb` streams the 163 recordings, computes the paper's features and tests the claims on electrophysiology.
- `published_tables.ipynb` tests the claims on morphology, spatial data, abundance and species differences.
- `ephys.py` reads the files and computes features. `common.py` holds labels, tables and statistics.

## Outcomes

Of the paper's 100 claims, 46 are reproduced, 10 partially reproduced, 11 not reproduced and 33 blocked. The claims in `recordings.ipynb` give 13 reproduced, 10 partially reproduced, 9 not reproduced and 33 blocked. Those on published tables give 33 reproduced and 2 not reproduced. Two claims on the composition of the sample are in `recordings.ipynb` but use the paper's metadata table.

One rule decides which claims are tested. The data must be there, with at least one cell of every type the claim is about. A type that is missing from a comparison with several others does not block it. The method's own minimum must be met. At least 5% of samples of the same size, drawn from the paper's own table, must meet at least the partial criterion. No claim it depends on may be blocked. The header of `recordings.ipynb` gives the rule in full and says which parts were adopted after results were seen.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The dataset holds 163 of the 1044 cells the paper recorded and no L5 ET cell, which blocks most of the blocked claims. For the claims that could be tested, the notebook shows how often a sample of the same size from the paper's own table would pass. Often it would not, so most outcomes that are not reproduced say little about the paper. The same holds for the three claims on d'. With shuffled supertype labels the mean d' is 0.82 in L2/3 IT, where 1.03 is observed, and 0.58 in L5 IT, where 1.27 is observed.

## Checks made

- Every file is matched to one cell of the paper's tables. The cell name found in the file, recording date, age, sex, donor grouping and feature values agree.
- The metadata fields of every file, searched for depth, lobe, slice paradigm and cell type.
- Units and ranges of every feature, sampling rates, and the share of sweeps that pass the Methods' criteria.
- No recording is deposited twice (feature values, spike waveforms and start times).
- Sweeps of three cells plotted with the detected features, and a count of every stimulus code in the files.
- d' with the supertype labels shuffled.
- In `recordings.ipynb`, each claim judged on the features is run under four versions of them, and all but the three on d' with every donor left out in turn. One table at the end lists the results. Four outcomes change with the sweep criteria, three with the feature definitions of the paper's table and one with averaged action potentials. A fifth, `fig5h-l5-firing-features`, hangs on floating-point ties under the sweep criteria, and no outcome that decides does.
- In `published_tables.ipynb`, many but not all claims are run with every donor left out in turn.

## Main findings

- Data: most cells are missing, no file gives a cell type, depth or lobe, the paper's name of the cell is only in a source file name or the acquisition log, and few hold the voltage clamp data, none with the patch area.
- Paper: missing values were imputed within the subclass that the classifiers predict, the supertype column of one published table is wrong, and the published code applies the human layer 1 border to all species and bins F-I curves by the current itself where the legend says current above rheobase.
