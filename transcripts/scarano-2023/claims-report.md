I wrote `claims/scarano-2023.yaml` with 32 claims. The quote checker passes with 0 problems, and nothing is committed.

**Text read**
- **Main text:** the version of record (PMC9995521), including Methods and legends.
- **Supplement:** neither it nor the figures were under `paper/`. I took both from the article's files in PubMed Central's open access bucket and continued. The supplement is a docx with Supplementary Figs 1 to 7; the two movies were not viewed.
- **If the supplement must be stored first:** the second reader has only the stored text, so `41598_2023_30796_MOESM1_ESM.docx` should be added there. The R values in `figs6-monotonicity-width-correlation` appear only in it.
- **Code:** `tnowotny/bee_al_2021` at c07d766, which holds the antennal lobe model only. No analysis code is linked for the stinging, EAG or imaging data.

**Claims**

| Part | Claims |
|---|---|
| Stinging | 6 |
| EAG | 8 |
| Calcium imaging | 12 |
| Model (`data: elsewhere`, a rerun of the code) | 6 |

All 32 have quotes and criteria, 15 have statistics and 11 have expected values.

**Left open by the paper, with the readings named**
- **Stinging FDR:** all 15 pairs, only the printed pairs, or none. The printed p-values match uncorrected ones. The model family is not stated, so binomial is the standard choice.
- **Number of dyads:** the legend and t(47) give 48 per group, while the Methods' 288 bees imply 24. The bars fit 48.
- **Imaging FDR:** as printed, per odour comparison, or over all comparisons. The printed p-values are 1 to 2 times the uncorrected ones.
- **Sign of t:** it is inconsistent for geosmin 10⁻⁶ against 10⁻³, so t values are matched as magnitudes.
- **Imaging responses:** no threshold defines responding, tonic, phasic or inhibited glomeruli. The interaction test is not named, so I used the paired t-test from the Methods.
- **EAG additive sum:** with or without subtracting the solvent response.
- **Model:** geosmin's k2 is 0.003 in the Methods and code but 0.03 in the Results. The glomerulus and odour width used for monotonicity also have two readings each.

Where the paper judges by eye ("almost completely", "highly stereotypical"), the numerical bounds are mine; most are labelled "this file's" in the criterion.

**Missing from the paper**
- Exact EAG p-values, except one; the rest are asterisk bounds.
- p-values for the geosmin-only stinging comparisons.
- Any test for the additive EAG comparison or for stereotypy across bees.
- The published model run's seeds and output.
