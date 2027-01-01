**Checker result:** `claims/eichert-2020.yaml: 41 claims, 37 quotes, 9 statistical values, 0 problems` (same result before and after my edits)

**Ready:** yes. The check entry is at the end of the file with `ready: true`.

I compared every statement, coordinate, count and statistic with the paper, the supplement (including the images of Figures S1 and S2) and the authors' code at 844974f. All recorded values are the paper's. No statement, expected value, statistic or id needed changing, only criteria and header notes.

**Changes that can affect an outcome**
- **`tables1-vowel-peaks`**: a right dorsal peak at (43, -13, 38) no longer counts as a match. The Discussion gives it for the sulcal part, not as the group maximum, and another claim already tests it.
- **`fig3a-vowel-regions`**: the ventral region must now be anterior to the central sulcus, as the paper says.
- **`fig1c-breathing-shape`**: syllable conditions are now compared with the mean of all four localizer conditions. The old criterion left out the vowel condition, which the paper does not do.
- **`fig3a-vowel-connected`**: added the missing outcome rule. Either reading of the hemisphere reproduces it.
- **`fig3a-tongue-overlaps-articulation`**: added the missing rule for partial reproduction.
- **`figs2-sma-larynx`**: the order is judged against the attempt's own lip and tongue maxima.

**Clarifications of basis or source**
- **`lda-larynx-accuracy`**: pooling the hemispheres is now marked as inferred from the single printed equation.
- **`fig2b-vocalization-count-map`**: its measures are marked as standard choices.
- **`fig2a-vocalization-auditory`**: now cites Figure S1A for requiring both hemispheres.
- **`fig1c-four-breathing-cycles`**: names the block of subject 15 that the code drops.
- **`figs1-breathing-dorsal-gyral`**: "dorsal" is defined as z 30 to 50.
- **`fig5b-thickness-no-hemisphere-effect`, `clean-ventral-larynx-lower-myelin`**: the source of the 0.05 threshold is stated.
- **Header**: added code variants, subject numbering that differs between scripts, the hand task's three conditions, and the remarks left without a claim. Corrected the sentence on `inferred` notes.

**Still open**
- The paper contradicts itself on gyral activity for vowel production against breathing only.
- It calls the hemisphere effect stronger after exclusion, though its F falls from 43.54 to 20.81.
- The z-scoring described in the Methods would remove the reported ROI effect, so the code's version is followed.
- The paper does not explain its denominator df, or say which data the 0.94 accuracy was measured on.
- The haemodynamic model, the bounds of the somatomotor strip and the hand-drawn ventral ROIs are not given. The ventral ROIs affect every claim that uses individual ventral larynx maxima.
- The images of main Figures 1 to 5 were not supplied, so those claims were checked against the text and legends only.
