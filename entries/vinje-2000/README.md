# Vinje & Gallant (2000) from CRCNS pvc-4

Tests the findings of [Vinje and Gallant (2000)](https://doi.org/10.1126/science.287.5456.1273) on
[CRCNS pvc-4](https://crcns.org/data-sets/vc/pvc-4) (doi:10.6080/K0CC0XMD, unversioned), which holds
responses of 52 V1 neurons of awake macaques to natural vision movies.

| Claim | Outcome |
|---|---|
| Averaging within fixations lowers sparseness | Partially reproduced, on the movies of four times the CRF only |
| Sparseness of fixation averages still increases with movie size | Blocked: data missing |
| Sparseness, its increase and saturation, and kurtosis by movie size (Figures 1 and 2) | Blocked: data missing |
| Frames modulated by the nonclassical receptive field, suppression and excitation | Blocked: data missing |
| Decorrelation of neuron pairs (Figure 3, note 23) | Blocked: data missing |
| Gratings against movies, ring control, free viewing, compound gratings (Figure 4) | Blocked: data missing |

The tested outcome rests on assumptions the paper does not settle: fixations found from the movies, sizes assigned to the
nearest of the paper's four, and peak latencies measured from the movies. The notebook varies each.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The paper shows one movie at one to four times the classical receptive field (CRF). The data set has a
given movie at one size per neuron, nearly always about four times the CRF, and three neurons with a
movie confined to it. The notebook shows what the data give at the large size beside the paper's values.

Checks made: response bins, units and refresh rate; that movies and responses share a clock (responses peak
about 50 ms after fixation onset in every third of the movies); that fixations found in the movies have
the durations the paper gives; duplicated recordings and trials; stored averages against single
trials; which movies share a scan path, also when compared at any scale and time offset; which response
latencies exceed those of time-shifted responses; how sparseness depends on the number of repeats and on which
cells are used; that each grating movie fits a single grating, not a compound one. The record, with reasons and findings about the data, is
[`attempts/vinje-2000-01.yaml`](../../attempts/vinje-2000-01.yaml).

- `reproduce_vinje_2000.ipynb`: the analysis, between one and two minutes, much of it streaming.
- `vinje.py`: loading the responses, movies and summary files from the zip in place, fixations from
  the movies, sparseness, the randomization tests, and a fit of one grating to a grating movie. Other notebooks on this data set can import it.
