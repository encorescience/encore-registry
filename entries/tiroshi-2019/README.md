# Tiroshi & Goldberg (2019) from CRCNS snr-1

Tests the findings of [Tiroshi and Goldberg (2019)](https://doi.org/10.1371/journal.pcbi.1006782) on
[CRCNS snr-1](http://dx.doi.org/10.6080/K0S75DH3), the slice recordings of SNr GABAergic neurons of
Thy1-ChR2 mice under proximal and full-field optogenetic stimulation: the electrotonic study (Fig 2,
S1 Fig, Table 1), ChR2 kinetics (Fig 3B-C, S2 Fig), PRCs and PSTHs from barrage stimulation (Fig 3D,
Fig 4) and entrainment to rhythmic inputs (Fig 5, Fig 6), with the phase model of S1 Appendix.

| Claim | Outcome |
|---|---|
| Soma long axis 24.99 um (n = 15) | Blocked: data missing (no two-photon images) |
| Full-field phase lag larger than proximal at -70 mV (Fig 2E) | Reproduced |
| Response amplitudes comparable (Fig 2F) | Partially reproduced, resting on an assumption |
| Same at -60 and -50 mV (S1 Fig) | Reproduced, resting on an assumption |
| Cable fit: tau 9 and 11 ms, rho 0.05 and 0.44 (Table 1) | Not reproduced |
| Full-field rho 0.22 at -60 mV | Not reproduced |
| ChR2 rise slower under full-field (1.5 against 3.6 ms) | Reproduced |
| ChR2 decay not different | Reproduced |
| PRCs distinct, full-field peak earlier (0.763 against 0.831) | Reproduced (the difference is not significant at the level of cells) |
| PRCs type I, no negative lobe | Not reproduced |
| Barrage raises the rate by 33% and 19% | Partially reproduced |
| Rates similar across conditions | Reproduced |
| PSTH peak 12 ms later under full-field; PSTH-fit theta 0.901 and 0.733 | Reproduced, resting on an assumption |
| Current injection entrains near the natural rate only (Fig 5) | Partially reproduced |
| Phase model locks at 0.537 and 0.6 (Fig 6C, G) | Reproduced |
| Full-field locks later than proximal and current (Fig 6I) | Reproduced |
| Current and full-field entrain more readily than proximal | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper's analysis code is not published, so spike detection, the segmentation of the frequency
sweep and the fitting procedures are this attempt's choices, stated in `snr.py`; where the paper
leaves a detail open, each reading is run. Spike detection is shown in the notebook (candidate
heights per recording, ISI statistics, example traces), and the barrage outcomes are given under
three spike thresholds. The display equations were read from the version of
record's JATS XML.

Checks made on the data: the sampling interval (20 kHz), holding voltages, numbers of cells and
repetitions per experiment against the paper, channel names and units, the 12 s repetition
structure of the barrages (first pulse 3.0 to 3.02 s), and the alignment of light pulses and
current (pulse-triggered current against shifted pulses), and the separation of spikes from noise
in every cell-attached barrage recording and in 95 of 97 perforated-patch entrainment trials (in
the other two, one detected spike each lies below the highest rejected candidate). The entrainment "cells" turned out to be
97 trials of 6 cells, grouped here by file times; the proximal barrages differ between cells; other
problems are listed in the attempt record,
[`attempts/tiroshi-2019-01.yaml`](../../attempts/tiroshi-2019-01.yaml).

- `reproduce_tiroshi_2019.ipynb`: the analysis. It takes five to seven minutes, most of them streaming
  the 2.6 GB archive once (the first code cell prints how long that took).
- `snr.py`: streaming and reducing the four MATLAB files, and the measures (CCF phase, cable model,
  pulse responses and Eq 9, PRC regression and triangle, Eq 8, effective phases and locking vectors,
  the bootstrap, the phase model). Other notebooks on this data set can import it.
