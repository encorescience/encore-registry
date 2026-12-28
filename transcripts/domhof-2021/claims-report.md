I've written `claims/domhof-2021.yaml`. The quote checker reports 28 claims, 28 quotes, 2 statistical values and 0 problems. Nothing is committed.

**Text read**
- **Main text:** the version of record, open-access JATS from Europe PMC (PMC8567834), with the Methods, figure legends and Tables 1 and 2.
- **Supplements:** all three, extracted from their PDFs: s001 (Data Sheet), s002 (Supplementary Method) and s003 (Supplementary Results, Figures S1 to S10).
- **Code:** the paper's repository, `jugit.fz-juelich.de/inm7/public/parcellation-modelling`, at commit 92db808. Where the Methods are silent, the code settled the metric definitions, the removal of matrix diagonals, how the medians are taken, the PCA and regression, and the significance bound for Figure 7A. The header comment lists each of these.

**Claims**
- **Counts:** 28 in total: 27 findings and 1 link (the parcel counts of Table 1). Every claim has a quote.
- **Statistics:** recorded on 2 claims, both from Figure 7A (two-sided p < 0.05, Bonferroni corrected). The paper reports no other tests.
- **Expected values:** on 8 claims: the parcel counts; the SC degree shape range of 1.1 to 8.1; R² = 0.88 between the two models; principal component variance of 48% and 35%; variance explained of 19% and 49% with one component and 77% and 81% with two; and the model difference of about 20%.
- **Criteria:** all 28 claims have one.
- **Datasets:** SC and PL claims rest on `ebrains-3pmm-fpw` only. FC and model claims list both datasets.

**Details the paper leaves open, and the readings named**
- **Empirical FC source:** the deposited FC matrices, or FC recomputed from the BOLD signals in F9DP-WCQ.
- **Median for the goodness-of-fit:** over 800 subject-session values (the Figure 7 code), or over 1000 values that include the concatenated FC (the Figure 6 code).
- **Top atlases in Figure 6A:** the names and the indices in the text disagree with Table 1. One reading takes atlases 1, 15, 16 and 17 by name; the other takes 1, 16, 17 and 18 by index.
- **Figure 5 vectors for FC metrics:** 800 subject-session values, or 200 per-subject means.
- **Gamma against Gaussian fit:** fitted on the subjects pooled (as the Data Sheet does) or per subject. The Gaussian fit is not in the code, so scipy's `norm.fit` is a standard choice.
- **Undefined words:** "moderate", "many", "low", "practically none", "approximately the same" and "no general pattern" have no number in the paper. I fixed thresholds for them and marked each one as fixed by me, not by the paper.
- **Random elements:** the Louvain node order and the model noise seed. The code's settings are used (seed 1).

**Missing from the paper or the data**
- **Values shown only in figures:** the R² values of Figures 4, 9 and 10 and the bars of Figure 8A could not be read. There is no main-text PDF, and the supplement PDFs contain only figure legends. Those claims carry the text's statements and criteria, without numbers.
- **Simulation outputs:** the simulated FCs and goodness-of-fit values are in neither dataset. The code's ReadMe says they are "on request". Every model claim needs the simulations rerun with the paper's code: 19 parcellations × 200 subjects × 4 sessions × 2 models, each a grid of 3072 points.
- **Dataset versions:** 3PMM-FPW is v1.2, while the paper cites v1 (doi:10.25493/81EV-ZVT), so the files may differ in detail. Both datasets also hold a twentieth parcellation that the paper does not use.
