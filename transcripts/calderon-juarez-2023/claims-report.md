I wrote `claims/calderon-juarez-2023.yaml`. The quote and schema checker reports 0 problems, and nothing is committed.

**Text read**
- I read the version of record as served by PubMed Central (PMC10425345), with its Methods and tables.
- I also read the supplement (MOESM1), which gives only the IAAFT and GWR surrogate algorithm steps.
- The paper links two third-party tools and no analysis code of its own:
  - **Keylock's surrogate code:** not read, because the page asked for a Google sign-in.
  - **CRP Toolbox:** the code needs registration, so I read only its public manual pages (`crqa`, `crp`, `mi`, `fnn`).
- I read the dataset's title and description only, not its data. The target listing I searched for the dataset's record also showed me the names, sizes and checksums of its first two files; I used nothing from them.

**Claims:** 21 in total.

| Field | Claims |
|---|---|
| Quote | 20 |
| Inferred (Table 1 BMI) | 1 |
| Statistics | 16 |
| Criterion | 21 |
| Expected values (Table 1) | 2 |

`fig2-surrogate-similarity` rests on one example judged by eye, so its criterion says to record it as `methods_underspecified`.

**Open details with readings named**
- **Surrogate test direction:** two-sided, above the surrogates, or below them. The paper's p < 0.05 is judged; the α of 0.01 it also names is a variant.
- **Surrogate embedding:** the original's delay and dimension, or re-estimated for each surrogate.
- **Recurrence input:** beat-by-beat RR series (best supported), or the 3 Hz resampled series.
- **Neighbour norm:** Euclidean or maximum.
- **Bonferroni family:** within each simple effect (15 for age, 1 for sex), or over all comparisons (30 and 6).
- **Logistic regression:** one joint model (best supported), or one per variable.
- **LAM sentence on "40–49 years, BMI and HR":** three non-significant terms (judged), or BMI and HR within that age group (variant).

**Open details with no reading in the paper**
- The wavelet filter, number of levels and IAAFT convergence rule are not given. All nine claims on Figures 5 to 7 rest on whatever is chosen.
- The R-wave detector, noise rule and beat-correction settings are not given.
- I filled these with named standard choices or defaults:
  - recurrence line lengths, Theiler window, mutual-information bins and false-neighbour settings
  - type of sums of squares and resampling interpolation
  - the rule when false neighbours never reach 0

The bounds for "few" and "partially reproduced" are mine, and the file says so.

**Missing from the paper as supplied**
- There is no PDF or figure image. The group means, significance marks, nonlinear percentages and odds ratios in Figures 3 to 7 could not be read, so those claims have no expected values. Supplying Figures 3 to 7 would fix this.
- The paper does not list the 71 excluded recordings.

**Inconsistencies in the paper**
- The Discussion says LAM values fall with age, while the Results say they rise. The file follows the Results.
- The Figure 2 legend names PWIAAFT where the Methods use GWR. The file follows the Methods and keeps PWIAAFT as a variant.
