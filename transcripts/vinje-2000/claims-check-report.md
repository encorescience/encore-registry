**Checker result:** `claims/vinje-2000.yaml: 20 claims, 20 quotes, 7 statistical values, 0 problems`, both before and after my edits.

The file is **ready** for an attempt (`ready: true`). I changed no ids, quotes, expected values or recorded statistics.

**Changes, by claim**
- **`suppression-exceeds-excitation`** (statement): it said suppressed frames outnumber enhanced ones 4.5 to 1. The paper gives only an undefined "ratio of suppression to excitation", so the statement now says that.
- **`ring-control`** (statement): removed "does not explain the nCRF effect". It now gives the paper's inference, a possible slight inflation at the CRF size and a probable underestimate of the nCRF effect.
- **`free-viewing-matches-movies`**:
  - Statement: the conclusion is softened to "suggests", as printed.
  - Criterion: it now notes that the "cells" of note 17 (6 + 11) match the 17 episodes, not the 11 neurons.
- **`gratings-as-sparse-as-movies`** (statement): "not specific to natural stimuli" was too strong. It now gives the paper's suggestion about oriented energy in both stimuli.
- **`fixation-average-lowers-sparseness`** (criterion):
  - It fixed n as the number of fixations, which the paper does not say. The number of frames is added as a second reading.
  - It now says that the scope of the single P-value is open.
- **`fig3-separation-angle`** (criterion): the legend calls the angles "upper limits" and never explains the term. The criterion now says so and uses the angle of note 22 as given.

**Checked without change**
- The neuron and pair counts printed in Figures 2 and 3, and the significant-neuron counts from the Figure 2 bars (25, 22, 33), match the PDF's drawing data. I had no PDF renderer, so I did not check Figure 4 or the images in Figure 1 by eye.
- The tests recorded as P < 0.001 are printed as "≤ 0.001". The schema has no "≤", and the file's header says so.
- Each main finding has a claim, and every claim comes from this paper.

**Still open** (recorded under `checks`)
- The paper does not say what its randomization tests permute, or which comparisons their P-values cover. The criteria name readings.
- The measure in `excitation-at-onset` and the uniformity test in `fig4-diverse-ncrf-domains` are not the paper's. The criteria say so, and outcomes on them rest on an assumption.
- The formula of Di Lorenzo's index is only in the cited paper, which is not under `paper/`.
- The example neurons of Figures 1 and 4 are not named, so those two claims need another way to identify them.
