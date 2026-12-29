I wrote `claims/campbell-2023.yaml`. The checker found every quote and statistical value in the text and reported 0 problems.

**Text read**
- I read the full text as served by PubMed Central (PMC11104413), including the Methods and figure legends. I also read the supplement PDF (Table S1 and Figure S1).
- **Code not read:** the paper says its code is only in ds004595, whose files I may not open.

**Claims:** 25 in total.

| Field | Claims |
|---|---|
| Quote | 24 |
| `inferred` (response times, read from Figure S1C and S1D) | 1 |
| Statistics | 21 |
| Expected values | 17 |
| Criterion | 25 |

**Details the paper leaves open, with the readings named**
- **Cue type:** that of the inserted image, or that of the chosen image.
- **Choice measure:**
  - Outcome in probability units or standardised.
  - Denominator of responded trials or all trials.
  - Tied alternatives left out, ranked by observed reward, or either counted as best.
- **Model p-values:** t or normal distribution. Factor coding is not given: treatment coding is used, with both reference groups run for the BONUS by P3a interaction.
- **POMDP model:**
  - Alcohol and non-alcohol weights fitted jointly or separately.
  - Discount factor, horizon, novelty rate, choice rule and fitting are not given. They must come from the deposited code or the cited papers.
  - Two readings of what "correlated with choice behavior" compares.
- **EEG:**
  - Pre-insertion trial as the one before the insertion, or the insertion trial itself.
  - Baseline of -500 to 0 ms or -200 to 0 ms.
  - Outlier variables and units, and amplitude scaling, each have two readings.
  - Rejected electrodes, epochs and ICA components are not listed.
- **Paired comparisons:** the text and legends differ for the P3a contrasts on choice and on IEV. Both contrasts are named.
- **Group and rating tests:** not named, so t-test or Mann-Whitney. The ratings by AUDIT correlation is one-sided or two-sided.
- **P3b null result (b = -0.045):** the coefficient is not identified. I read it as the three-way interaction.

**Missing or inconsistent in the paper**
- **BONUS by P3a in hazardous drinkers:** b = 0.04, SE = 0.037 and p = 0.003 cannot all be right, so that claim has no expected value.
- **Ratings by AUDIT:** rho = 0.34 with p = 0.041 fits only a one-sided test.
- **Figure 2B:** the group differences of 0.208 look large beside Figure S1A and S1B.
- **No printed values:** the IEV null result and the BONUS by P3b model have none.
- **Figures 1 to 5:** the images were not supplied. No expected value needs them, but I could not check their axis scales.
- **P3 amplitudes:** the abstract says they did not differ between groups for non-alcohol cues, but the Results report no such test, so I made no claim.
