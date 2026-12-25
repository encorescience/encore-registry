**Checker:** `claims/tuna-2025.yaml: 56 claims, 55 quotes, 114 statistical values, 0 problems`. The result is the same before and after my edits.

**Status:** the file is ready for an attempt (`ready: true`). No claim ids changed, and no expected values, tolerances or recorded statistics needed correcting. I looked at the figures except Figure 5, checked the authors' code and pMAT at the cited commits, and recomputed each p-value from its F or t.

## Changes
- **`fig2d-photometry-extinction-freezing`, `fig2m-cs-onset-decreases`, `fig2n-cs-offset-decreases`** (and `fig2mn-retrieval-low`, which uses their Tukey tests):
  - The file put Sex in these ANOVAs and read F2,14 as uncorrected, but the printed p-values don't follow from the printed degrees of freedom.
  - A Geisser-Greenhouse corrected ANOVA on 9 rats without Sex fits Figures 2D and 2M, and the Results say the sexes were collapsed.
  - That is now the main design; the one with Sex is the second reading.
- **`figs1a-photometry-extinction-sex`**: now states its own ANOVA, with Sex and uncorrected, which fits its printed statistics.
- **`fig2d-photometry-retrieval-freezing`, `fig2jk-stimulus-by-trials`**: each gains a variant closer to the printed degrees of freedom.
- **`fig4d-conditioning-cs-us-similar`**: removed a reading that paired five time bins. It cannot give the printed p of 0.1771.
- **`fig1d-human-intrinsic-connectivity`**: now covers all three scans shown in Figure 1D.
- **`fig1c-human-no-task-connectivity`**: the five regions are now named.
- **`fig5-extinction-cell-types`**: the 20% floor for a partial outcome is now marked as not from the paper, and a wrong attribution is removed.
- **Common methods and opening comment**:
  - Corrected the description of pMAT's z-score.
  - Noted that values below zero in Figure 2N argue against a simple maximum as the photometry peak.
  - Marked the one-bin rule for responsive units as a reading.
  - Corrected the data availability note.
  - Recorded that the reference line in Figure S2D sits at -5.

## Still open
- **Methods the paper leaves open:** the criteria name the readings for these.
  - z-score baselines and peak windows
  - which cued extinction day was analysed
  - how the peak is signed in Figures 6B and S4
  - the smoothing before the third derivative
  - the tests in Figure 3D, H and L
- **Figure 2N:** neither ANOVA design matches both the printed p and the printed degrees of freedom.
- **Supplementary Data file:** it was not under `paper/`, and it could settle several of these readings.
- **Partial outcomes:** several rules are the claims file's own choices, since the paper gives none.
- **Minor findings without a claim:**
  - the spread of cell types across animals (Figure 5C)
  - the absence of sex effects on the context days in the electrophysiology rats
  - signal power (Figure 3Q)
