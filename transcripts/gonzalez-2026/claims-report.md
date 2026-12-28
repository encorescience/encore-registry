I wrote `claims/gonzalez-2026.yaml` and did not commit it. The quote checker reports 37 claims, 37 quotes, 22 statistical values and 0 problems.

**Text read.** I read the accepted author manuscript from PubMed Central (PMC13317024): main text, Methods, the legends of Figures 1 to 5 and of Extended Data Figures 1 to 20, and the data and code statements. There was no PDF, so I read no figure image. I also read the code repository the paper links to (github.com/joaqgonzar/pCCA-Hippocampus at commit ff57929) and the `partial_CCA` 0.1.0 package it installs.

**Claims.**
- **Quotes:** all 37 claims have one.
- **Statistics:** 18 claims have them. Most p-values are bounds such as "< 0.05" because the exact values are printed only on the figures. Exact values are recorded for the four pre-sleep one-sample t-tests, and the bound is "< 1e-20" for the Fig. 1e correlations.
- **Expected values:** 4 claims have them: the cell counts, R = 0.46 (Fig. 2c), R = 0.215 (Extended Data Fig. 13) and the t values.
- **Criteria:** every claim has one.
- **Data elsewhere:** the 2 claims on the Allen visual coding data are marked `data: elsewhere`.

**Details the paper or its code settles.** pCCA is fitted on maze time bins where speed is above 2.5 cm/s. The pCCA ridge is 1e-3. The third region is used as the conditioning set. The surrogate test circularly shifts the first population. Principal angles are computed after a QR step. Sleep subspaces are projected using activity z-scored within the sleep epoch.

**Details left open, with the readings named.**
- **Smoothing kernel:** 2.5 ms standard deviation (Results and code, the main reading) or 10 ms (Methods, a variant).
- **Conditioning set for the four-region SiNAPS recordings:** all other regions together, or one region.
- **Weight magnitude:** largest absolute weight (Fig. 1e legend), or the absolute value of the largest signed weight (code, a variant).
- **Which subspace supplies each region's weights:** for the Gini coefficient, and for CA1 in the member analyses.
- **Within-subspace angle reference:** the complementary half, the whole session, or first against second half. Fig. 1g pools 13 sessions, but 15 are described.
- **Lag asymmetry measure and lag range** for the time-lagged analysis.
- **RNN:** which inputs and targets; 500 epochs (Methods) or 200 steps (Fig. 1i legend); sequence length; the "partially aligned" initialisation.
- **Fig. 2c:** one weight magnitude per cell and subspace, or one per cell.
- **Fig. 2d:** how trials are split into halves. The test behind "indistinguishable from multiunit activity" is not named.
- **Bursts:** ISI under 6 ms (Results) or 9 ms (Methods). The burst index is not defined.
- **Fig. 3c:** which direction along the probe shank counts as "deep" in each region.
- **Manifold analyses:** UMAP hyperparameters (taken from a cited paper not in the text) and structure-index settings; I used standard choices, recorded as assumptions.
- **Replay:** all candidate events or only those overlapping ripples; high and low correlation split at the median or at quartiles.
- **Cross-correlograms:** whole sleep sessions or NREM only.
- **Fig. 5b:** 10 sessions for CA1-CA3 against 12 for CA1-RSC.
- **Odor specificity index:** not defined. I named two readings, and the author may block this claim as underspecified.

**Missing or inconsistent in the paper.**
- **Figure values:** with no figure images, panel p-values, medians and dimensionality could not be recorded.
- **Supplementary Table 1:** not in the text; no claim needed it.
- **Remapping between mazes (Extended Data Fig. 8b,c):** I gave it no claim, because the text does not say which way the comparison against the surrogate goes.
- **Most analysis code:** the repository has no code for the Gini coefficient, within-subspace angles, RNN, UMAP, peer prediction, replay, cross-correlograms, odor or Allen analyses.
- **Contradiction:** the text says pre-maze correlations are not different from zero, yet prints P = 0.001 for CA1-CA3 during ripples. The claim follows the printed statistics.
- **Legend cross-references:** the Fig. 3a and Fig. 5b legends point to the wrong Extended Data figures. This is noted in the opening comment.
