**The file is ready for an attempt (`ready: true`).** I corrected 11 criteria and the shared methods. No id, statement, quote, statistic or expected value needed changing.

**Checker:** `claims/srirangarajan-2021.yaml: 27 claims, 26 quotes, 37 statistical values, 0 problems`

I read the full text, the supplement and its images, the four code files on OSF and the preregistration. I opened no data files. I also recomputed the meta-analysis from the paper's Table 2.

## Changes
- **Opening comment:** The preregistration, which the first reader could not open, is in the OSF project. I added its subject exclusion rules, the slice timing interpolation and the code's pairwise tests. I also added which values in Table S2 support the effect size formula.
- **`fig3a-mpfc-effect-size`, `fig3b-single-band-responses`:** The main outcome contrast is now +$5 minus +$0 trials, as the Task section, Figure 3 legend and Table S2 say. The code's hits minus misses is a named variant. Through the shared methods, this also affects the MPFC in `order-effects` and the two low-pass filter claims.
- **`fig4-nacc-coefficient-not-lower`:** The Z maps now decide, as the Methods state. Raw coefficient maps are the variant.
- **`fig4-mean-and-sd-lower`, `fig4-tsnr-subcortical`, `figs4-downsampled-tsnr`, `fig4-residual-sd-larger`:**
  - The cited model could not test MB4 and MB8 separately, so they now use the code's pairwise form.
  - Their voxel-share rules are not in the paper, so outcomes are marked as resting on an assumption.
- **`fig1-nacc-single-vs-multi`:** Inverse variance weights and an unweighted t-test give the printed 2.39, 0.64 and 4.16, so those readings are closed.
- **`fig2-publication-bias`, `meta-brand-field-strength`, `meta-covariates`:** The printed Egger z values, the brand F and the sign of the voxel size t do not follow from Table 2. The criteria now say they are not targets.

Every main finding has a claim, and none comes from outside this paper.

## Still open
- **MPFC effect sizes:** Table S2 gives about 1.19 at MB1, not the printed 1.44. The printed values may come from the code's contrast or another formula.
- **Egger test:** None of the models I tried gives both printed z values.
- **`fig5-direct-effect`:** The text prints the total effect where the direct effect should be, so there is no value to match.
- **Method details:** The per-subject effect size formula, order coding, outlier and motion rules, TSNR volumes and detrending, and the NAcc mask cut are not fixed anywhere. Their readings are named in the file.
- **Figures 1 to 5:** Their images were not supplied, so nothing was checked against them.
