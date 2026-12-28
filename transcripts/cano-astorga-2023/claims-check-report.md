I corrected `claims/cano-astorga-2023.yaml` and it is ready for an attempt (`ready: true`). I did not commit anything or look at the dataset's data.

**Checker:** `claims/cano-astorga-2023.yaml: 29 claims, 28 quotes, 16 statistical values, 0 problems`

## Changes
- **Header:**
  - The shrinkage rule was backwards for areas. Corrected areas and distances are the uncorrected ones divided by the factor; only densities are multiplied.
  - One misreading of the paper's test on area by target is fixed.
  - Five more places where the paper contradicts itself are listed.
- **`ba24-ba21-vba38-similar-density` (new):** this is a main result in the Abstract and Discussion and had no claim.
- **`fig2c-neuropil-main-component`, `fig2c-ba24-more-cell-bodies`:** regional values are means over cases, as Supplementary Table 1 shows. The file had called this open.
- **`sas-lognormal`:** the sigma tolerances did not cover the ranges widened by 10%. They are now 0.1278 and 0.1605.
- **`table1-dba38-smallest-as`:** P < 0.0001 could be the overall test or each pair. Both are now readings.
- **`fig5d-ba21-more-complex-shapes`:** the test over four regions decides, because the paper's own counts do not give P < 0.0001 for BA21 against BA24 or vBA38.
- **`table1-nearest-neighbour-distance`:** a second reading of "remaining cortical areas" is named and does not decide.
- **`suppfig3-as-larger-than-ss`:** the counting-frame selection is now justified from the tables, and the test named in the Methods is cited.
- **`density-varies-most-in-dba38`:** "most alike" is now the paper's "remarkably similar".
- **`fig8-target-distribution`:** the order of the three rarest classes does not decide, because Supplementary Table 5 contradicts the text.
- **`supptable6-as-on-spines-larger`:** the two printed BA24 means are inconsistent, so a match with either is enough.
- **Smaller notes:** I added supporting detail to `table1-density-values`, `suppfig2-random-distribution` and `fig8-as-targets-similar`.

## Still open
- **Figure 9:** its counts and percentages are printed only in the image, which is not under `paper/`. The two `fig9` claims could be checked only against the text and legend.
- **Density:** whether cases or stacks are the unit for the mean, SD and ANOVA.
- **Nearest-neighbour distance:** the unit of the test and which centroids count.
- **Spatial randomness:** what counts as leaving the envelope, the edge correction and the distances tested.
- **Log-normal fit:** the fitting method, the alternatives compared and the measure of fit are not given, so the outcome rests on an assumption.
- **BA21 mean AS area:** the tables imply three values (113,178, 116,253 and 111,857 nm²). I kept Table 1's 113,178, so a miss there may come from the paper.
