`claims/su-2026.yaml` is **ready for an attempt** (`ready: true`). I corrected several criteria, kept every claim id and changed no expected value.

**Checker:** `claims/su-2026.yaml: 51 claims, 50 quotes, 45 statistical values, 6 problems`

The six problems are p-values the checker can't match, because the text prints them as LaTeX powers of ten. I found all six in the legends of ED Fig. 9h, 14i and 15c, and they are right.

## Changes
- **Header:**
  - The Methods give unit criteria that the code does not apply by name; these are now an open method. The code's set stays the main reading because it gives the paper's 241 units.
  - I added the code repositories the Methods name and the secondary results left without a claim.
- **`patchseq-ne-identity`:** removed `datasets`, since the transcriptomes are in neither dandiset.
- **`figs12-trials-per-session`:** clarified how the range tolerances apply.
- **`iti-mean`:** the Methods define the interval as cue to cue, which can't fit the 1.1 s minimum. Measuring from trial end is now marked as an assumption.
- **`fig5e-switch-history`:** noted that the Methods and code define one regressor differently.
- **`fig5d-ignore-on-anatomy-axes`, `fig5h-switch-on-anatomy-axes`:** the legend and code order the two axes differently. This is noted for 5d, and both orders are readings for 5h.
- **`fig5k-cortical-input-switch`:** added the code's definition of the go-cue increase.
- **`fig6-outcome-responsive-fraction`:** the main correction. It gave only the code's outcome windows; the Methods' procedure is now the main reading and the code's the variant. The window width is open (1 or 1.5 s).
- **`fig6g-rpe-vs-no-reward-populations`, `fig6h-opposing-behavior`:** now use those same windows. Fig. 6g also names the code's extra unit filter as a variant.
- **`figs14-waveform-space`:** explained why tetrode units are not in the spatial test.
- **`ed15c-waveform-axis-vs-gene-and-projection`:** now says which p is judged (the bootstrap p).
- **`figs15q-spontaneous-vs-task-licks`:** added the code's smoothing.
- **`figs15t-crosscorrelogram-outcome-axis`:** added the Methods' 50 ms windows and the code's unit criteria.

## Still open
- Paragraph numbers in `source` can't be confirmed, because the stored text has no paragraph breaks.
- Supplementary Tables 1–3 and the Source Data files were not available to read.
- The paper does not say which groups its Fisher tests compare (Fig. 5k and the outcome period), or which test gives P = 3.0 × 10⁻⁴ in Fig. 6a. The criteria list the readings.
- ED Fig. 15c does not name its axis pairs, so that claim relies on the code's order. Its second p (2.91 × 10⁻²) is probably a misprint of 0.29.
- Outcome windows derived by the Methods may differ from the code's, so a run should show both.
- I checked the code behind the 001950 and Patch-seq claims. For the claims on data held elsewhere, I opened only parts of the morphology and retrograde notebooks. I did not read the transcriptomics, BARseq, LC mesh or Q-learning code.

Nothing was committed or pushed.
