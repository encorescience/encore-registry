# Baker, Hansford, Segala, Morsi, Huxley, Martin, Rockman & Wade (2024) from OSF:3vdga

Tests the findings of [Baker et al. (2024)](https://doi.org/10.1167/jov.24.12.7), "Binocular
integration of chromatic and luminance signals", on [OSF:3vdga](https://osf.io/3vdga/), which holds
the trial files of its three psychophysics experiments, the isoluminance settings and the outputs
of the paper's code. Every result here is computed again from the trial files: the psychometric
fits (psignifit), the simplex fits of the two-stage model, and the hierarchical Bayesian models
(ported from the paper's Stan code to NumPyro).

| Claim | Outcome |
|---|---|
| Trial counts of the three experiments | Reproduced |
| Isoluminance settings vary more for L-M than for S-(L+M) | Reproduced |
| Achromatic binocular summation 1.67 (4.47 dB) | Reproduced |
| Achromatic dipper pattern and dichoptic slope 1.06 | Reproduced |
| Chromatic summation 1.71 and 1.73 | Reproduced |
| Facilitation and handle slopes per stimulus | Reproduced |
| Chromatic dichoptic slopes 1.3 and 1.21 | Reproduced |
| Psychometric slopes in Experiment 1 (beta around 4, 1.3, and 4 to 8 dichoptic) | Not reproduced |
| Threshold elevation pattern in Experiment 2 | Partially reproduced |
| Psychometric slopes in Experiment 2 (3.42, 5.38, 2.83) | Reproduced |
| Disc dippers like achromatic gratings, summation 1.49 | Reproduced |
| Disc dichoptic slopes not super-steep | Reproduced |
| Summation between sqrt(2) and 2 for all four stimuli | Reproduced |
| Simplex fits: RMS errors and omega (Table 1) | Reproduced |
| Simplex fit exponents for S-(L+M) (p 16.01, q 11.56, m 1.13) | Not reproduced (with a port of the paper's optimiser under the claim's seed, q 2.22 and p 11.80 are outside tolerance; depends on the simplex seed, and one seed of five gives the paper's values on the thresholds the code deposited) |
| Bayesian omega posteriors overlap 1 (MAP 0.98, 1.05, 0.95, 0.87) | Reproduced |
| Stage 1 exponent m between 1 and 1.4 | Reproduced |
| Weaker disc suppression due to one participant (P7) | Partially reproduced |
| Cross-pathway weights in Experiment 2 (L-M target, S-(L+M) mask 1.11) | Reproduced (depends on the Experiment 1 seed: outside tolerance under 1 of 5, whose L-M fit mixed poorly) |
| Model predicts a swan function for same-chromaticity masks | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/baker-2024-01.yaml`](../../attempts/baker-2024-01.yaml).

- `reproduce_baker_2024.ipynb`: data checks, psychometric fits and the claims on thresholds,
  slopes and simplex fits (about half an hour, half of it the check with the port of the paper's optimiser).
- `bayesian_models.ipynb`: the hierarchical Bayesian models of Experiments 1 to 3 (about an
  hour, mostly sampling).
- `dippers.py`: reading the files at their pinned versions, the psychometric fits, and the
  two-stage model with its threshold search and error function, ported from the paper's code, and a
  port of pracma::nelder_mead, the optimiser the paper's code uses.
- `bayes.py`: the Stan models of the paper's code in NumPyro, with MAP estimates and intervals.

Checks made on the data: the OSF listing and hashes against the pinned versions; trial counts by
participant, stimulus, arrangement, pedestal and condition against the paper; pedestal and mask
levels against the Methods; proportion correct per staircase (near the 79% of a 3-down-1-up rule)
and its rise with target contrast in Experiment 2; balance of the target interval; a search for
trial sequences deposited twice (none); and the fitted thresholds against the derived threshold
files the paper's code deposited (they agree closely). The files are trial tables with no clock to
check against other streams.
