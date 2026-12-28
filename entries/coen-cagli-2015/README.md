# Coen-Cagli, Kohn & Schwartz (2015) from CRCNS pvc-8

Tests the findings of [Coen-Cagli, Kohn & Schwartz (2015)](https://doi.org/10.1038/nn.4128),
"Flexible gating of contextual influences in natural vision", on
[CRCNS pvc-8](https://doi.org/10.6080/K0SB43P8): Utah-array recordings from V1 of three
anesthetized macaques shown 270 natural images, each at two sizes, and static gratings. The files
also hold the filters and the per-image probabilities of homogeneity of the paper's model.

| Claim | Outcome |
|---|---|
| Geometric mean MR for natural images 0.71 | Reproduced |
| Image MR correlates with grating MR (rho 0.42) | Partially reproduced (rho 0.374, p = 1e-05) |
| Geometric mean NMR 1.48 over 38,591 cases | Partially reproduced (mean holds, 25,626 cases) |
| Significant NMR mostly above 1 (91.5% of 17,200) | Partially reproduced (95.5% of 10,197) |
| 126 of 207 neurons show surround modulation | Reproduced (121 to 138 under several readings of the response SD) |
| Standard model prediction quality 0.53 | Partially reproduced (0.430; 0.46 to 0.48 under a few readings) |
| Flexible model better than standard (0.69 against 0.53) | Not reproduced |
| Surround drive barely predicts suppression | Not reproduced |
| Homogeneous images more suppressive (0.47 against 0.62) | Not reproduced |
| Per-neuron differences (40 of 126) | Not reproduced |
| Homogeneity matters more than drive | Not reproduced |
| Drive matters within homogeneous images only | Not reproduced |
| Flexible advantage largest for balanced neurons | Not reproduced |
| Same image more suppressive where homogeneous (NMR 1.32 against 1.58) | Partially reproduced |
| Per-image differences (30 of 139) | Not reproduced |
| Robustness table (Supplementary Table 1) | Not reproduced |
| Centre model prediction quality 0.13 | Not reproduced |
| Random gating no better than standard | Reproduced |
| Probabilities of homogeneity near 0 or 1 | Partially reproduced (the probability gate helps under one subset) |
| Most neurons phase insensitive | Reproduced |
| Example image of Figure 7a | Blocked: other (Figure 7a not among the materials) |
| Filters from gratings (Supplementary Figure 7) | Blocked: data missing |
| Added experiments (Supplementary Figures 2c and 5) | Blocked: data missing |
| Heuristic approximation (Supplementary Modeling 2) | Partially reproduced (ratio 1.63 to 1.69 against 1.7) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The files do not mark the paper's 207 and 126 neurons, and with the Methods' threshold their
probabilities of homogeneity make 91.5% of the modelled neuron-image pairs homogeneous (88.7% of
all pairs with a value); the claims that rest on the homogeneity of images do not reproduce with
them. In sessions 01 to 07 the
size-tuning gratings are stored in another order than in sessions 08 to 10 and than the data set's
script assumes. The attempt record, with the reasons and the differences from the paper's method,
is [`attempts/coen-cagli-2015-01.yaml`](../../attempts/coen-cagli-2015-01.yaml).

Checks made: the files' MD5 sums against the data set's `checksums.md5` and the members of
`kohn_data.zip`; the counts of sessions, channels, stimuli, trials and their durations; the image
windows; that the natural images and grating sets are the same across sessions; the grating
layouts (orientation and phase indices shared between sets); that spikes and stimuli share a
clock (a cross-validated best-against-worst image contrast that is near zero 0-40 ms after onset
and large 50-150 ms after); the reading of the filter parameters against the responses; which
response criterion the files' non-NaN probabilities follow; and, on 30 neurons, that starting the
cross-validation refits from the full fit changes prediction quality by under 0.01 on average. The
standard model's fitted parameters are shown: most fits sit at a bound, and they predict less
suppression than is measured (a mean MR of 0.85 against 0.67).

- `reproduce_coen_cagli_2015.ipynb`: the analysis. It takes about 50 minutes on the runner used (an AMD EPYC
  7763 with four CPUs; 26 minutes on a faster one), most of it the cross-validated model fits, run in four
  processes. The fits are sensitive to the last bits of floating-point arithmetic, so the first cell fixes
  numpy's SIMD paths and OpenBLAS's kernels to one type: without this, runners with and without AVX-512
  selected 122 and 121 neurons from the same code.
- `pvc8.py`: loading, the stimulus layout, the response measures, the steerable-pyramid filters,
  the normalization models and the bootstrap tests. Other notebooks on pvc-8 can import it.
