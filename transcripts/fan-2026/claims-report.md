I wrote `claims/fan-2026.yaml` and did not commit it. The quote checker passes it with 0 problems: every quote and every p-value was found in the text.

**Text read.** The version of record as served by Europe PMC (PMC13663908, open-access JATS): main text, figure legends and STAR Methods. The supplement is NIHMS2212249-supplement-1.pdf, and I read the legends of Figures S1 to S9 from its extracted text. I also read the paper's code: Zenodo doi:10.5281/zenodo.21826182, a snapshot of the GitHub repo at tag cell-reports-2026, commit 050df40. I did not open its `Data/` folder.

**Claims.** There are 41 claims and all 41 have quotes. 16 claims carry statistics, with 54 recorded values in total. 4 claims have expected values (modulated-neuron shares and counts, the 1.55-fold dynamic range, the odds ratios and modulation-type counts). Every claim has a criterion. The shared methods are written once in the opening comment as M1 to M8, each tied to the Methods section or code file it comes from, and the criteria cite them.

**Details the paper leaves open, and the readings named:**
- **PCA time points.** The Methods say "all baseline and 10-s post-delivery time points". Readings are all 151 aligned frames, or the 1 to 4 s baseline plus 0 to 10 s. The code's −1.0 to 4.9 s is a variant.
- **Methods and code disagree on three details.** The Methods are followed and the code's choice is named as a variant:
  - single-trial window: 1.5 to 4.5 s in the Methods, 1.4 to 4.4 s in the code;
  - modulation-type window: 1.5 to 4.5 s in the Methods, 1.0 to 4.5 s in the code;
  - lower bound on the multiplicative factor: 0 in the Methods, 0.1 in the code.
- **Cell selection.** The code combines the discriminative and responsive tests across conditions; a variant requires both in the same condition.
- **Pairwise distances (Figure S4).** The distance is read either along each condition's axis or as Euclidean distance in 6-PC space, and the test as one- or two-tailed. This is not in the code.
- **Common-axis test (Figure 2H).** The legend says two-way ANOVA, and its 88 error degrees of freedom fit that; the Methods say RM two-way ANOVA. Both are named.
- **Photometry epochs.** The paper does not say which 1-s epochs were used, nor why the stimulation factor has 2 degrees of freedom. Two readings are named.
- **Measures fixed here because the paper gives none:**
  - "consistently enhancing or suppressive" and "roughly balanced" (Figure 2B): threshold readings of 100%, 90% or 80% for consistency, and 40–60% or 35–65% for balance;
  - "largely orthogonal" shift (Figure 2E): the angle between the shift and the axes must fall between 60 and 120 degrees;
  - "more closely aligned with palatability order" after Procrustes: two readings;
  - "trend" in mixture dispersion: a ratio below 1 without p < 0.05.
- **A contradiction in the paper.** The Figure S9 title says the palatability and mixture axes rotated; the Results say the mixture and sucrose axes did. The claim follows the Results and reports the title's pattern as a variant.

**Missing from what I could read:**
- There is no main-text PDF, and the supplement PDF could not be rendered here (no PDF tools are installed). So I could not read values printed only inside panels: the permutation p-values, observed ratios and angles (Figures 2G, 3E, 3J, 4G/J/M, 5E/G/I, S3, S5, S9), the pairwise values of Figure S4, and the r and p of Figures 4F/I/L.
- The text of the Figure 4 legend is cut off at "versus log 2."
- The photometry data (Figures 1J, 5C) and the brief-access lick data (Figure S2) are not mentioned in the dataset's description, and the Zenodo code deposit lists only the miniscope files. Those three claims may be untestable.
