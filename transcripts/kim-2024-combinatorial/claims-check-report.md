The claims file is ready for an attempt (`ready: true`). I changed only `claims/kim-2024-combinatorial.yaml`, and nothing is committed.

**Checker result:** `37 claims, 36 quotes, 51 statistical values, 1 problems`. The one problem is fig4i-cd-context2-reactivated, p 7.40e-9. It is a parsing issue: the legend prints "7.40 × 10 − 9" with spaces, the checker can't read that, and the recorded value is correct. It is the same before and after my edits.

**Changes, by claim** (all recorded under `checks`):
- **Header P6 (coding direction):** the file made the code's per-frame LDA axis the main method. The Methods define CD_t from trial-averaged vectors only, and the Modelling section calls the model's difference-of-means CD "similar to the neural data". The protocol puts the Methods first, so difference of means is now the main method and LDA is the code variant. I confirmed in the code at commit 221be13 that it uses LDA. fig2k-cd-weights-correlated-across-sessions now names LDA as its variant.
- **Header P2 (neuron selection):** the code drops neurons whose deconvolved activity goes above 15 or never above 0. The file called this part of the main method, but the Methods give the inclusion rule without it, so it is now a code variant.
- **fig1i-alm-photoinhibition:** the statement said lick right trials were impaired most in the delay epoch, which the paper does not say. It now says that delay-epoch photoinhibition disrupted performance, as the Results do.
- **fig2i-decoding-no-decline-with-time:**
  - This is a claim of absence. Before, only a negative trend at p < 0.05 counted as a failure; now any effect the paper's test finds does.
  - The Methods apply the 0.7 decoder cut only across task contexts, so all decoders are kept here, and dropping them is shown as a variant.
- **fig3d-delay-selectivity-uncorrelated:** added that other neurons kept their selectivity, as the Results say.
- **fig3h-cd-weights-weakly-correlated-across-contexts:** the 10,000 bootstrap draws are now marked as a standard choice.
- **ed6-individual-variability:** the across-context decoder is now named as train on context 1, test on context 2 (Extended Data Fig. 6a).
- **fig4d-selectivity-reactivated:** the criterion used a "below 0.2" bound that is not in the paper and was not marked as chosen. Full reproduction now needs both R values within their tolerances. I also changed the minus sign to ASCII.
- **ed7-sample-response-decoding-stable:** the criterion tested only context 2; it now tests 2, 1′ and 2′, as the statement covers.
- **ed9-sample-distinct-response-stable-auditory:** the paired t-test is now marked as chosen here, since the legend gives no test.

**Still open:**
- The text has no equations for CD_t, the decision boundary or the uniform shift axis, and there is no PDF. The P6 main method therefore rests on the surrounding wording, and both readings are run.
- In ed8e-uniform-shift-not-decoding, the statement's "does not recover in previous contexts" is only reported, not judged, because the paper gives no test for it.
- The two model claims (fig6-rnn-reuses-cd, fig6-aff-new-and-reactivated-cd) use no recorded data, and no protocol `data` value fits a simulation. The model-only result of Extended Data Fig. 12c has no claim.

Every main finding has a claim, and I found nothing taken from outside this paper.
