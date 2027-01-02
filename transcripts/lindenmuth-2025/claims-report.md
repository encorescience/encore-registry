I wrote `claims/lindenmuth-2025.yaml` with 35 claims. All 33 quotes and 97 p-values and interval bounds check out against the main text plus the supplement.

**Running the check:** four supplement claims (the `supp-` ones) carry quotes, and some values, found only in the supplement. That file is a `.docx` the checker cannot read, so I extracted its text to a temporary file and passed both. With the main text alone, the checker reports those four quotes and 15 supplement values as not found.

**Text read**
- I read the PubMed Central full text (PMC12752472), with Methods and Table 1, and the supplement (baseline-covariate models and growth curves).
- The paper links no code.
- Of the dataset I saw only its archive title, "ROI Dataset".

**Counts**

| | Claims |
|---|---|
| Total | 35 |
| With a quote | 33 |
| Marked `inferred` (Table 1 correlations) | 2 |
| With statistics | 33 |
| With a criterion | 35 |
| With expected values | 14 |

**Details the paper leaves open, with the readings named**
1. **Interaction value:** the interference minus neutral contrast, or one interaction term.
2. **Two insula spheres:** averaged, or one combined mask.
3. **Region summary:** mean, or first eigenvariate.
4. **Composite with one time point missing:** keep the one value, or drop the participant. The printed t(114) implies 115 participants had both.
5. **Depression scale in the models:** raw sum, or T-score. The Table 1 scale cannot give the printed coefficients.
6. **Maltreatment score for a period:** maximum, mean or sum over its years.
7. **Two-indicator neglect factors:** equal loadings, or equal residual variances. The factor score method is also unstated; I used a standard choice.
8. **When maltreatment counts as "occurring":** any score above 0, or the instrument's cutoff. Sexual abuse at ages 1 to 5 is either counted or not.
9. **Missing predictors:** kept in the likelihood, or dropped.
10. **Standard errors:** maximum likelihood, or bootstrap.
11. **Single-claim details:**
    - correlation method
    - race coding
    - where income enters the models
    - how baseline covariates enter, and which measure they use
    - the meaning of "marginally"
    - the meaning of "best fit"

The path structure is not written out in the paper. I worked it out from the printed degrees of freedom, and the file says so.

**Missing from the paper**
- The standardized estimates in Figures 2 to 5 were not available, because there was no PDF. No claim rests on them.
- The paper does not give the sample size of the path models, a maltreatment cutoff, the baseline symptom measure, or the indirect effects of adolescent abuse.

**Inconsistencies in the paper, noted in the file**
- The connectivity means differ between the Results and Table 1.
- An effect with p = .052 is called significant.
- A fit index (CFI) is printed as 1.86, above its maximum of 1.
- In the supplement, one standard error does not match its p-value, and two different models share the same fit values.

The supplement's conditional growth models have no claim, because the authors did not interpret them.
