# Mannino et al. (2024) from Dryad 76hdr7t39

Tests the findings of [Mannino et al. (2024)](https://doi.org/10.1038/s41598-024-70996-1) on
[Dryad 76hdr7t39](https://doi.org/10.5061/dryad.76hdr7t39) (version id 349471), which holds the hourly
sleep of 140 male and 127 female C57BL/6J mice over two days.

| Claim | Outcome |
|---|---|
| No sex by day interaction in percentages, minutes or bout lengths (Table 1, three claims) | Reproduced |
| Hours at which females have less total sleep (Figure 1A) | Partially reproduced (assumed) |
| Less NREM at every hour (Figure 1B) | Partially reproduced (assumed) |
| More REM-like sleep throughout the light period (Figure 1C) | Not reproduced |
| Hours at which females have more WAKE (Figure 1D) | Not reproduced (assumed) |
| Effect sizes of the hourly percentages | Partially reproduced (assumed) |
| Little variation among cohorts (Figures 2, 4 and 6, three claims) | Not reproduced |
| Less total sleep and NREM, more WAKE per day (Figure 3A, B, D) | Reproduced |
| More REM-like sleep per day (Figure 3C) | Not reproduced |
| Effect sizes of the daily minutes | Reproduced (assumed) |
| Percentages by period and sex (Table S2.1) | Reproduced |
| Male percentages similar to EEG studies | Partially reproduced |
| Shorter total sleep and NREM bouts (Figure 5A, B) | Partially reproduced (assumed) |
| Longer REM-like bouts early in the dark (Figure 5C) | Not reproduced |
| Longer WAKE bouts in the dark (Figure 5D) | Not reproduced (assumed); females have the shorter bouts in half of the tests |
| Effect sizes of the bout lengths | Not reproduced |
| Differences greatest in the dark | Partially reproduced (assumed) |
| Power analysis (Figure S1.1) | Reproduced with the script's own seed; under none of five other seeds |
| Simulation, interaction model, equal and unequal groups (Figures 7A, 8A) | Partially reproduced (assumed); depends on the seed |
| Simulation, mixed sex model, equal groups (Figure 7B) | Reproduced, but close to a coin toss; depends on the seed |
| Simulation, mixed sex model, unequal groups (Figure 8B) | Reproduced; depends on the seed with the group sizes of the figure legend |
| Bias of the simulated estimates | Partially reproduced; depends on the seed with the group sizes of the figure legend |
| Validation of the piezo algorithm against EEG/EMG (Table S2.2, Figure S2.2) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The Methods describe random intercepts for animals nested in cohorts, and the claims are judged on that
model. A model without cohort intercepts that keeps hours without a bout as bout lengths of 0 gives all twelve
p-values of the paper's Table 1 to within 0.01 and most of its effect sizes; the notebook shows it beside the
other. Writing the nesting the wrong way round gives such a model. It gives the paper's sex differences only in
part. Of the 17 rows of tests on them that the notebook compares, nine are reproduced under it and eight
partially, against four reproduced under the model of the Methods, and daily REM-like sleep on day A has
p = 0.058 where the paper prints 0.01 to 0.04.

The failures on the hourly patterns, REM-like sleep and the bout lengths of sleep therefore reflect mainly the
cohort term and the zeros. The failure on WAKE bout lengths (Figure 5D) does not. No hour lacks a WAKE bout, and
under every model females have the shorter WAKE bouts in 10 of the 20 tests in which the paper says they have the
longer. Without the cohort term seven of those are significant, against the paper's direction.

Cohorts of the same sex differ in REM-like sleep by a factor of 2.6 to 2.9, so the daily and the light-period
differences between the sexes in REM-like sleep are significant only without the cohort term. In the dark, one
reading of the spline (K1) gives four significant tests of 24 with the cohort term, in both directions.

Users of the data should know that in cohorts 1 to 3 the total sleep columns and the NREM, REM and WAKE
columns of the same row are a day apart and share only 24 to 30 of the 48 hours, and that the total sleep bout
lengths of cohort 4 are out of scale. The hourly pattern of total sleep (Figure 1A) leans on cohorts 1 to 3.
Without them 5 of 28 tests are significant, against 14 with them.

Checks made on the data: counts of mice, cohorts, days and hours; ranges and units; the three states add to
100%; minutes and rounded columns follow from the others; no day of recording is deposited twice; the two-state
and three-state columns agree (they do not in five cohorts).

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/mannino-2024-01.yaml`](../../attempts/mannino-2024-01.yaml).

- `reproduce_mannino_2024.ipynb`: the analysis. It takes about 26 minutes, most of it fitting 156 mixed
  models (64 of them for the choice of spline knots) and the power analysis on four cores.
- `sleepsex.py`: loading, the R environment, and the rules the claims are judged by.
- `models.R`, `simulate.R`, `power.R`: the mixed models, the simulation exercise and the power analysis.
- `r-environment.txt`: the R packages, from conda-forge, each pinned by its MD5.
