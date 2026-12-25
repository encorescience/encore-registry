# Lee et al. (2026) from dandiset 001958

Tests the findings of [Lee et al. (2026)](https://doi.org/10.64898/2026.08.29.748029), "A cognitive
representation in primary visual cortex modulated by vision", on
[DANDI:001958](https://dandiarchive.org/dandiset/001958/0.260829.0404). The dandiset holds V1 and CA1 units,
head and body position, path traversals and ripple times of four rats on a W-maze in light, with the stimuli of
the outer arms swapped, and in darkness.

| Claim | Outcome | Result |
|---|---|---|
| recorded-neurons | Reproduced | 1262 V1 and 429 CA1 units |
| figs1b-dark-active-fraction | Reproduced | 73.4% active |
| fig1b-visual-example | Reproduced | All conditions met |
| figs1c-tuning-stability | Reproduced | 0.58 in V1, 0.68 in CA1 |
| fig1c-path-invariant-examples | Reproduced | Both cells |
| fig1d-same-turn-sequences | Reproduced | 800 units; order carries over to the same-turn path |
| fig1e-beyond-motor | Reproduced | 98.5%, median 0.079 bits/spike |
| fig1f-beyond-allocentric-place | Reproduced | 92.7%, median 0.050 bits/spike |
| fig1f-beyond-distance | Reproduced | 94.8%, median 0.033 bits/spike |
| fig1g-cross-path-decoding | Reproduced | 0.052, 0.223 and 0.119 |
| fig2a-gain-examples | Reproduced | 7 of 8 cells |
| fig2b-tuning-location-preserved | Reproduced | Median 0.466 (0.325 to 0.658) |
| fig2c-pii-correlated | Reproduced | R squared 0.368 |
| fig2c-pii-lower-in-light | Reproduced | 88.1% of neurons |
| figs4a-cross-path-worse-in-light | Partially reproduced | Direction in every rat; p = 0.006 in L19 |
| figs4a-place-decoding-better-in-light | Reproduced | Every rat, p = 1e-5 |
| figs4b-dimensionality-higher-in-light | Reproduced | All four rats |
| figs5b-motor-similar | Reproduced | Shape of the profiles only; medians 0.76 to 0.99, and 0.48 |
| fig3c-multiplicative-vs-independent | Partially reproduced | 74.2%, but median 0.082 bits/spike |
| fig3c-multiplicative-vs-additive | Partially reproduced | 91.9%, but median 1.21 bits/spike |
| figs6ab-consistent-across-animals | Partially reproduced | 31 of 32 combinations; 32 of 32 with the gain of the code |
| figs6c-three-way | Reproduced | 56%, 25% and 19% of neuron and path pairs; within tolerance under 2 of 5 seeds |
| figs7ab-ripple-modulation | Reproduced | 0.400 in CA1, -0.007 in V1 |
| fig4a-distinct-coactive-subsets | Reproduced | By a rule that cannot fail; no evidence for distinct subsets |
| fig4d-ca1-predicts-v1 | Reproduced | 54.4% of 992 units; the test has a chance level of 9.5% |
| figs7c-vector-beats-mean | Reproduced | Intercept 0.029, p = 1e-5 |
| fig4e-dark-active-enriched | Reproduced | 87.6%, p = 1e-5 against all other V1 units; p = 0.28 among modelled units |
| fig4e-dark-active-better-predicted | Partially reproduced | p = 0.017 |
| fig4f-predictable-more-path-invariant | Reproduced | p = 0.0004 against all other dark-active units; p = 0.10 among modelled units |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

## Checks of the data

- Unit counts, laps, video rate, position range and speed per rat and epoch. Spike trains are sorted. The epochs used here
  have no missing position samples after the ten dropped at the start of an epoch.
- Position is in centimetres, as stated: during laps in the dark epoch the head is 0.6 to 1.6 cm from the track graph
  stored in the file in the median, and 6.9 to 9.9 cm at the 95th percentile.
- Spikes and video share a clock. Decoding position with one map for both running directions is best when the spikes are
  moved by 0.25 s or less, in every rat in the light, swap and dark epochs. CA1 fires more in the ripple intervals than one second later.
- Every pair of units in a session was compared for shared spikes. This one did not pass: see the findings.
- L19's dark epoch has 60 Hz noise, as its file says. The V1 units show no clear locking to the mains: the highest
  power at 60 Hz among 93 units, 1.72 times that of the neighbouring frequencies, is reached by some unit at 2 of 50 other frequencies.
  Each notebook repeats its pooled results without L19.
- The results for the same units in the authors' own analysis files, which are in the dandiset too. They agree closely for the
  decoder and the ripple model and are never used to decide an outcome.

The findings about the dataset and the paper, the reasons for each outcome and the differences from the paper's method are in
[`attempts/lee-2026-01.yaml`](../../attempts/lee-2026-01.yaml). Three questions about the claims file are in
[`questions/lee-2026.yaml`](../../questions/lee-2026.yaml). The first, on the comparison group of `fig4e-dark-active-enriched`, is
answered. The answer amended the criterion, and the outcome of that claim changed from not reproduced to reproduced. The other two, on
`figs6ab-consistent-across-animals` and `fig2a-gain-examples`, are open and would not change an outcome.

## Files

- `1_tuning_and_decoding.ipynb`: the data check, the findings about the dataset, and Figures 1, 2, S1, S4 and S5.
- `2_motor_model.ipynb`: Figure 1E, progression against motor variables. The longest, with five nested cross-validations.
- `3_gain_models.ipynb`: Figures 3 and S6, the gain models across the stimulus swap.
- `4_ripples.ipynb`: Figures 4 and S7, and the summary of all claims.
- `v1path.py`: loading a rat's spikes, position and laps from the archive, tuning curves, the decoder, a fast solver for ridge
  Poisson GLMs with splines, cross-validated PCA, the ripple model and the permutation tests. Its docstrings say where each
  parameter comes from. Other notebooks on this dandiset can import it.
