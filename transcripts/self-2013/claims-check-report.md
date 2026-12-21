I found a few things wrong in the claims file, fixed them, and recorded the check at the end of `claims/self-2013.yaml`. It is ready for an attempt.

**Checker:** `claims/self-2013.yaml: 22 claims, 22 quotes, 27 statistical values, 0 problems` (before and after my edits).

**Changes, by claim**
- **Header:** the file said the paper's fractional degrees of freedom come from a Satterthwaite approximation. The paper never says that, so it is now marked as an inference from SPSS's default.
- **recording-sample:** the tolerance of 0 on penetration counts now has its reason stated.
- **fig2c-visual-latency-laminar:**
  - The expected value 12.5 ± 4 gave 8.5 to 16.5 ms, which is not the protocol's widened range (9 to 16.5 ms) for the paper's "10-15 ms". It is now 12.75 ± 3.75.
  - The rule for an "unmeasurable" latency was written as if the paper set it. It is now marked as a choice made in this file.
- **fig2e-initial-csd-sink:** the sign of a sink was credited to the Figure 5 legend, which does not define it. It is now credited to the Figure 2E legend and the minus sign in the formula.
- **orientation-tuning-control:**
  - The file said the OTI formula was lost from the text. It is printed in the Supplemental Data and is now cited as given.
  - The file suggested that center plus edge sites (900) could explain the 1046 units implied by F(1, 1045). They cannot, so the unit of that ANOVA is now named as open.
  - I added readings for the correlation (signed OTI and absolute OTI) and a check of the two reported main effects.
- **eye-position-control:** the paper does not say over what window each trial's mean eye position is taken. Two readings are now named (0 to 300 ms and -300 to 300 ms).
- **fig5a-center-csd-feedback-sinks:** the resampling is now described as the paper gives it: drawn with replacement from the pooled figure and ground trials of each penetration. The latency is now taken on the sink polarity of the population trace.
- **fig4d-edge-stronger-early-superficial:**
  - I added a second reading of the model: the paper's standard mixed model applied to the edge-minus-center difference.
  - For "weaker but significant in upper layer 4", the paper gives no test, so two candidate tests are named.
- **fig5b-edge-csd-sink:** "covers 0.3 to 0.7 mm" asked for more than the paper says. It now asks for a sink cluster within that band that includes 0.6 or 0.7 mm (the depths of Figure S4B). The 100 ms cutoff is marked as chosen in this file, and the layer 2 source is now reported.
- **figs1e-orientation-tuning-laminar:** the file claimed the legend ("lower OTIs indicate weaker tuning") contradicts a preferred-over-least-preferred ratio. It does not, since that ratio grows with tuning. I removed the made-up inverted reading. The response window and whether the two motion directions are pooled are now named as open.

**Still open** (each is named in its criterion):
- What the 1046 units of the orientation-tuning ANOVA are.
- The latency fit window, starting values, and when a latency counts as unmeasurable.
- The threshold for calling the first CSD current in Figure 2E.
- Which depths count as "layer 1".

**Coverage:** every main finding of the paper has a claim, and every claim comes from this paper.

**Ready:** yes. Nothing is committed or pushed.
