I wrote `claims/mongin-2022.yaml`. The quote checker passes with 0 problems. Nothing is committed.

**Text read**
- **Paper:** the version of record, open access, from Europe PMC (PMC9439241, JATS flattened to text): main text, Methods, Tables 1 to 3 and the figure legends.
- **Supplements:** s002 is the PLOS inclusivity questionnaire and s003/s004 are the review and response letters. None of them holds results.
- **Figures:** no PDF was supplied. I read Fig 4 and S1 Fig from the TIFFs in the paper's code repository.
- **Code:** https://gitlab.com/dmongin/scientific_articles, folder `decrease_HRV_effort`, commit 823d02fa (R scripts for cleaning, doremi detrending, the model fits, the sensitivity analysis, and the figures and tables).

**Claims**
- 19 claims, 15 with quotes. The other 4 are marked `inferred`: Table 1 values, Table 3 peak HR, Table 3 HRR, and S1 Fig.
- 10 claims record statistics, 17 entries in all.
- All 19 have a criterion, and all use the dataset alone.
- Coverage: cohort descriptives, cleaning fractions, RR count, detrending R2, number of SDRR windows, model comparison by AIC/BIC (Table 2), the Fig 3 alignment, the pooled model 1 coefficients (b = 1325 ms, τ = 19.6 beats/min), τ against VO2max, MAP, PVT1, PVT2, peak HR and HRR, b with no linear correlation, b by rank correlation, the males-only correlations, Fig 4 sensitivity and S1 Fig.

**Details left open, with the readings named**
- **Windows in each participant's fit:** the code excludes recovery (pre-effort and effort only); the Discussion implies all windows are used.
- **VO2max:** absolute, which is what the code correlates, or per kg, which is the unit in Table 1. The Methods' 5-breath average is shown as a variant.
- **MAP:** the maximum power recorded (code) or the last completed step (Methods).
- **Peak HR:** a 100-beat rolling mean (code) or a 5-breath average (Methods).
- **R2 of the detrending:** R2 of the HR fit as doremi reports it, or of RR. The code does not print it.
- **RR count:** raw, or after cleaning.
- **Cleaning step 3:** the code's 15 passes, or the single pass the Methods describe.
- **Fig 3 alignment:** the paper judges it by eye. The readings are the figure alone, or the residuals of pre-effort and recovery windows compared between models.
- **Males-only analysis:** not in the code. Pearson or Spearman, and 10 or 12 males (see below).
- **Fig 4:** the committed `sensibility.R` never computes τ, although `figures_table.R` selects it. I used τ and show the rate `a` as a variant. "Most window sizes" is read from the repository image, where 22 of 26 sizes above 50 are significant.

**Inconsistencies in the paper**
- **Sex count:** the Methods say 10 males; Table 1 says 12. The males-only p-values fit 12 better.
- **τ against VO2max:** the abstract gives p = 0.006; Table 3 and the Results give 0.009.
- **IQR of SDRR windows per participant:** the later Results sentence prints it garbled, and the response letter gives 19 to 28 instead of 19 to 26.
- **Equation 1:** garbled in the text. The code defines HR as 60000/RR.

**Missing**
- Nothing the claims need. The figures came from the code repository because no PDF was supplied.
- S1 Fig states no finding in the text, so that claim is my reading of the image.
- The doremi version used for detrending is not pinned in the code.
