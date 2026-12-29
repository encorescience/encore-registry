Round 1 is recorded for `chartrand-2023-02`, and no outcome changed. The entry re-ran with `python tools/entry.py all` in 17.5 minutes, `check` gives 0 errors, and the handover files are written. Nothing was committed or pushed.

## Outcomes
The attempt still has 17 reproduced, 17 partially reproduced, 1 not reproduced and 6 blocked. The verifier gave 18, 13, 4 and 6. I kept my outcome on the four claims where we differ and recorded each disagreement:

| Claim | Mine | Verifier | Why I kept it |
|---|---|---|---|
| `figs3a-sag-adaptation` | partially reproduced | not reproduced | the effect is present but weaker |
| `fig1b-three-subclasses` | partially reproduced | not reproduced | the ten human types hold, and one subclass forms under every seed |
| `fig4d-mouse-no-rosehip-ephys` | partially reproduced | not reproduced | the sag part holds clearly |
| `fig5c-cacna1g` | partially reproduced | reproduced (weak) | the full signature is in 42 or 43 of 85 PAX6 CDH12 nuclei, which is half, not most |

Four outcomes now carry a new caution flag:
- **Sweep quality control:** `fig2c-subclass-ephys-differences`, `fig4b-mc4r-sag-irregularity` and `fig6a-ephys-dprime-subclass-structure` are marked as resting on an assumption. With the thresholds in the Methods text, the first two would drop to partially reproduced and the third would rise to reproduced.
- **Seed:** `fig6d-gmm-subclass-f1` is marked seed sensitive. A full search under all five seeds puts one group above tolerance in two of them.

## Corrected
- **Saturated d′ (Fig. 1A):** the notebook had understated this. 36 of 45 human and 19 of 28 mouse pairs are at the ceiling, so the result is now described as weak evidence against the paper.
- **ZINB fit:** it now uses a spline and 2,000 genes, as the criterion and the code's default say.
- **Fig. 6C:** it now follows the legend's rule of leaving out groups below 10 cells.
- **Marker list:** the notebook now says why the list is derived.

## Added
- **Outputs the verifier asked for:**
  - per-cell values against the published ones, and the tests under both quality control settings
  - markers chosen inside the training folds, and chance levels for the F1 search
  - power of the donor condition test, and the overlap of the mouse tables
- **Variants for blocked claims:** the ones for Fig. 3E and Fig. 3F both support the paper but decide no outcome.
- **Findings:** two new ones, at the end of the list. The authors' saved d′ matrix has six pairs below 2.2, not four, and the Fig. 6C code does not follow its legend.
- **Questions for a reader:** four, on `fig3d-ephys-species`, `figs3c-size-similar`, `fig6c-subclass-distinctness-species` and `fig5c-cacna1g`.

## Not done
- **Fig. S3G:** still blocked. The Brain Image Library download host did not answer within 60 seconds. I kept `not_runnable` as the reason, where the verifier used `other`.
- **Donor condition:** still unknown for 108 of the 194 cells, because Data S1 was not available.
- **Figs. 3E and 3F:** still blocked, because the mouse TEa recordings and the patch sizes are not public.
