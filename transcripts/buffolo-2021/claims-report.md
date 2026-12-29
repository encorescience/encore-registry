I wrote `claims/buffolo-2021.yaml` with 42 claims. `tools/claims_check.py` finds 0 problems. Nothing is committed.

**Text read**
- **Main text:** the version of record (Europe PMC JATS, PMC7884694), including the Methods and legends, plus the supplement docx (Supplementary Figures 1 to 3 with legends).
- **Figures:** the significance marks are printed only in the figures, and `paper/` holds no PDF. I read Figures 1 to 6 from the article PDF in PMC's public open-access bucket, after Springer returned a 503 error and Europe PMC a 403.
- **Correction:** the 2023 correction (doi:10.1038/s41419-023-05805-0) changes only the funding statement.
- **Code and dataset:** the paper links no analysis code. Of the dataset I read only the Zenodo title and description.

**Counts**
- **Quotes:** 41 claims have one. The other, unchanged REST protein in N2a cells (Figure 1a), is `inferred` from the figure.
- **Statistics:** 36 claims have them, 45 entries in all. The other six have no printed mark or p-value.
- **Criteria:** all 42 claims have one.
- **Expected values:** none, because the paper prints no means, effect sizes or exact p-values.

**Details the paper leaves open, and the readings named**
- **Test per panel, Figure 1:** t test or Mann-Whitney (exact or approximate). The Methods' normality rule is the best-supported choice.
- **Mann-Whitney p, Figure 2d:** exact, or normal approximation with or without continuity correction. With 3 against 3, an exact two-tailed test cannot go below p = 0.1, yet the figure marks p < 0.05.
- **ANOVA in Figure 3a to 3d:** Bonferroni against control only or all pairs, with control replicates as deposited or set to 1.
- **ANOVA in Figures 5 and 6:** Bonferroni over all six pairs, the three comparisons discussed, or within factor levels.
- **qPCR from Ct values:** mean Ct of the reference genes, or each gene alone.
- **β-catenin in the nuclear fraction, Figure 4b:** undivided, or divided by Lamin B1.
- **"To a lesser extent", Figure 6:** absolute or percentage increase.

**Missing from the paper**

These matter only if the dataset holds raw images or traces without per-sample values. No reading could be named for them:
- the densitometry and nuclear-signal methods
- the mPSC detection threshold and recording length
- the calcium baseline
- any measure of Iba1 (Figure 2c is an example image only)

**Oddities recorded in the criteria**
- The control bar for REST4 mRNA in Figure 1f looks lower than the mean of its points.
- The Figure 6b legend says "inhibitory" for excitatory synapses.
- Figure 4b also marks a cytosolic β-catenin increase that the text does not mention.
