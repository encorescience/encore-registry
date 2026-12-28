The claims file is **ready for an attempt**. I changed only `claims/aydin-2022.yaml` and committed nothing.

**Checker:** `claims/aydin-2022.yaml: 26 claims, 26 quotes, 18 statistical values, 0 problems`

I checked every claim against the paper, its supplement and the authors' code at the cited commit. No expected value, tolerance, recorded statistic or quote needed changing. Each main finding has a claim, and none comes from outside the paper.

## Changes
- **Header:**
  - Added that the Methods' 40 baseline points imply 250 ms sampling, while the traces tested are at 100 ms.
  - Corrected the statement that the random seed cannot matter.
  - Added that the Methods give Fig. 4 velocity in percent while the code uses mm/s. The Methods are followed.
  - Added the red channel of Fig. 1C to the findings without a claim.
- **`fig1c-point-scan-calcium`:** gave the reason for using the code's 30% rule. The literal rule in the Methods is now a variant.
- **`fig2d-flow-precedes-po2`, `fig2d-dip-when-flow-delayed`:** 0.05 is no longer called the figure's star level, as the figure was not seen.
- **`figs1d-independent-of-resting-po2`:** the legend's five and three mice are the code's groups without M1804.
- **`fig3c-no-dip-nonspecific`:** softened "so the dip is exclusive" to "suggesting", as the Results say.
- **`fig4b-resting-po2-falls`, `fig4c-resting-velocity-flow-rise`:** the printed p-values fit the code's 12 points and not nine mice, so the code's points now decide. Added how the resting-state sessions are averaged.
- **`fig4af-odor-responses-reduced`:** the quote describes the mouse of Fig. 4A, so that mouse now counts along with the Fig. 4F averages.
- **`fig4e-onsets-unchanged`:** settled the p-values as velocity 0.4 and flow 0.11, since 0.11 fits seven pairs and not nine.
- **`fig4f-vascular-responses-slower`:** velocity is now in percent, and the missing fit window is named as an assumption.
- **`fig5b-tissue-po2-increases`:** noted that the panel averages four glomeruli, while the claim is tested on all nine.
- **`fig5b-calcium-unchanged-by-lesion`:** noted one more code slip, a column of zeros in a tissue average.

## Still open
- **Main figures not seen:** no PDF was supplied, and Europe PMC and PMC refused automated download. The Fig. 4F velocity units and the placement of the stars are unconfirmed.
- **No measure or threshold in the paper:** this affects seven claims, `fig1a`, `fig1bd`, `fig1ef`, `fig4af`, `fig4f` and two of `fig5b` (tissue increase, calcium after lesion). Their readings are assumptions.
- **Hemoglobin saturation:** the conversion from pO2 is given only by reference to ref. 38, which I did not read.
- **SI Fig. 1D:** the printed p-values appear to come from groups that do not match Fig. 2B. Only the authors can confirm this.
