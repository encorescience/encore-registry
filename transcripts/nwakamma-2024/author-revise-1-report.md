All 25 outcomes stay as they were: 17 reproduced, 3 partially reproduced, 5 not reproduced, 0 blocked. The verifier agreed with each one. The entry re-ran cleanly in 22 minutes with no check errors. The numbers from the first run are unchanged, and I checked the conclusions against the new output.

**Corrected**
- **Wrong p-value:** in `suppfig3-frontal-electrodes-drive`, the parietal p with single-segment Welch is 0.180; I had written 0.160.
- **Welch choice:** running Welch over the joined segments is now stated as an assumption, with its reason.
- **Wording:** non-significant results whose intervals include the paper's values are now called "not confirmed", not contradicted. The whole-brain Table 2 failure is called weak evidence.

**Added**
- **Outcome tables:** the outcome of each of the 19 claims that use the EEG analysis, under every reading and with key participants left out.
- **Models and variants the verifier asked for:**
  - the paper's stated inclusion criteria
  - participant 3034 without session 3
  - fits with a random intercept only
  - the missing canonical-measure variants
- **Degrees of freedom:** these match an exact test on made-up data.
- **Record:** the round is recorded under `verifications`, with two new findings about the paper at the end of the list.

**What the new checks showed**
- **Frontal against parietal:** this result rests on two participants, sub-041 and sub-009, who each have two alpha peaks of nearly equal height. It is not a firm failure.
- **sub-024:** without this noisy recording, `supp-canonical-alpha-peak-slower` would be partially reproduced and `whole-brain-alpha-difference-disappears` reproduced. I kept it because the paper gives no rule that excludes it.
- **Wavelet step:** the verifier marked this as not affecting a conclusion, but it can. With a higher threshold the main finding falls to p = 0.097, which would be partially reproduced. That comes from sub-024; without it p = 0.045.
- **sub-009:** `fig4-simple-slopes` depends on this participant, and its conclusion now says so.

**Not done**
- **HAPPE or MATLAB comparison:** neither program's output was available, so I varied the wavelet step instead.
- **lmerTest comparison:** R is not installed here.
- **Reader questions:** none added, as the verifier found no misreading in the claims file.

Nothing is committed or pushed.
