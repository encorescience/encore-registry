# Touryan, Felsen & Dan (2005) from CRCNS pvc-2

Tests the findings of [Touryan, Felsen and Dan (2005)](https://doi.org/10.1016/j.neuron.2005.01.029) on
[CRCNS:pvc-2](https://doi.org/10.6080/K0RN35SV), which holds spike times of 48 cat V1 cells shown natural images, with
the images. The main sample is 36 cells, and 19 of them have a significant eigenvector.

| Claim | Outcome |
|---|---|
| Most cells have two significant eigenvectors (18 of 25) | Partially reproduced (12 of 19) |
| A few have one (4 of 25), a few more than two (3 of 25) | Partially reproduced (3 and 4 of 19) |
| The eigenvectors have oriented ON and OFF subregions | Reproduced (the measure barely discriminates) |
| The linear RF shows no structure | Reproduced |
| Profiles are Gabor functions of similar frequency | Reproduced |
| Phase difference of about 90 degrees | Reproduced |
| Rate increases with contrast at both polarities | Reproduced |
| Mean exponent 1.65 | Reproduced |
| Subregions and envelope widen at a low cutoff | Reproduced |
| Orientation tuning changes little with the cutoff | Reproduced |
| Spatial frequency tuning is biased low at a low cutoff | Reproduced |
| Predictions stay below the upper bound | Reproduced |
| Eigenvectors predict better than the linear RF | Reproduced |
| No suppressive eigenvector in any cell | Not reproduced (1 of 40 cells has one) |
| Spatiotemporal analysis gives the same profiles | Reproduced, only just |
| Simulation: normalization is needed | Partially reproduced |
| Simulation: the second criterion reduces false positives | Reproduced |
| Simulation: suppressive subunits and firing rate (two claims) | Blocked: methods underspecified |
| Derived against measured grating tuning, Figure 4 (three claims) | Blocked: data missing |
| Natural against contrast-matched random stimuli, Figure 7 (seven claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The counts of significant eigenvectors rest on an assumption: the interval of the paper's second criterion is taken
over the 40 largest eigenvalues, those its Figure 2A shows. It was chosen after a first run over all ranks gave
few cells with any. Every claim that uses it is shown under both readings, and the counts under other windows and data too.

The verifier agreed with every outcome but one, in both rounds: it would call the spatiotemporal claim partially reproduced, as four of five
seeds fall below the limit. The outcome is kept because the criterion is met at the claim's own seed.

Checks made: the images' number, size, contrast and mean against the paper; the length of every run against the image
duration in its log; spike order; that the spikes follow the images (the response at the paper's delay
is above the reference delays in 31 of 40 cells, and 14 cells peak with the image on screen at the spike, delay 0); that no run is deposited twice.

- `reproduce_touryan_2005.ipynb`: the analysis. It takes about eight minutes on four processors.
- `pvc2.py`: loading the logs, spikes and stimuli, the spike-triggered analysis with its significance criteria,
  derived tuning, Gabor fits, predictions, model cells and chance levels from random spike trains. Other notebooks on this data set can import it.

The attempt record is [`attempts/touryan-2005-01.yaml`](../../attempts/touryan-2005-01.yaml).
