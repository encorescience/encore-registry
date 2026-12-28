# Gonzalez-Suarez et al. (2022) from dandiset 000296

Tests the findings of [Gonzalez-Suarez et al. (2022)](https://doi.org/10.1016/j.cub.2022.06.075)
on [DANDI:000296](https://dandiarchive.org/dandiset/000296/0.220805.1724), version 0.220805.1724.
The dandiset holds 1278 two-photon movies of Drosophila medulla neurons (Mi1, Tm3, Mi4, CT1) and T4
axon terminals under ion-channel manipulations, each with a free-text genotype label. No file holds
the visual stimulus, its timing, an epoch table, timestamps or ROIs, so the kernels and the T4
tuning curves cannot be computed, and every claim on the recordings is blocked. The paper's toy
Barlow-Levick model claims need no recordings and are tested.

| Claim | Outcome |
|---|---|
| Pure-delay BL model: ND suppression peaks at spacing / delay (Figure 1D) | Reproduced, resting on an assumption |
| Lowpass BL model: faster excitation favours fast PD motion (Figure 1J) | Partially reproduced |
| Lowpass BL model: faster inhibitory decay favours fast PD motion (Figure 1M) | Partially reproduced |
| The shifts hold with spatial filters and for an isolated point (Figure S1A-D) | Partially reproduced |
| A faster-rising inhibitory kernel moves the PD peak slower (Figure S7N-P) | Reproduced, resting on an assumption |
| Kernel claims (Figures 2 to 4, S1 to S4, Discussion; 20 claims) | Blocked: data missing |
| T4 tuning claims (Figures 5, 6, S5 to S7; 12 claims) | Blocked: data missing |
| Walking behaviour (Figure S5M) | Blocked: data missing |
| Circuit-model claims (Figures 7 and S7; 7 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The partial outcomes for Figures 1J and 1M come from the Methods' inhibitory weight A = 6, under
which the PD response at 500 deg/s is 0 for every time constant; with the code's A = 2 both
orderings hold. Figure S1A-B match the model with A = 6 (and the code's spatial filter) in their
peaks and in where the PD response reaches 0, so the paper's figures used A = 6 and also show a PD
response of 0 at 500 deg/s. For Figure S1, changing the inhibitory time constant does not give the stated
ordering for an isolated point under any reading. The circuit-model claims are also run, as a variant that
decides no outcome, on the averaged kernels and the synthetic filters of the paper's modelling
code.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/gonzalez-suarez-2022-02.yaml`](../../attempts/gonzalez-suarez-2022-02.yaml).

Checks made on the data: every file's groups, metadata and movie shape; the genotype labels and
their subject and day counts against the paper's fly counts; duplicate movies, by hashing a chunk
at the centre and one at the end of each movie; the frame rate, from the period of one movie's mean
trace; the values and units of the movies.

- `reproduce_gonzalez_suarez_2022.ipynb`: the survey, the data checks and findings, the toy models
  and the circuit-model variant. It takes about five minutes, most of it reading file metadata.
- `motion.py`: listing and surveying the dandiset's files, the toy BL models of the Methods, and a
  port of the paper's circuit model. Other notebooks on this dandiset can import it.
