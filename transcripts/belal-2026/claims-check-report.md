I checked `claims/belal-2026.yaml` against the paper and against the analysis code at commit ff4ef821 (its statistics tables, the test calls in each `graphs.R`, and the Figure 7 and RNAscope scripts). The file is ready for an attempt. Nothing is committed or pushed.

**Checker:** `claims/belal-2026.yaml: 44 claims, 44 quotes, 43 statistical values, 0 problems`

The quotes, p-values and Ns match the paper. The file's description of how the code processes and tests the data also holds.

**Changes, by claim**
- **fig3e-delta-kd-slow-not-fast:** the fast-component p (0.26985) is now marked Holm-corrected. The code's table shows it is the adjusted value, and the Methods say adjusted values are reported throughout.
- **fig9g-6ohda-both-components-smaller:** this criterion asked for more than the paper claims. The Results say only that both components were "smaller", with no test printed, but the old criterion required all four tests to be significant. The code's own table gives adjusted p = 0.052 for the iSPN fast amplitude, so the paper's own analysis would have failed it. The claim is now judged on all four medians being lower, with the code's tests reported.
- **figs6-beta2-reduction-similar-th-ndnf:** "partially reproduced when one reading holds" is replaced by the protocol's rule for readings that disagree. The factor-of-two reading and the combined model are now marked as the registry's, not the paper's.
- **disc-relative-amplitudes-similar:** the code's tests of each component's amplitude, dSPN against iSPN, are added as a variant only. The Discussion contrasts relative with absolute amplitudes, so they do not decide the claim.
- **fig5d-fast-gaba-suppresses-spikes:** with M1 modulation, spike counts are now compared with glutamate alone under M1 modulation, not with the control count of three spikes.
- **figs4-dspn-m1-no-effect-fast:** added a test that fast GABA boosts the subthreshold response, which the statement claims.
- **fig9-cylinder-test-lesion:** reading "typically" as three quarters is now marked as the registry's choice. The TH-loss part of the statement is noted as resting on one example image.
- **fig10g-npy-components-unchanged:** the source now notes that the Results sentence cites Fig. 10c-f.
- **New claim, figs4ef-dspn-fast-gaba-suprathreshold:** the model dSPN result with suprathreshold input (Figure S4e-f) had no claim.

**Still open** (recorded under `checks`)
- The Results cite panels 9c-g, 9h and 9i, but the Figure 9 legends only go to h. The claims follow the legends.
- The paper contradicts itself on the sign of Delta t. The formula t GLUT - t GABA is used throughout.
- Several outcomes rest on thresholds the paper does not give, which the file names as readings: "several fold", "order of magnitude", "within a few seconds", "virtually gone", and the 10% bound in figs4.
- The Discussion says the delta-subunit knockdown also reduced the NGFI-evoked slow current. The paper shows no such experiment, so there is no claim.
- Two minor findings have no criterion: the "similar in kinetics" part of Figure 7, and the S2 result that M1 modulation gives somatic spikes with about 12 glutamatergic synapses.
