**Checker result:** `claims/prentice-2016.yaml: 47 claims, 46 quotes, 7 statistical values, 3 problems`

The three problems are values the checker could not find: -0.98, 5.96e-08 and 0.0039. They are printed only in the supplement PDF, which the `.txt` leaves out. I confirmed them by reading it, and with the supplement's extracted text added the checker reports 0 problems.

**Changes, by claim**
- **`figs1-zipf`**: the tolerance is now the paper's own 95% CI (±0.01) instead of 10%. The reason given for 10% misread the Figure S1 legend. Within 10% now counts as partial.
- **`fig4c-no-strong-sequences`**: the criterion had no rule for deciding the outcome, so I added one.
- **`fig11c-words-unreliable`, `fig11c-modes-reliable`**: both readings followed the figure legend. I added the main text's definition as reading (c).
- **`fig11e-random-partition`**: the criterion applied the Viterbi path to the random modes. The Methods map words to those modes directly, so I corrected it.
- **`fig11e-random-partition`, `fig11e-shuffled-means`**: a two-sided test is now marked as a standard choice, because the paper does not give the side.
- **`fig4c-transition-entropy`**: the criterion now says that it departs from the printed Methods formula, which has an index misprint.
- **`fig10-mode-types`**: the noise rule now uses the observed field's extremum. I also noted that p = 0.0039 fits 8 union modes, not the 7 in the supplement's text.
- **`fig2d-number-of-modes`**: the upper limit is now stated as 100 modes, where the tolerance alone allowed 110.
- **`fig3b-active-modes-less-dense`**: added that the scaling preserves the zero point.
- **`fig1c-sharp-modes-at-high-count`, `fig6b-hmm-matches-reliable-interactions`**: decision rules that are not the paper's are now marked as such.
- **`figs2-modes-against-cells`**: noted a further conflict between Figure S2 and the main text.
- **Header**: added how the non-repeated movie was made. A web summary of the publisher's correction says it only fixes figure dimensions, so no claim changes.

**What remains open**
- Figure S2 conflicts with its own legend and with the main text, so the source of the 0.63 slope is unknown.
- The paper does not give the number of fitting iterations, the split block length, the grid of mode numbers or the stimulus filter length. The file names each as open.
- The bar repeat is 60 s in the Methods but 10 s in the Figure 11A legend.
- The main figures were not available, so anything shown only in them is unchecked.
- Two minor findings have no claim; the `checks` entry lists them.

The main findings all have claims, and every claim comes from this paper.

**Ready: yes** (`ready: true`). Nothing was committed or pushed.
