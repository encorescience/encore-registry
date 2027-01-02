**Checker result:** `claims/mortazavi-2025.yaml: 87 claims, 80 quotes, 105 statistical values, 4 problems`

The 4 problems are values missing from the main text. I confirmed each by reading the supplement: 0.35 is in Table S5, and 0.022, 0.038 and 0.031 are in Table S9. All quotes match.

The supplement, article PDF and code came from the OSF project the paper links, with the same md5s as the file's header gives. The values printed only inside Figures 3, 4c and 5 are also right. I did not open any data.

## Changes by claim
- **fig5b to fig5f:** full reproduction also required a significant Spearman rho. The Figure 5 legend gives rho only as an effect-size aid, so the regression now decides and rho is reported.
- **fig5a to fig5f:** added n = 71 observations, from Tables S6 and S7. In fig5d I removed "one-tailed", which the paper does not say.
- **figs3a-orig-additional-clusters:** named the atlas label for dorsomedial prefrontal cortex, which was missing.
- **figs5b-gen2-whole-brain:** named the same label. Added spheres at the Table S2 peaks as a second reading for dorsomedial prefrontal cortex and MPFC.
- **rep-positive-skew-no-difference:** added the missing positive against negative skew test (t < 1.9, P > 0.7).
- **tables11-ains-debt-all-covariates (new):** the model with all covariates and the multiverse analysis had no claim. `tables10-ains-debt-robust` no longer cites Table S11.
- **tables12-hurdle-amount-of-debt:** now says that Table S13's z values (-1.97 and -1.80) fall outside the range the text gives, and that they do not decide.
- **Header:** the one-tailed reading of P = 0.46 is now marked as inferred. Added two printed P values that do not follow from their t (AIns skewness, and MPFC in generalization sample 1).

## Still open
- **AIns coordinate:** it is printed as y = -18. The figures support 18 mm anterior, and both readings stay.
- **Regression sample:** Tables S6 and S7 have 71 observations, while Figure 5 uses 75 subjects. The datasets alone can test only the 75.
- **figs8a-orig-choice-not-sensorimotor:** the text says visual and motor activity did not precede risky choice, but Table S1 lists such clusters. A failure to reproduce would agree with the paper's own table.
- **Methods the paper leaves out:** the left anterior cingulate region, how the VOI regression was cross-validated, and how voxels are ranked over folds. The criteria name readings for each.
- **Registry bounds:** some limits, such as the P range for "marginal", are the registry's own.

**Ready:** yes. The file is fit for an attempt, and the check entry says `ready: true`. Nothing was committed or pushed.
