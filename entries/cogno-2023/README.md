# Gonzalo Cogno et al. (2024) on EBRAINS SKKX-4W3

Tests the findings of "Minute-scale oscillatory sequences in medial entorhinal cortex" (Nature
625, 338-344; doi:10.1038/s41586-023-06864-1) on EBRAINS dataset 10.25493/SKKX-4W3, version v1,
streamed through the EBRAINS data proxy. The claims are in `claims/cogno-2023.yaml` and the
outcomes in `attempts/cogno-2023-01.yaml`.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

- `reproduce_cogno_2023_mec.ipynb`: the 27 MEC imaging sessions, the wheel tracking of the
  synchronized mice, and the summary table of all claims.
- `reproduce_cogno_2023_pas_vis.ipynb`: the 25 PaS and 19 VIS sessions and the speed correlations.
- `reproduce_cogno_2023_neuropixels.ipynb`: the two Neuropixels sessions.
- `osc.py`: streaming, cell selection, binarization, oscillation score, sequences, single-cell
  spectra, locking, ensembles and wheel speed, with the source of each parameter.

Outcomes: 13 reproduced, 17 partially reproduced, 13 not reproduced, 3 blocked (not run within the
time of the author run). The paper's 15 oscillatory MEC sessions could not be recovered: the
oscillation scores computed here are not bimodal, and 7 sessions pass the 0.72 threshold, so every
claim on the oscillatory sessions rests on those 7.

Checks made on the data: session and mouse counts by region against the paper and the data
descriptor; frame counts against 30.95 Hz and the stated session lengths; ROI centres within the
512 x 512 frame; event rates per cell and session; the lengths of the tracking and imaging
streams, and a correlation of population activity with speed across lags (which could not show a
shared clock); the units, probes, electrode locations and epochs of the Neuropixels files, and
that spike times are sorted.

Two assumptions run through the analysis: the SNR reading used for the cell selection (the
dataset holds no SNR), and removing the mean of each Welch window in the oscillation score.
