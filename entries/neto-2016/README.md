# Neto et al. (2016) from CRCNS spe-2

Tests the findings of [Neto et al. (2016)](https://doi.org/10.1152/jn.00103.2016), "Validating silicon
polytrodes with paired juxtacellular recordings: method and dataset", on
[CRCNS spe-2](https://doi.org/10.6080/K0CC0XW0), which holds 34 of the paper's 35 paired juxtacellular
and extracellular recordings from rat cortex, made with 32- and 128-channel silicon probes. The
calibration measurements of the manipulators and the test pulse recording are not in it.

| Claim | Outcome |
|---|---|
| Calibration of the manipulators (three claims) | Blocked: data missing |
| The test pulse is largest on the nearest electrode | Blocked: data missing |
| 23 neurons within 200 um, 35 configurations, 3 pairs beyond 200 um, 11 animals | Reproduced |
| Example pair 2014_10_17_Pair1.0 (Fig. 2) | Reproduced |
| Two pairs with negative-first juxtacellular spikes | Reproduced |
| Table 1 JTA amplitudes | Reproduced (34 of 34) |
| Table 1 distances | Reproduced (33 of 34) |
| Table 1 juxtacellular spike counts | Reproduced (34 of 34, exact) |
| Distance is the major factor of amplitude (Fig. 3) | Reproduced |
| Large spikes only within 50 um | Reproduced |
| 38 to 5 uV at 50 to 150 um | Reproduced |
| No spike at 150 um or more | Not reproduced |
| SpikeDetekt finds all spikes of 2014_11_25_Pair3.0 (Fig. 4D) | Not reproduced |
| SpikeDetekt finds 23% of the spikes of 2014_03_26_Pair2.0 (Fig. 4E) | Reproduced |
| Propagation velocity of 0.55 m/s (Fig. 5C) | Reproduced |
| A localized signature on the 128-channel probe (Fig. 5E) | Reproduced |
| Depths of 800 to 1,800 um, both probe types | Partially reproduced |
| 10 to 15 neurons per site | Reproduced (a calculation) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

With the methods of the authors' code, the spike counts of Table 1 come out of the files exactly, the
JTA amplitudes to the fourth decimal (32-channel probe) and within 0.59 uV (128-channel probe), and the
distances within 10.5 um in 33 of 34 rows, most of them exactly. The data set lacks one row of Table 1 (2014_10_10_Pair2.0); one depth in
DataSummary.xlsx is a typing error, one distance does not follow from its coordinates, and the point the
probe coordinates refer to is given only as a marker on a drawing. In Fig. 4D, channel 18 is second
by one event under the claims file's two adjacency graphs, and first under the graph of the authors'
prb generator, which the claims file does not name, and under some SpikeDetekt settings the paper does
not give. The attempt record, with the reasons
and the differences from the paper's method, is
[`attempts/neto-2016-01.yaml`](../../attempts/neto-2016-01.yaml).

Checks of the data against its description made in the notebook: the archives against DataSummary.xlsx
and the ReadMes (probe type, ADC channel, gain, distance, closest electrode), the formats and scales of
the files, the sampling rate and the sample counts of the two files of each pair, the probe maps, and the
shared clock of the juxtacellular and extracellular files (the JTA at the spike times against the same
times shifted by 50 ms, and a noise floor from 20 shifts), DataSummary.xlsx against the paper's
Table 1 (equal in every column of its 34 rows), and a screen of every ADC channel for test pulses (none
found).

- `reproduce_neto_2016.ipynb`: the analysis. It streams the 80 GB of tar.gz archives once, four at a
  time, and takes about 35 minutes.
- `neto.py`: streaming the archives, the juxtacellular spike detection, the JTA, the peak-to-peak
  amplitude, the site geometry and distances, and the SpikeDetekt runs, with where each parameter comes
  from. Other notebooks on this data set can import it.
