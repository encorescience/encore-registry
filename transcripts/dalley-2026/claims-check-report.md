**Checker result:** `claims/dalley-2026.yaml: 100 claims, 100 quotes, 82 statistical values, 47 problems`. The schema is valid and every quote matches. All 47 problems are "value not found". They are p-values printed only inside figures, or bounds I read from four-star marks. I checked each one against the rendered pages and they match.

**Ready:** yes, recorded as `ready: true`. Only `claims/dalley-2026.yaml` changed; nothing is committed.

## Changes
- **Classifier methods (header, `fig2c-me-classifier`, `figs5b-same-cells-classifier`)**:
  - The file gave an 80/20 split for every classifier. The combined-feature notebook uses 75/25, and the test counts in Figures 2C, 5D, 6D, S6C, S9D and S10B agree. 80/20 is now a variant for those classifiers.
  - The header now says which depth feature each modality uses, and that the two stratifications apply only to electrophysiology.
- **Discriminability (d') methods (header)**: added what only the code fixes, including preprocessing, forest settings and how perfect separation is handled.
- **Cross-species methods (header)**: added which features the code's FDR correction covers.
- **`figs5d-depth-removed-morpho-me`**: removed a wrong legibility caveat and stated the rule for a "small drop".
- **`fig4g4-ia-downstroke`**: dropped the reading of 0.50 as |r|. The printed p-value fits only R² given the number of cells.
- **`figs5f-k-currents-subclass`**: one pair has three stars, not one, and now has its own entry.
- **`res-l5et1-et2-no-difference`**: the code's test can include a third group, L5 ET(ME). The criterion now says so and leaves those cells out of the main test.
- **`fig7f-rin-basal-length`**: named a disagreement between the code and the Figure S12 legend on the per-species p-values.
- **Seven claims with bare lists of n**: each n now names its group.
- **Four claims added** for findings in the Results that had none:
  - `figs5g-l23-widest-range`
  - `fig3e-l2-top-morphology`
  - `figs9a-l4-depth-order`
  - `fig5f-np-sparse-dendrites`

## Still open
- **Missing tables:** Tables S1 to S3 were not supplied. The test behind `res-morphology-no-covariate-effect` and the exact p-values behind the stars could not be checked.
- **Undefined in the paper:** it does not say which stratification the electrophysiology classifiers show, what the "combined" features combine, or how the membrane time constant is defined. The header lists the possible readings.
- **L5 ET input resistance:** the text says human and macaque are higher than mouse, but Figure 7E shows the reverse. `fig7e-l5et-rin-sag` keeps both readings.
- **Layer 6 electrophysiology classifier:** the text says 86% and the legend 0.895. The confusion matrix supports the legend, which the claim follows.
