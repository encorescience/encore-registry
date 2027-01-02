**Checker result**
- With the supplement's extracted text as a second file: `claims/goueytes-2025.yaml: 50 claims, 49 quotes, 23 statistical values, 0 problems`.
- With the main text alone, as in your command, it reports 11 problems. All 11 are quotes or p-values that appear only in the supplement PDF.

I read the main text, the supplement and the linked code (sources only). I did not open the dataset or the code's trial tables.

**Changes, by claim**
- **Method I, `model-postdecisional-better`, `model-readout-time`:** the file had the confidence readout time as a choice among 11 fixed values. The paper and code fit it freely from 11 starting values, with only the 0 s one held. I also added missing model settings.
- **Method D:** the code files EA-candidate channels under their atlas label, which undoes the hand-checked moves to the insula. Table S2's patient counts fit this. It is now a variant; the Methods stay the main result.
- **`confidence-channels-before-decision`:** the criterion could not be met under Table S2, which places at most 5 of the 9 channels in the three named regions. Each named region now needs at least one.
- **`confidence-channels-outside-ea`:** added the missing locations (OFC 2, insula 3).
- **`channels-outside-rois`:** added the missing expected count of 3 confidence channels.
- **`fig6c-roi-com`:** removed a required direction ("higher") that the paper does not state.
- **`fig5-simulated-confidence-traces`:** both simulations sort trials by confidence read out after the decision; now stated.
- **`behaviour-patients-controls`:** the printed U and p values do not fit 15 patients and 13 controls; now stated.
- **Smaller method details or notes:**
  - `roi-effects-with-decision-time-interaction`
  - `figs7-sensory-evidence-covariate`
  - `confidence-stronger-than-decision-time`
  - `confidence-channels-overlap-windows`
  - `figs1d-com-timing-not-correlated`

The paper's main findings each have a claim, and no claim comes from another source. No ids changed.

**Still open** (recorded under `checks`)
- The text and Table S2 disagree on where the pre-decision confidence channels lie. The text and Tables 1 and S2 disagree on whether the parietal cortex or the dlPFC reflects changes of mind.
- It is unclear who entered the patient and control comparison.
- "−134 ms after decision time" can mean before or after the decision.
- The paper does not say how confidence was split in two for the model, or which data and scaling gave the standardized coefficients.
- No images of the main figures were available, so Figures 4 to 6 rest on legends, text and supplement figures.
- `no-signature-of-motion-direction` and `no-common-code-ea-com` have no published method and cannot be decided.

**Ready:** yes, `ready: true`. Nothing was committed or pushed.
