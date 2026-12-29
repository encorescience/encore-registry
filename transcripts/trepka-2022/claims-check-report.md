**The claims file for trepka-2022 is ready for an attempt (`ready: true`).** The work is only in `claims/trepka-2022.yaml`, not committed. No dataset data were looked at.

**Checker:** `claims/trepka-2022.yaml: 43 claims, 42 quotes, 37 statistical values, 6 problems`
- All quotes match. The 6 problems are p-values the checker cannot find in the text, and I confirmed each by reading.
- Five are in Table 1 as powers of ten. The sixth (0.09) is printed only in Figure 3, supplement 1d.

I also read the paper's code at the archived commit, and the figure images from eLife's public image server, which the writer did not have.

## Changes that affect an outcome
- **fig3s1-s2-tuning-every-session:** the rule needed p < 0.05 in every session. The paper's own session 4 fails that for peak lag (r = -0.04, p = 0.09), so that session is now judged on sign only.
- **fig4-four-classes:** the rule needed the broad template to peak at lag 0. Figure 4c shows twin peaks near ±1 ms with a dip at 0, so I reworded it.
- **signal-correlation-means:** dependent claims now use the Methods' 1 s window, with the code's window as a variant.
- **simple-complex-counts:** the definition of the F1 amplitude is now named as open. It is a factor of 2 against a threshold of 1.
- **table1-layer-effect-beyond-distance:** the expected coefficients are now judged; before, they were listed but unused.
- **class-sizes:** added the four percentages printed in Figure 4c (14, 26, 31 and 29%).
- **fig3c to fig3f:** added the printed correlations as expected values, and confirmed the slopes in the published panels.
- **fig2s1-s2, fig2s3:** added the printed correlations as statistics; the level is now the panels' p < 1e-5.
- **fig6b, fig6d, fig7b:** the rules now follow the significance marks in the figures. The fig6b statement about the broad class now has a quote and a test.

## Smaller changes
- **fig2b, fig2c:** the correlation is named as Spearman, as the panels print.
- **fig5a, fig5b (asynchronous against synchronous):** removed the "Bonferroni" label from p-values that the code prints uncorrected.
- **fig2s3, input-layer-pair-distances:** dropped a dependency they do not use.
- **fig5d, fig6, fig7:** added the pair counts printed in the panels.
- **Notes only:** the opening comment, neuron-and-pair-yield, distance-matching-is-close, fig3-matched-correlations-smaller, fig4a, fig5s1, fig5c and async-ccgs-mostly-narrow.

## Still open
- **Forward and reverse may be swapped in the paper.** The code draws its lag axis mirrored against the Methods formula, which affects Figures 4c, 5d, 6d and 7b. The claims follow the Methods and text, with the mirrored labels as a variant.
- **fig3a-shared-preferred-orientation** has no measure in the paper or code. Its 30 degree rule is the reader's own and is labelled as such.
- **fig1b-contacts-per-neuron, double-counted-spikes-rare and async-ccgs-mostly-narrow** rest on definitions the paper does not give. The last two list possible readings; fig1b can be tested only if the dataset stores the contact counts.
- **The paper contradicts itself in places**, and the claims record this:
  - Troughs are "40x" rarer in the text but 75x in Table 2.
  - There are 5,122 matched pairs in the Methods but 5,123 in Figure 3.
  - "More than 99%" is given for 5067/5122, which is 98.9%.
  - Figure 3, supplement 1 prints p < 1e-5 for session 1, but its r = -0.13 over 755 pairs gives about 3e-4.

Every main finding has a claim, and none comes from outside this paper.
