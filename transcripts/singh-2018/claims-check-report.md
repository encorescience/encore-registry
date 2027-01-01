The claims file for `singh-2018` is ready for an attempt (`ready: true`). I checked it against the full text and against the paper's own scripts, which I fetched from the link it gives. I opened no recording, `.mat` or `.xlsx` file.

**Checker:** `claims/singh-2018.yaml: 54 claims, 54 quotes, 42 statistical values, 0 problems` (53 claims before my changes). All statements, printed statistics and expected values already matched the paper; the corrections below are to criteria and header notes.

**Changes, by claim**
- **`fig6c-post-error-erp`:** the main ERP baseline is now -500 to -200 ms before the response, and -300 to -200 ms is the variant. The Methods give no ERP baseline, so the code decides. The header and `fig3c-cue-erp-no-effects` now agree.
- **`fig3j-cue-conflict-theta`, participant 824:** the file read this participant's bad session as OFF. The Figure 6 script holds two PD ON values equal to the mean of the other 26, one at 824's place in the scripts' participant list, which suggests it may be ON. I added this evidence, and both readings stand.
- **`fig3j-cue-conflict-theta`, cleaning:** the code cleans training cues together with feedback and test-phase epochs. This is now a variant.
- **`fig3gh-cue-conflict-theta-both-groups`:** the code's shuffle covers the first 50 of 56 maps, not all of them.
- **`fig4f-response-theta-alpha-attenuated`:** the Methods' epochs are too short for the map window after late responses, so the code's longer epochs are now named.
- **`fig6e-post-error-theta`:** the code's baseline variant uses only cues answered correctly.
- **`fig6g-post-error-theta-disease-duration`:** it now says how participants without a value enter the correlation.
- **`fig8abc-condition-effects`:** new claim, for the condition effects in the Figure 8A to 8C legend that no claim tested. The note in `fig8abc-no-medication-effect` now points to it.
- **`fig9-combined-classification`:** two points is the standard error at 500 repeats, not a limit on what the seed can change.
- **`figs2-classification-robust`:** I added how the code chooses the LASSO penalty and makes predictions.

To find the filled-in values, I compared the per-patient theta differences typed into the Figure 6 script with their own mean. I computed no correlation, and the file's header records this.

**Still open (listed under `checks`)**
- Which session of participant 824 is ON; the dataset's labels should settle it.
- How reaction times are summarised, which trials enter, and the denominator of the error rate.
- The authors picked blink components by hand; the code's two automatic rules stand in for them.
- The supplement was not supplied, so the claims on Figures S1 and S2 rest on the main text and the code.
- The paper contradicts itself in three places: the cue ERP, the post-error ERP latencies, and sensitivity against specificity. The criteria say how each is handled.
- "Few", "similar", "central" and "highly stable" have no measure in the paper. Those criteria use the reader's readings and say so.

Only `claims/singh-2018.yaml` changed; nothing was committed or pushed.
