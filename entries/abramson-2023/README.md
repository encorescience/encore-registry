# Abramson, Kraus, White, Hasselmo, Morris & Derdikman (2023) from DRYAD:ngf1vhhxp

Tests the findings of [Abramson et al. (2023)](https://doi.org/10.7554/elife.83930) on
[doi:10.5061/dryad.ngf1vhhxp](https://doi.org/10.5061/dryad.ngf1vhhxp) (version id 288013), which holds 15 of the paper's 18 treadmill
sessions and 760 of its 930 cells.

| Claim | Outcome |
|---|---|
| Two session types, 31 to 57 runs, 35 to 49 cm/s | Partially reproduced |
| 679 of 930 cells analysed (444 and 235) | Not reproduced |
| There are time cells and distance cells | Reproduced |
| 67% distance cells in fixed-distance sessions | Partially reproduced (assumption) |
| 68% time cells in fixed-time sessions | Reproduced |
| Cell type depends on session type | Reproduced |
| The same by the FIT metric | Reproduced (assumption) |
| The same by the p-value metric | Reproduced |
| The same with the peak in place of the onset | Reproduced (assumption) |
| The same with bins of 50 to 500 ms | Reproduced (assumption) |
| The dependence holds in five animals taken singly | Partially reproduced (assumption) |
| No dependence in BK41 | Reproduced (assumption) |
| Similar maximum firing rates | Reproduced |
| Similar average firing rates | Reproduced (assumption) |
| A threshold of 0 separates the session types best | Not reproduced (assumption) |
| Significant against shuffled session types, runs cut at 16 s | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

"Assumption" marks an outcome that rests on the reading adopted for the selection of cells, which the paper leaves open. The attempt
record, with the reasons and the differences from the paper's method, is
[`attempts/abramson-2023-01.yaml`](../../attempts/abramson-2023-01.yaml).

Checks made on the data: digests against Dryad's list, units, session types against the settings stored in the files, spike trains
deposited twice or shared between cells, spikes and treadmill times against the tracking, and the per-cell results of a port of the
authors' script against their published table.

- `reproduce_abramson_2023.ipynb`: the analysis, about two minutes.
- `treadmill.py`: loading the sessions, onsets, the three metrics, and the port of the authors' script.
