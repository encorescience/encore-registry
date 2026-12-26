# Kotrschal, Corral-Lopez & Kolm (2019) from figshare 8052488

Tests the findings of [Kotrschal et al. (2019)](https://doi.org/10.1098/rsbl.2019.0137) on
[FIGSHARE:8052488](https://doi.org/10.6084/m9.figshare.8052488.v1), version 1, which holds the
lifespans of 58 guppies from three large-brained and three small-brained selection lines.

| Claim | Outcome |
|---|---|
| Large-brained fish have a higher hazard of death (coefficient 0.544, s.e. 0.196) | Partially reproduced |
| Small-brained fish live 22% longer | Reproduced |
| Mean lifespans of 1044 and 1274 days | Reproduced |
| The difference is seen in all three replicates | Reproduced |
| Males and females do not differ in lifespan | Reproduced |
| The effect of selection is similar in both sexes | Reproduced |
| Mean lifespan of all fish of about 1152 days | Reproduced |
| The last survivor was a small-brained male of 1952 days | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The higher hazard in large-brained fish is significant here too (p = 0.004), but the coefficient is
0.841 (s.e. 0.292), outside the tolerance around the paper's. The standard error in the paper's Table 1
is smaller than 58 deaths allow for a covariate coded 0 and 1. A likely explanation is that regime and sex were
coded as ordered factors, which puts the coefficient here close to the paper's. The paper does not state
the coding, so this does not change the outcome.

Checks made on the data: the file's MD5 against the archive's list, the number of fish per line and
sex, missing and repeated IDs, the range of lifespans, tied lifespans, and the key against the codes. The
Cox regression was checked against statsmodels without random effects, and against the R package coxme with
them. Proportional hazards were tested. The meaning of sex code 0 (female) is assumed, as the file's key does
not define it. Every lifespan is taken as a death, as the file has no censoring column and the paper reports
the death of the last fish.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/kotrschal-2019-01.yaml`](../../attempts/kotrschal-2019-01.yaml).

- `reproduce_kotrschal_2019.ipynb`: the analysis. `tools/entry.py run` timed it at 49 s on a
  GitHub Actions runner, part of it to install R.
- `guppy_lifespan.py`: loading the file, and a mixed-effects Cox regression by the method of the R
  package coxme.
- `coxme_fits.R`: the same models fitted by coxme, and the tests of proportional hazards.
- `r-environment.txt`: the R packages, from conda-forge, each pinned by its MD5.
