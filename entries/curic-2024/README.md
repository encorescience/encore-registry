# Curic, Ashby, McGirr & Davidsen (2024) from ZENODO:19013351

Tests the findings of [Curic et al. (2024)](https://doi.org/10.1038/s41467-024-51399-2) on
[ZENODO:19013351](https://doi.org/10.5281/zenodo.19013351), which holds deconvolved wide-field calcium
recordings of the left cortical hemisphere of mice in quiet wakefulness and under isoflurane, ketamine and
pentobarbital. The paper's main results use the signal before deconvolution. The claims that need its
avalanches ("elsewhere") are tested on the lists the authors deposited in
[ZENODO:12725850](https://doi.org/10.5281/zenodo.12725850).

Of the paper's 51 claims, 19 reproduced, 18 reproduced in part, 8 did not reproduce and 6 are blocked. Both link claims hold.

| Claim | Data | Outcome |
|---|---|---|
| fig1c-qw-pcf-zero-crossing | dataset | not reproduced |
| qw-avalanche-rate | elsewhere | reproduced |
| fig1d-qw-size-exponent | elsewhere | reproduced |
| s2-qw-duration-exponent | elsewhere | reproduced |
| qw-scaling-relation | elsewhere | reproduced |
| fig1d-space-shuffle | dataset | reproduced |
| temporal-shuffle-system-sized | dataset | reproduced |
| fig2b-lowdose-pcf-unchanged | dataset | partially reproduced |
| fig2c-lowdose-size-exponents | elsewhere | partially reproduced |
| lowdose-duration-exponents | elsewhere | partially reproduced |
| lowdose-scaling-relation | elsewhere | partially reproduced |
| fig2d-lowdose-ks-distance | elsewhere | partially reproduced |
| lowdose-size-exponent-not-different | elsewhere | reproduced |
| lowdose-ks-only-pentobarbital-differs | elsewhere | not reproduced |
| surgical-two-dynamical-modes | dataset | blocked, data missing |
| s3-lowdose-phase-space-like-qw | dataset | blocked, data missing |
| fig3b-surgical-pcf | dataset | partially reproduced |
| fig3c-ketamine-characteristic-size | elsewhere | reproduced |
| fig3c-isoflurane-fewer-large | elsewhere | reproduced |
| table1-surgical-not-scale-free | elsewhere | not reproduced |
| isoflurane-larger-radius-no-change | dataset | partially reproduced |
| pentobarbital-high-dose-exponents | elsewhere | reproduced |
| pentobarbital-exponent-differs-from-qw | elsewhere | reproduced |
| pentobarbital-high-dose-scaling | elsewhere | reproduced |
| fig3d-surgical-ks-distance | elsewhere | reproduced |
| awake-like-ketamine-rate | elsewhere | partially reproduced |
| awake-like-exponents | elsewhere | partially reproduced |
| awake-like-scaling-relation | elsewhere | partially reproduced |
| awake-like-lowest-ks-distance | elsewhere | reproduced |
| figs6b-awake-like-pcf | dataset | partially reproduced |
| fig4-qw-initiation-regions | with labels | partially reproduced |
| fig4-pentobarbital-maps | with labels | partially reproduced |
| fig4-isoflurane-maps | with labels | partially reproduced |
| fig4-ketamine-maps | with labels | reproduced |
| figs7-awake-like-maps | dataset | not reproduced |
| table1-lognormal-comparison | elsewhere | partially reproduced |
| tables2-exponential-alternatives-worse | elsewhere | partially reproduced |
| tables1-concatenated-exponents | elsewhere | partially reproduced |
| heart-rate-differs-by-dose | dataset | blocked, data missing |
| fig5-heart-rate-variability | dataset | blocked, data missing |
| awake-like-heart-rate | dataset | blocked, data missing |
| figs8-qw-ei-balance | dataset | not reproduced |
| figs8-anesthetic-ei-balance | dataset | not reproduced |
| figs9-early-late-stable | dataset | blocked, data missing |
| figs10-point-process | dataset | not reproduced |
| figs11-nearest-neighbour | dataset | partially reproduced |
| figs12d-deconvolved-sizes | with inputs | reproduced |
| figs12e-deconvolved-durations | with inputs | reproduced |
| figs13a-box-scaling-qw | dataset | reproduced |
| figs13b-box-scaling-conditions | dataset | not reproduced |
| pentobarbital-dose-independent | elsewhere | reproduced |
| companion-recordings-link | with inputs | reproduced |
| atlas-registration-link | with labels | reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

## How the analysis differs from the paper's

- Claims on the paper's avalanches use the lists the authors deposited, not avalanches found again. The other claims use the deconvolved trace of one hemisphere in place of the filtered signal of two.
- Avalanche events on the deconvolved trace are frames where it rises, the rule of the deposit's sample code.
- The largest power-law domain is the widest in Smax/Smin, with KS p-values as the code's function gives them. The KS distance is taken inside the quiet wakefulness fitting domain. Gamma is fitted to avalanches chosen by size alone, as S2 has it and as a reader amended the claims file to say. The demonstration code also cuts on duration, and with that cut the gammas fall below Table 1. The errors in the scaling relation are assumed, and the counts of recordings that satisfy it depend on them.
- The awake-like recordings are those the depositors flag. The dynamics behind the flags could not be tested.

## The dataset

- Three of the seven ketamine 100 mg/kg recordings are missing.
- The filtered signal, the raw fluorescence (heart rate) and the double-length recordings are not deposited, apart from one filtered recording in ZENODO:12725850.
- Some pixels turn to NaN from the second frame of a segment on (up to 9.6% of a recording's values), and in three recordings some never vary. Neither is documented, nor are the deconvolution, the unit, the times of the segments and the position of the atlas.
- The avalanche list the authors deposited for their sample recording cannot be regenerated from that recording with the stated threshold and radius.

Checks that passed. The recordings per condition match the README and, but for ketamine 100 mg/kg, the
paper. All segments are longer than 500 frames. No recording is deposited twice. The pixels are the left
hemisphere of the mask in the paper's code. The segment lengths of the companion's sample recording
match recording 2.

The attempt record, with the reasons and the differences for each claim, is
[`attempts/curic-2024-01.yaml`](../../attempts/curic-2024-01.yaml).

- `reproduce_curic_2024.ipynb`: the analysis. It takes about 33 minutes, most of it reading the data.
- `widefield.py`: reading both records, avalanches on a grid of pixels, partial correlation, box scaling, phase space, functional E/I, atlas placement and initiation maps.
- `avstats.py`: power-law fits of sizes and durations, the scaling relation, KS distances, group tests and the bootstrap against other distributions.
