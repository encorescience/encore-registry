# Calderon-Juarez et al. (2023) from PhysioNet's Autonomic Aging

Tests the findings of [Calderon-Juarez, Gonzalez-Gomez, Echeverria and Lerma (2023)](https://doi.org/10.1038/s41598-023-40385-1)
on [Autonomic Aging](https://physionet.org/content/autonomic-aging-cardiovascular/1.0.0/) version 1.0.0,
resting ECG of 1121 healthy volunteers.

| Claim | Outcome |
|---|---|
| The share of women differs across age groups | Reproduced |
| Mean BMI per age group and sex | Reproduced |
| A surrogate and its recurrence plot resemble the original | Blocked: methods underspecified |
| Mean HR of the older groups does not differ from 18-29 years | Reproduced |
| SDNN and RMSSD are lower after 30 years | Partially reproduced |
| Few sex differences in the linear indices | Partially reproduced |
| Age has an effect on all six indices | Partially reproduced |
| Sex has an effect on LF/HF, DET and LAM only | Reproduced |
| No interaction of age and sex | Not reproduced |
| Few differences in DET | Partially reproduced |
| LAM is higher at 40-69 years | Partially reproduced |
| LAM is higher in men, except at 50-59 years | Reproduced |
| More nonlinear series in women | Reproduced |
| Fewer nonlinear series after 30 years | Not reproduced (partially under three of five random draws) |
| Lower BMI in subjects with nonlinear series | Partially reproduced (reproduced under two of five random draws) |
| Lower HR in subjects with nonlinear series | Reproduced |
| With DET, nonlinearity is less likely with age | Reproduced (partially under one of five random draws) |
| With DET, less likely with higher BMI and HR | Partially reproduced |
| More likely in women | Reproduced |
| With LAM, less likely with age except at 40-49 years | Partially reproduced (not reproduced under one of five random draws) |
| With LAM, no association with BMI and HR | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

All outcomes but the two on Table 1 and the blocked one rest on assumptions, because the paper does not give
the rule for clean segments, the direction of the surrogate test or several settings of the recurrence plots.
The notebooks show the result under each alternative. A Theiler window equal to the delay, as in the authors'
earlier study, would change three outcomes (few differences in DET, the effect of sex, lower BMI); the criterion sets it to 1. The authors' earlier study
(doi:10.3389/fphys.2022.807250) and Keylock (2010, doi:10.5194/npg-17-615-2010) supplied most of the choices.

Four outcomes change with the random draw of the surrogates: fewer nonlinear series after 30 years, lower BMI, and
the two on nonlinearity and age in the regression. The outcome given is the one under the claim's own seed.

Checks made on the data: SHA-256 of every file, signal lengths and sampling rates against the headers and the
subject table, recordings deposited twice, and R waves against the second ECG channel and the blood pressure
pulse. Two subjects of 70+ years that the segment rule keeps have an abnormal rhythm, 0505 an irregular one and 0686 early beats throughout,
and every claim is also computed without them. Two recordings are each deposited as two subjects of opposite sex (0093 with 0157, 0467 with 0704), and
record 0400 has no signal.

The attempt record is [`attempts/calderon-juarez-2023-01.yaml`](../../attempts/calderon-juarez-2023-01.yaml).

- `reproduce_calderon_juarez_2023.ipynb`: the analysis. It takes about 45 minutes on 4 CPUs, most of it making
  surrogates.
- `surrogate_variants.ipynb`: the surrogate tests on the 3 Hz series and with PWIAAFT, which decide no outcome. It takes
  about 30 minutes.
- `hrv_aging.py`: loading, R waves, segments, linear indices, recurrence plots, GWR surrogates and statistics.
  Other notebooks on this dataset can import it.
