# Garavaglia et al. (2021) from PhysioNet rr-interval-healthy-subjects

Tests the findings of [Garavaglia et al. (2021)](https://doi.org/10.1371/journal.pone.0255894) on
[PHYSIONET:rr-interval-healthy-subjects](https://physionet.org/content/rr-interval-healthy-subjects/1.0.0/), version 1.0.0,
which holds 147 RR interval series of healthy volunteers aged 1 month to 55 years, from Holter recordings meant to last 24 hours.
The series last 8.8 to 24.0 hours, 20 of them under 20 hours, and two of the 147 files are the same recording.

| Claim | Outcome |
|---|---|
| In the newly analysed series, which start at 1 month of age, the mean RR interval rises monotonically with age | Reproduced |
| In the newly analysed series SDRR, rMSSD and pNN50 change abruptly at about 12 years of age, from rising with age to falling with age | Partially reproduced |
| The mean RR interval follows one power law of age from 1 month to 99 years, <RR> = 505 x^0.122 (ms, x in years), an exponent of about 1/8 | Blocked: data missing |
| The scaling of the mean RR interval with age does not change through life, while those of SDRR, rMSSD and pNN50 change at 12 years | Blocked: data missing |
| The dependence of the mean RR interval on age is the same in males and females | Blocked: data missing |
| Below 12 years SDRR rises with age as a power law, 80 x^0.26 (ms, x in years) | Blocked: data missing |
| Above 12 years SDRR falls with age as a power law, 290 x^-0.20 (ms, x in years) | Blocked: data missing |
| Below 12 years rMSSD rises with age as a power law, 18.6 x^0.34 (ms, x in years) | Partially reproduced |
| Above 12 years rMSSD falls with age as a power law, 166 x^-0.46 (ms, x in years) | Blocked: data missing |
| Below 12 years pNN50 rises with age as a power law, 0.037 x^0.78 (as a fraction, x in years) | Reproduced |
| Above 12 years pNN50 falls with age as a power law, 5 x^-1.1 (as a fraction, x in years) | Blocked: data missing |
| Of the ages tried as the cut between two linear fits of SDRR (log-log), 12 years gives the best fits on both sides | Blocked: data missing |
| For SDRR, rMSSD and pNN50, two power laws split at 12 years describe the data better than a quadratic fit over all ages | Blocked: data missing |
| Individual variation in SDRR, rMSSD and pNN50 is larger above 12 years than below, seen as low correlation with age. This continues when the genders are separated and is also observed in each of the studies pooled | Blocked: data missing |
| Below 12 years the time-domain indices SDRR, rMSSD and pNN50 do not depend on gender | Reproduced |
| Above 12 years the power law of SDRR differs slightly between males, 398 x^-0.28, and females, 229 x^-0.17 | Blocked: data missing |
| Above 12 years the power law of rMSSD differs slightly between males, 200 x^-0.54, and females, 160 x^-0.45 | Blocked: data missing |
| Above 12 years the power law of pNN50 differs slightly between males, 12 x^-1.4, and females, 1.7 x^-0.8 (as fractions) | Blocked: data missing |
| The time-domain indices of the newly analysed series agree well with those of the earlier studies | Blocked: data missing |
| The spectral exponent beta depends non-monotonically on age, falling from 1 month to a minimum at around one year and rising afterwards | Reproduced (on an assumption) |
| The DFA exponent alpha1 (10 to 50 beats) depends non-monotonically on age, with a minimum at around one year | Partially reproduced (on an assumption) |
| The DFA exponent alpha2 (50 to 200 beats) depends non-monotonically on age, with a minimum at around one year | Reproduced |
| Beta, alpha1 and alpha2 increase towards the oldest ages | Partially reproduced (on an assumption) |
| The values of the DFA exponent alpha0 (5 to 10 beats) are widely dispersed | Reproduced |
| The low-frequency scale factors, beta and alpha2, do not depend on gender | Reproduced |
| The values of beta and of the alpha exponents agree reasonably with those of reference 34 | Blocked: data missing |
| The exponents of reference 35 change with age in a similar way to alpha0 and alpha1 but are more dispersed and fall more rapidly with age, to values close to 0.5 in young adults | Blocked: data missing |
| The high-frequency exponents alpha0 and alpha1 are very sensitive to the degree m of the DFA detrending polynomial. As m increases they deviate as the values of reference 35 do, with more dispersion and a faster decrease with age | Partially reproduced |
| Of the three DFA exponents, alpha2 is the one that correlates best with beta | Reproduced |
| The quotient q = beta/(2 alpha2 - 1) is close to 1, as the scaling relation requires, in people older than about 5 years, and deviates systematically from 1 at younger ages | Reproduced (on an assumption) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The blocked claims pool or compare with values the paper extracted from earlier studies, which are not public as data.
The notebook shows where they were looked for, and what the new series alone give for most of these claims.

Checks made on the data: SHA-256 of every file, ages and sexes against the archive's description and the paper's Table 2,
units and ranges, recording lengths, files against the table of people, and a search for recordings deposited twice. The
problems found are in the attempt record, [`attempts/garavaglia-2021-01.yaml`](../../attempts/garavaglia-2021-01.yaml), with
the reasons for each outcome.

- `reproduce_garavaglia_2021.ipynb`: the analysis. It takes about two to three minutes, of which reading the files takes about one.
- `rrv.py`: loading the series and the two PhysioNet comparison databases, the time-domain indices, DFA, beta and the
  fits over people. Other notebooks on this dataset can import it.
