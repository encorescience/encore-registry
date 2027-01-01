**Checker result:** `claims/mcguire-2014.yaml: 42 claims, 42 quotes, 43 statistical values, 0 problems`

**Ready:** yes. The entry is under `checks` with `ready: true`. I did not look at the dataset. Every main finding has a claim, and every claim comes from this paper. The values, tolerances and Table 1 and 2 peaks match the paper.

**Changes, by claim**
- **`figs4-common-rois-beyond-error-size`**: the source is the Figure S4 legend, paragraph 4, not 3.
- **`fig6c-dmfc-bold-coefficients`**: the statement said more than the paper does about these two regions ("higher activity goes with greater learning"). It now follows the paper's wording.
- **`figs5b-ppi-by-region`**: the right parietal region must now be the only one to survive correction, as the legend says. I also added the missing p < 0.05 for the five other regions.
- **`fig2c-cpp-learning`** (its criterion also governs the other three `fig2c` claims), **`behavior-bias-and-edge`**, **`figs1a-trialwise-learning-rate`**: some results had no clear outcome. They now count as partially reproduced.
- **`figs1a-trialwise-learning-rate`**: the legend prints "δ < 5" without an absolute value, so the absolute reading is now marked as a reading, with reasons. Whether a run's first trial counts as a change point is named as open.
- **`figs5-ppi-matched`**: Table 1 has two positive occipital clusters. The large calcarine one is now named as the reading.
- **`figs5-ppi-other-ru-regions`, `fig5c-individual-differences-reward`, `fig6a-residual-clusters-not-model-factors`**: these claims of absence now say which reading of the open details decides. For `fig5c`, the number of positive correlations is also reported.
- **Header**:
  - O6 gains the signed residual, taken literally from the Methods, as a third reading.
  - Equation 2 is printed with a plus sign where the model needs a product; this is now noted.
  - Coin colours are swapped for half the participants; this is now noted.

**What remains open**
- **Edge term:** its equation appears only in the Figure 2C image, which was not supplied. Its form and scale stay open, and the printed 1.37 is not judged.
- **Table S1:** its contents were not supplied, so some Figure 3 regions are matched by atlas and not by peak.
- **Region matching:** the 15 mm distance and the region counts for a partial outcome are the file's own choices. The paper gives no replication rule.
- **Eye tracking:** the blink and saccade detection algorithms are custom and not described.
