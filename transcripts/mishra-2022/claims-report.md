I wrote `claims/mishra-2022.yaml` with 15 claims. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- I read the version of record from PubMed Central (PMC9220998): main text, Methods, figure legends and Appendix A. The paper has no supplement.
- The paper links no analysis code. Reference 47, cited for the manual rejection sheet, is the dataset itself, so I did not open it. The OSF link holds the film clips.
- No PDF was supplied and I could not fetch the figure images. Figures 3 to 6 were read from their legends and the text only.

**Counts**

| Item | Claims (of 15) |
|---|---|
| Quote | 15 |
| Criterion | 15 |
| Expected values | 10 |
| Statistics | 9 (13 p-values and interval bounds from p, plus 4 intervals) |

Two claims are of absence: no interaction with familiarity in the parietooccipital regions when predicting arousal.

**Details the paper leaves open, with the readings named**
- **Scale of power and familiarity:** raw, power standardized only, or everything standardized. The text says "unstandardized", while the figure legends say "standardized". Units and FFT normalization are not given.
- **Pooling electrodes in a region:** average the power, or average the signal first.
- **The three deleted ECG recordings:** three participants, or three segments or trials. All 40 subjects are still counted.
- **Removed channels:** left out, or interpolated. The automatic rejection rule, the ICA algorithm and the eye-blink rule are not named, so the rejection rule will be the author's assumption, shown beside a run with manual rejection only.
- **Other terms in the lower-order models:** this affects the ECG main effect and three of the arousal results. Readings run from the full model down to reduced ones.
- **Values drawn in Figures 4 and 5:** familiarity at the scale ends or at ±1 SD, and power at ±1 SD or at the observed extremes.
- **Trial count:** the 235 trials are counted before or after artefact losses.
- **Stimulus variance check:** the four Figure 4 models, or all 30 models.

**Inconsistencies in the paper, noted in the file**
- **F and p disagree in two interactions:** F = 3.58 and 3.82 give p of about 0.060 and 0.052, not the printed 0.043 and 0.045. Those criteria allow a partial outcome when F matches but p is not below 0.05.
- **Odds do not match the coefficients:** none of the four printed odds equals exp(β). β agrees with its SE, z and interval, so β is what is matched.
- **REML for the logistic model:** the paper names it, but `lme4` does not offer it for that model, so the criteria use maximum likelihood.
- **Significance level:** the paper states no alpha and no correction for multiple tests. The criteria use an uncorrected p < 0.05.

**Missing from the paper:** analysis code, the full fixed-effect formulas and the automatic channel-rejection rule. The images of Figures 4 to 6 would help settle the drawn values.
