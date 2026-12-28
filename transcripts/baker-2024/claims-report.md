I've written `claims/baker-2024.yaml`. The quote checker reports 19 claims, 19 quotes, 0 statistical values and 0 problems. Nothing was committed.

**Text read.** The version of record from Europe PMC (PMC11556357, open-access JATS). It has the main text, Methods, Table 1, the figure legends and the Appendix legends (Figures A1 to A3). There is no separate supplement and no PDF was supplied, so none was opened. The text drops the square-root sign: "( 2 to 2)" in the paper should read "√2 to 2"; the paper's own source file confirms this.

**Code read.** The repository linked from the OSF project, `bakerdh/colourdippers`, at commit `ae68dfaf` (2025-01-03). Its `manuscript.qmd` runs every analysis and prints every number in the text, so the opening comment records what it settles, including:
- how the psychometric functions are fitted and slopes converted;
- that thresholds and slopes are averaged across participants in dB;
- the exact formulas behind the summation, facilitation and regression numbers;
- the simplex fitting procedure;
- the Stan model, its priors, and that Table 1's Bayesian values are estimates of the group-level means.

**Claims.** 19 findings, all with quotes and none inferred. 13 have expected values; 18 have criteria (the one without is `fig4bc-chromatic-dichoptic-masking`, settled by its expected values alone). None has statistics, because the paper reports no tests or intervals with numbers. The claims cover:
- **Experiment 1:** binocular summation, dipper shape, facilitation and handle slopes, dichoptic masking slopes, psychometric slopes.
- **Experiment 2:** the pattern of threshold elevation, and the slopes 3.42, 5.38 and 2.83.
- **Experiment 3:** the disc dippers, summation of 1.49, and the slopes.
- **Modelling:** the Table 1 simplex fits (fit errors and suppression weights), the S-(L+M) exponents, the Bayesian suppression weight, the range of the Stage 1 exponent, the one-participant note in the Discussion, the cross-pathway weights, and the model's predicted dip below 50% correct.
- **Also:** the isoluminance settings, and the trial counts, matched exactly because the code prints them as row counts of the data files.

**Details the paper leaves open, and the readings named:**
- **Which interval for "95% intervals" contain ω = 1:** highest-density or equal-tailed interval of the group-level mean ω.
- **MCMC sample count:** the Methods say over 1 million; the code uses 100,000. The Methods' figure is primary and the code's is a variant.
- **"Strongest facilitation":** the code fixes it at the third pedestal level; the largest drop over all pedestals is a variant.
- **"Converge" (monocular and binocular handles):** either the gap at the highest pedestal is smaller than at detection, or the two means lie within each other's ±1 SE error bars.
- **"Half-binocular above binocular across the full range":** all eight pedestals, or only the seven nonzero ones.
- **Which pedestals give "around β = 1.3", and the dichoptic range 4 < β < 8:** the highest pedestal alone, or the highest four.
- **Spread of the isoluminance settings:** range or standard deviation.
- **Ordering of threshold elevation in Experiment 2:** every cell must beat every other cell, or only the per-target maxima or means need to.
- **"Weakest between achromatic and S-(L+M)" suppression weights:** both of the two weights are below the other four, or their mean is.
- **Experiment 3 effect "largely due to one participant":** that participant's own ω in the model is lowest, or their dichoptic thresholds are lowest.
- **Simplex random starts:** the code sets no seed; a standard seed is used, which should not change the outcome.

**Missing from the text.** The nine threshold-elevation factors (Figure 5g) and nine slopes (Figure 5h) are printed only in the figure. Without a PDF they are not expected values, so that claim is judged on ordering alone. Nothing else a claim needed was missing.
