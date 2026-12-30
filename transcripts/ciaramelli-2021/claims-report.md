I wrote `claims/ciaramelli-2021.yaml`. The quote checker passes with 0 problems.

**Text read:** the version of record (eLife, PMC8331177, from Europe PMC). That covers the main text, the Materials and methods, Tables 1 and 2, the figure legends and Appendix 1 (patient recruitment, how future thinking was assessed, and the testing-site control analysis). There was no PDF, and none was needed: the text prints every statistic the figures support. The source-data files, including Source data 1 ("Statistical analyses"), were not supplied, but no claim depends on a number found only in them. The paper links no code; its analyses were run in Statistica and JASP.

**Claims:** 20, all with quotes and all with criteria. 16 carry statistics, 44 entries in all.
- **Sample:** the patient and control groups are matched on age, education and sex.
- **Curve fits:** fits of the hyperbolic discounting formula, SV = 1/(1+kD), describe the EFT (episodic future thinking) condition worse than the Standard condition.
- **Non-monotonic curves:** patients' curves in the EFT condition do not always decrease with delay.
- **Area-under-curve ANOVA:**
  - main effect of reward size;
  - a Group by reward-size interaction;
  - controls show a size effect, patients do not (a claim of absence);
  - patients discount large rewards more steeply than controls;
  - no group difference for small rewards (absence);
  - main effect of Condition (EFT reduces discounting);
  - no Group by Condition interaction and no other effects (absence).
- **Bayes factors:** 0.738 for the EFT effect and 11.52 for the size effect. They are recorded as expected values with no statistics entry, because the paper reports no p-value for them.
- **Patients with lateral prefrontal damage:** the results with those 4 patients excluded, and a confined-versus-lateral t-test.
- **Inconsistent preferences:** a Group by Condition interaction (patients make more in the EFT condition only).
- **Testing site:** adding site as a factor changes nothing.
- **Future-thinking ability:** patients produce fewer episodic details on the cue-word test, in the Italian and in the Canadian sample.
- **Lesion overlap:** largest in Brodmann areas 11, 10 and 32.

**Details the paper leaves open, with the readings named:**
- **Delays in days** for the hyperbolic fit: 30/365-day months and years, or 30.44/365.25.
- **R2 of the nonlinear fit:** 1 − SSres/SStot, or the squared correlation of fitted and observed values (k ≥ 0 in both).
- **First point of the area-under-curve:** include the point at delay 0 with value 1 (the standard method of Myerson et al., 2001), or start at 1 week. Converting 1 week to months is a standard choice that cannot change the outcome.
- **Fisher post hoc tests:** Fisher LSD on the ANOVA's error terms, or uncorrected paired and independent t-tests.
- **Site-control ANOVA:** type III or type II sums of squares, and least-squares or raw means. Its patient means (0.37 vs 0.35) differ from the raw means of the main analysis.
- **JASP prior:** Cauchy scale 0.707 (the JASP default) or 1.
- **Inconsistent-preference counts:** averaged over the two reward sizes, or summed.

Two details are settled by the paper's own numbers. "Collapsing across" conditions means averaging: the controls' 0.14 equals 0.53 − 0.39. And the sex test is a chi-square without continuity correction: I recomputed it from the counts and got 2.12.

**Missing from the paper:**
- **The four patients with lateral prefrontal damage are not named.** Two claims depend on knowing which they are, so they are blocked unless the dataset identifies them.
- **Some claims need data the dataset may lack:** each participant's testing site, the cue-word test scores of the Italian and Canadian control groups (these come from earlier studies and are not the 41 controls of this task), and the lesion maps. Whether the dataset holds them is for the author to find.

Untracked files I did not create (shell config files, `.idea`, `.vscode`, `scripts`, `.mcp.json`) are in the working tree. I left them alone.
