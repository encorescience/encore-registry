# Marques-Smith et al. (2018) from CRCNS spe-1

Tests the findings of [Marques-Smith et al. (2018)](https://doi.org/10.1101/370080), bioRxiv 370080,
on [CRCNS spe-1](https://doi.org/10.6080/K0J67F4T), which holds 43 paired recordings of a cortical
neuron in patch-clamp and on a 384-channel Neuropixels probe in urethane-anaesthetized rats, one
tar.gz archive per cell (296 GB in all), with a per-cell metadata table (`Data_Summary.xlsx`).

| Claim | Outcome |
|---|---|
| 43 recordings: 30 cell-attached voltage-clamp, 8 current-clamp, 5 whole-cell | Reproduced |
| Distances 10 to 144 um, mean 59.6 um | Reproduced |
| 36 of 43 cells at 700 to 1,500 um depth | Reproduced |
| 21 of 43 cells meet the inclusion criteria | Reproduced |
| Included and other cells have similar depths | Reproduced |
| Firing rate is not correlated with amplitude (r = 0.115) | Partially reproduced |
| Five putative interneurons (c7, c12, c16, c18, c22) | Reproduced |
| Interneurons have lower amplitudes | Reproduced |
| Distance does not differ between cell types (U = 31, p = 0.495) | Reproduced |
| Distance is the major factor setting amplitude | Not reproduced (assumption) |
| Session classes and seven candidate dark neurons | Not reproduced |
| Predicted channel within 5 channels for 15 of 21 cells | Reproduced (assumption) |
| c46: 6,803 spikes, largest on channel 181 | Reproduced |
| Nine cells with more than half their spikes detected | Partially reproduced |
| Cells below threshold are poorly detected | Not reproduced |
| 85.4% of spikes retained by the z-score rule | Not reproduced |
| Feature CVs, amplitude most reliable, symmetry least | Reproduced |
| SDs under 20% and 30% of the means | Reproduced |
| Amplitude features decline over a recording | Reproduced |
| c14 amplitude falls from about 120 to 90 uV | Partially reproduced |
| Waveform classes over 100 channels of 10 cells | Reproduced |
| Locations of the waveform classes | Partially reproduced |
| c21: earliest negative peak below the soma | Reproduced |
| c24: progression of waveforms up the probe | Reproduced |
| Rig alignment in air | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The whole data set cannot be streamed within one notebook's time limit, so the entry has two
notebooks. The main one reads the 21 included cells in full and tests every claim but one; the
second reads the 16 cells below 10 uV in full and the 6 excluded cells at 10 uV or more for the first
270 s of probe data, and tests the inclusion counts. Claims over all 43 cells that need no PSTA use
the table, as the paper's code does. The patch spikes are those of
`cXX_wc_spike_samples.npy`, which the code's 167 Hz high-pass reproduces, not the Methods' 100 Hz; the
detection ratios with the 100 Hz spikes are shown as a variant and give the same outcomes. The attempt record, with the reasons and the differences from the
paper's method, is [`attempts/marques-smith-2018-01.yaml`](../../attempts/marques-smith-2018-01.yaml).

Checks made of the data against their description (all in the notebook's data check): the 43
archives against the table's rows; probe recording lengths, patch sampling rates and patch spike
counts against the table; the sync pulses of the two systems (same counts, residuals within 3.2 probe
samples after the paper's conversion); the code's patch spike detection against the archive's spike
files (identical in 42 of 43 cells); the PSTA's highest channel and amplitude against the table; and a control PSTA 50
ms after each patch spike, which shows the patch spikes and probe data share a clock. Found:
the descriptor describes `cXX_extracellular_spikes.npy` in two ways, as the extracellular peak on the
channel closest to the soma and as the patch spike times; the files hold the first (the patch spike
times plus the PSTA's trough lag, -15 to 14 samples), and several table columns are
undescribed.

- `reproduce_marques_smith_2018.ipynb`: the analysis of the 21 included cells and every claim but
  inclusion-21-of-43. It took 45 to 52 minutes in the runs so far, almost all of it streaming and
  filtering the probe data, four cells at a time.
- `reproduce_marques_smith_2018_inclusion.ipynb`: the 22 other cells and inclusion-21-of-43, 40 to 45
  minutes.
- `spe1.py`: streaming a cell's archive, the preprocessing and PSTA, and the paper's measures (patch
  and extracellular spike detection, spike features, waveform classes) ported from the paper's code.
