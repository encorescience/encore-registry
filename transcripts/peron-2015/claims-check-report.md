The claims file for `peron-2015` is ready for an attempt (`ready: true`) after the corrections below. All claim ids are unchanged and nothing was committed.

**Checker:** `claims/peron-2015.yaml: 51 claims, 49 quotes, 24 statistical values, 2 problems`. The two problems are p = 0.003 (Figure 8E) and p = 0.358 (Figure 8I). They are printed only inside the figures, and I confirmed both on the PDF pages.

**Changes, by claim**
- **`fig8de-direction-topography`, `fig8e-l4-neuropil-direction-map`:** the file had bins stepped by half a bin (22.5 um) or side by side. Figure 8E's points are 25 um apart, so that step is now the method, and side by side is a variant.
- **`fig8i-no-anesthetized-topography`, `fig8jk-neuropil-anesthetized`:** these now use the same 25 um step, which Figures 8I and 8K also show.
- **`fig2e-fraction-imaged`:** the criterion never said how the 1,796 neurons per column are counted or judged. I added both, and named which columns are counted as open.
- **`figs5-l4-neuropil-correlation`:** the reading "within one barrel width" has no source in the paper. I replaced it with the 0 to 400 um range that Figure S5 plots.
- **`figs7-direction-stable`:** an invented 90% cutoff for a partial outcome is replaced by the claim's own tolerance.
- **`fig6c-no-trimming-expansion` and the opening comment:** two mismatches between text and figure are now named, and the text's values are kept:
  - The trimming ratio on days 4 and 5 is 1.55 in the text and about 1.4 in Figure 6C.
  - Final performance is 66% in the text and about 58% and 65% on the two days in Figure 6D.
- **`fig1g-early-stereotypy`, `discussion-correlation-more-touch`, `table-s1-roi-counts`:** rules that are the file's own, not the paper's, are now marked as such.
- **Six claims on the first Results section, and shared method M1:** paragraph numbers corrected.

The main findings each have a claim, and no claim comes from outside the paper.

**Still open (the paper does not settle these)**
- **Encoding model:** the penalty scale, tent knots, fitted frames and how Rfit is formed from the folds are not given. They can change every class fraction, so all the named readings must be run.
- **Findings stated only in words:** their decision rules are the file's, so those outcomes rest on an assumption. This affects `fig1g`, `fig4d-gaba`, `fig7ab`, `fig8b` and the two qualitative Discussion claims.
- **Unstated details:** the paper does not say which mouse Figure 8D leaves out, which five volumes Figure 2E uses, how whisking amplitude is measured, or what 0.425 refers to in `figs7-direction-stable`.
