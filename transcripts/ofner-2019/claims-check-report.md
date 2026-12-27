**Checker:** `claims/ofner-2019.yaml: 26 claims, 26 quotes, 11 statistical values, 0 problems`, the same before and after my edits.

**Ready:** yes, `ready: true`.

I checked every claim against the full text and the supplement. I also checked Figures 2 to 6 on the images in the Europe PMC open-access package. The expected values, tolerances and statistics are the paper's. No main finding lacks a claim, and no claim comes from another source. No ids or expected values changed.

**Changes**
- **Header:** notes that the legends of Figures 2 and 3 say times run from the trial start, while their axes put 0 s at the class cue. The file follows the axes.
- **`fig2b-confusion-common-joints`:** says how the pooled and averaged readings decide the outcome. A match under either counts.
- **`figs2d-window-length`:** the statement now says accuracy starts to saturate "above 1 s", as the paper does.
- **`fig2a-accuracy-before-cue`:** the crossing in Figure 3a is now reported too, without affecting the outcome.
- **`fig3a-subset-three-class-accuracy`, `fig3b-subset-confusion`:** a match under any of the six possible subsets now counts, as the protocol says for printed numbers. Before, 3a needed all six to agree and 3b had no rule.
- **`fig2e-cz-peaks`:** the confidence interval condition is now tied to Figure 2e, and failing only that condition gives a partial outcome.
- **`fig2c-difference-topoplots-central`:** partial now means that one of the two conditions holds. One combination had no outcome before.
- **`fig3c-subset-topoplots`:** adds the authors' caveat that the occipital effect could be spurious, and the mismatch between the text and the figure described below.
- **`figs1ab-reporting-offset`:** ties now take the smallest offset, which fits the flat top in Supplementary Figure 1b and the printed 4.2 s. I also added the missing dependency on `table4-online-detection`.

**Still open (recorded under `checks`)**
- **Subset:** six participants meet the rule for the 5-participant subset, and the paper does not name the five.
- **Preprocessing and classifier:** the removed channels and components are not listed, and the shrinkage estimate is only cited.
- **Topoplots:** the paper does not fix how the permutation distribution is built, which reference the maps use, or what their time labels mean.
- **Figure 3c:** the text says the subset's differences peak around 1 s, but the maps at 0.5 and 1.25 s are stronger. The claim follows the text.
- **Reader's measures:** some criteria use measures the paper does not define, such as central electrodes, occipital involvement, lateralization, the reduced positive peak and grading by count. Outcomes on them rest on those choices.

Only the claims file was edited, and nothing was committed or pushed.
