`claims/zhu-2026.yaml` is **ready for an attempt** (`ready: true`). I corrected eight claims and one header note, and recorded them under `checks`. No ids, statements, quotes, statistics, expected values or tolerances changed.

**Checker result:** `claims/zhu-2026.yaml: 28 claims, 28 quotes, 37 statistical values, 1 problems`

The one problem is a false alarm. The paper prints p = 1.1*10–6 for `glm-bown-asymmetry`, a form the checker does not recognise. I confirmed it by reading Results, "Comparison of cross-correlations", paragraph 6.

**Changes**
- **Header, ANOVA:** it did not say at which border orientation the test is run. It now says the population's optimal orientation. It also notes that the Methods state this selection only for the index.
- **`fig2cd-example-neurons`:** the p < 0.05 test for contrast preference was credited to the Results, which name no test. It is now marked as borrowed from the Methods' rule.
- **`bown-all-compartments`, `glm-lc-asymmetry`:** the same result could count as both reproduced and partially reproduced. The outcomes no longer overlap. For `bown-all-compartments`, the chi-square value is now reported but does not decide.
- **`fig3d-asymmetry-pen1`:** a result with no shift in any combination counted as partially reproduced. It now needs one to three of the four shifts.
- **`fig4s1a-peak-lag-shift`, `fig4s1b-all-pairs-shift`, `fig4s1cd-stricter-criterion`:** they said p-values are printed in the figure, which the available text does not show. They now say only what the text and legend give.

I also read the authors' code at the cited commit, and the header describes it correctly. Every main finding has a claim, and all claims come from this paper.

**Still open**
- **Missing material:** Supplementary files 1 to 3 and the figure images were not available. The per-recording asymmetry values and the Figure 4 supplement values could not be checked.
- **Paper disagrees with itself:** both readings are in the criteria for each of these.
  - The pen4 fraction of 8.4% fits no whole number of its 148 neurons.
  - The CRF pair total is 2573, but the recordings sum to 2323.
- **Neurons without a compartment:** the compartment counts cover 569 of 621 neurons and 123 of 133 selective ones. The paper does not say where the rest lie.
- **Methods the paper leaves unfixed:** the file names each of these as open.
  - How the optimal orientation is chosen.
  - Which trials enter a cross-correlogram.
  - Which PSTH the jitter preserves.
  - The bin for the orientation mode.
  - The measures of receptive field overlap, unimodality, and lag against distance.
