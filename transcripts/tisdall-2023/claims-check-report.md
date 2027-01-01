`claims/tisdall-2023.yaml` is **ready for an attempt**. I corrected it and added the `checks` entry; nothing was committed.

**Checker result**
- **Paper text only:** `38 claims, 38 quotes, 10 statistical values, 5 problems`. All five are `figb5-*` quotes, which come from the supplement, and that is supplied only as a PDF.
- **With the supplement's extracted text added:** `38 claims, 38 quotes, 10 statistical values, 0 problems`.

I also read the five OSF scripts, Figures B5 and B6, and Figure 6 in the authors' preprint. I did not open any data.

**Changes, by claim**
- **Delay discounting model (opening comment):** I added a third reading, one model with both pairs of regressors. It is the only one that fits both the Methods and the Supplement.
- **`figb5-delay-no-difference`, `fig6-no-age-effect-immediacy`, `-nacc-dd`, `-thalamus`:** the deciding readings were credited to the Methods, which don't describe them. I replaced them with the new model and with leaving the 4 v 6 week trials unmodelled.
- **`tableb1-risk-taking-no-difference`, `fig5-age-no-association`, `fig6-no-age-effect-bart-pumps`:** these claims of absence did not say which reading decides, and now they do. The last one's source now also cites Table 1.
- **`figb5-bart-average-map`, `figb5-bart-parametric-map`:** some of the paper's region names are not labels in the atlas it cites. The labels to use are now stated as a standard choice.
- **`figb5-immediacy-map`, `figb5-delay-no-difference`:** they now say that Figure B5 shows uncorrected maps, so the corrected result is only in the text.
- **`fig5-behaviour-converges-within-task`:** "uncorrelated" is now "not, or negatively, correlated", as the paper says.
- **`fig6-age-mpfc-linear-exponential`:** the paper contradicts itself on the sign. Figure 6 confirms the negative sign the file already used.
- **`fig6-outcome-matters-more-than-covariates`:** I restored the paper's "potentially".

**Still open**
- The mean earnings of 7.00 CHF on linear balloons do not follow from the stated 0.05 CHF per pump.
- The first-level brain models are not in the shared code, so outcomes that depend on those choices rest on assumptions.
- For the parametric effect in ventromedial prefrontal cortex, the Supplement's text suggests an increase but Figure B5 shows a decrease. The claim accepts either.
- The missing age effect on anterior insula for the delay contrast has no claim of its own, because the paper never names it. Two broader claims cover it.
