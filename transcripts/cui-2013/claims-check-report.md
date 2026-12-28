**`claims/cui-2013.yaml` is ready for an attempt** (`ready: true`).

**Checker result, after the edits:** `29 claims, 29 quotes, 23 statistical values, 3 problems`. All quotes match word for word. The 3 problems are p-values the checker could not find because the text extraction splits the exponents. The PDF prints them as recorded: p < 10^-6 in Figure 5B, and p < 10^-11 twice in the legend of Figure 7B.

**Changes, by claim** (no ids or expected values changed)
- **Header:**
  - The 22.0% and 21.7% in the Figure 4 legend are now marked as means by inference.
  - Three more paper statements are listed as having no claim, with reasons.
- **methods-recordings:** the statement now includes the 73 units at 60 Hz, which `expected` already tested.
- **subunit-formulation-equivalent:** the 0.05 threshold (the paper prints p > 0.1) and the use of the MO model are now stated as choices.
- **fig3-example-neuron:** the criterion now tests that the ES model beats the MO model. The spatial footprints are shown only, as the paper gives no measure for them.
- **fig4a-explained-variance, fig4b-likelihood-improvement:** "on average" is now marked as a reading. The 4B quote now includes the 26.2% median.
- **fig5f-group-counts:**
  - I removed a wrong exception in the rule for a partial reproduction; both outer bins exceed every inner bin in the figure.
  - The lowest opponent overlap is 0.34, not 0.33.
  - I added the "5 of 21" multisite detail and the open order of selection.
- **size-tuning-nssup-strength, fig7c-mo-follows-translation:** parts of the statements that the paper gives no test for are now reported only.
- **fig7b-mo-es-diverge:** component amplitude and constant samples are now named as assumptions.
- **fig8d-gain-depends-on-type:** the gain per group is now reported, because the Discussion remarks on it.

**Still open, because the paper does not settle it**
- The zero of the likelihood, the reference model and the penalty strengths are not given. These affect most claims.
- For Figure 7B, the text and the figure differ slightly (0.91 against 0.92, and 0.67 against about 0.70). The tolerances cover both.
- The paper does not say what stops the Figure 8 decoder from fitting its training data exactly.
- NS-Sup strength, the extent of size tuning and the off-center decoding test are undefined, so those criteria rest on assumptions.

I did not open the dataset, and nothing was committed.
