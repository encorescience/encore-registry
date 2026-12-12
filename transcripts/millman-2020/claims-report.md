I wrote `claims/millman-2020.yaml`. The quote checker reports 31 claims, 30 quotes, 0 statistical values and 0 problems. Nothing was committed.

**What I read**
- **Paper:** the version of record (eLife, PMC7591255 as served by Europe PMC): main text, Methods, and all figure and figure-supplement legends. The paper has no separate supplement. There was no PDF.
- **Code:** github.com/AllenInstitute/Contrast_Analysis at c7ddda1, the commit archived at Software Heritage. I also read the one later commit, 2994d41 (Nov 2020, a month after the paper). Only that later commit contains the contrast-model fitting, the GLM, the running-speed decoder, the session list (`targeted_manifest.csv`) and the duplicate-cell list. Where only 2994d41 settles a detail, the file says so.

**Claims**
- **31 claims**, of which 30 have quotes. The one without is a link claim: it checks that the dandiset holds the VISp sessions in the code's session list (Vip 6 sessions / 3 mice, Sst 8 / 5, Cux2 7 / 4, Rorb 4 / 3, Rbp4 4 / 3, Ntsr1 6 / 4).
- **Coverage:** 16 claims on the Figure 2 tuning results and their supplements, 6 on Figure 3 (running), 4 on the Figure 4 GLM, and 6 on the Figure 5 network model.
- **Model claims:** they use no recorded data, so they are marked as data elsewhere, pointing to `SSN_flexible_size.py`.
- **Statistics: none.** The text reports no test as a finding. The χ² p<0.01 is a cell-selection threshold, which the protocol leaves out. The bootstrap p-values on Figure 2e are printed only in the figure.
- **Expected values (6 claims):** the 6 sessions and 3 mice for Vip, n=63 VIP neurons, 12 to 15 non-zero GLM terms, and the model values (VIP peak near 10 a.u., stability transition at 50 to 55, critical weight -0.6, bifurcation at 0.8, instability at 0.95).
- **Criteria:** every claim has one. Many of the paper's words have no number: "virtually all", "nearly all", "substantial", "rare", "comparable", "strongly", "weakly", and the near-20% transition, for which the paper gives no measure. For each, the file states that the threshold was set by me as reader.

**Details the paper leaves open, with the readings named**
- **Responsiveness test:** the Methods use the mean per condition and 200,000 shuffles; the code uses the sum per condition and 1000 shuffles.
- **The Sst session at 250 µm:** the Methods say Sst was imaged at 275 µm, but the code includes this session. Run with and without it.
- **gOSI:** the extracted text reads e^{iθ}, the code uses e^{2iθ}. A factor of 2 may have been lost in extraction, and there was no PDF to check.
- **Figure 2c null band:** the legend says 95%, corrected for six contrasts. The 2994d41 code matches that (one-tailed, family-wise 0.05). The archived code uses the 95th percentile without correction; that is the variant.
- **Which cells enter Figure 3:** the legend says all neurons; the code and Methods use responsive cells from sessions with at least three of them.
- **Direction bias in Figure 2c:** which contrast is compared (5%, 10%, or each line's maximum).
- **Suppression by contrast:** the Methods and code test the best direction at 80%; the legend tests the mean over all directions against blank.
- **Contrast-model fits:** all six contrasts (Methods) or without 60% (code).
- **Running decoder:** the legend says a linear classifier with three folds; the code uses an RBF kernel and default folds, and only trials below 20% contrast. Readings: all trials or low-contrast trials.
- **Figure 2 supplement 2:** each neuron's preferred direction (legend) or 0° for every cell (code).
- **Figure 3 comparisons:** the population average over all conditions, or the curve at each cell's peak direction; running effect as a difference or a ratio.
- **GLM:** fitted per trial (Methods) or on condition means (code); 126 terms (paper) or 128 (code); "non-zero" as a weight that is not zero, or a 95% interval that excludes ±0.01.

**Missing from the paper**
Without a PDF, I could not read values shown only inside figures: the table of cells, sessions and mice (Figure 1, source data 1), the fractions in Figure 2a, 2d and 2e, and the p-values on Figure 2e. No expected values were taken from them. The session and mouse counts come from the code's manifest. The paper's own cell counts are not available.
