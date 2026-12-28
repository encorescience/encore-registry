`claims/agarwal-2018.yaml` is ready for an attempt, and I set `ready: true` in its `checks` entry. I made corrections to 9 of the 26 claims and the header, and nothing was committed.

**Checker:** `claims/agarwal-2018.yaml: 26 claims, 26 quotes, 12 statistical values, 0 problems`

The file said no figure could be read. The supplement's PDF does render, and I fetched the publisher's open access PDF, which is not under `paper/`. Most corrections come from those figures.

**Changes that affect how a claim is judged**
- **`fig7f-pde4-greater-near-membrane`:** the criterion needed both membrane probes to differ from Epac2-camps. Figure 7F marks only Epac2-CAAX, so the paper's own result would have counted as partial. It now needs that pair plus a higher Epac2-MyrPalm mean.
- **`fig1b-probe-distribution`:** which pairs differ was listed as open. Figure 1B marks all three, so all three are now required.
- **`fig4-pge1-transient-cytosolic`:** a fall during the washout after PGE1 no longer counts as transience (Figure 4C).

**Clarifications that leave the outcome rule unchanged**
- **`fig2d-recovery-half-time`:** it now says that Figure 2D marks all three pairs, and why Dunn's test still does not decide.
- **`fig7-transient-pde-responses`:** I added a warning that the Epac2-camps and Epac2-CAAX trace colours appear to be swapped in Figure 7A to 7C.
- **`fig2c`, `figs2-mbcd-slows-myrpalm`, `fig7d`, `fig7-pde-raft-nonraft-equal`:** I added what the figures mark as significant or not.
- **Statistics of `fig1b`, `fig2c`, `fig2d`, `fig7d`, `fig7f`:** each now names the pairs its p-value covers.
- **Header:** it now lists the marked pairs, approximate bar values (for orientation only), and evidence on the baseline and half-time readings.

The quotes, expected values, tolerances and sample sizes match the paper. The cAMP equation and constants match Agarwal et al. 2014. Each main finding has a claim, and no claim comes from outside this paper.

**Still open**
- The paper does not state the time point of a response, the normality test, the fitted FRAP curve, or which cells give Rmin and Rmax. The file lists the possible readings.
- Figure 2D marks Epac2-CAAX against Epac2-MyrPalm as significant. Dunn's test cannot give that at these sample sizes if the groups do not overlap (z about 1.6).
- The colour swap in Figure 7 is my inference from the bars and the text. I did not look for a published correction.
- Several claims have no measure or test in the paper: transience, detection of each PDE response, the MDL decrease, PDE3 dominance in the cytosol, and culture morphology. Their measures and partial-outcome thresholds are the file's own.
