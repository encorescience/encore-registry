**The claims file is ready for an attempt** (`ready: true`). I found no wrong expected value, statistic, quote or source. The changes fix one statement, several criteria and two method notes. I checked against the paper text, the supplement with its images, and the linked code (v1.1, commit 95debb0).

**Checker:** `claims/holtze-2022.yaml: 22 claims, 22 quotes, 12 statistical values, 0 problems`

**Changes**
- **Header:** added the form of the ISC covariance shrinkage and the default adaptive weighting of `pmtm`. Both come from the code or its defaults.
- **`fig2a-decoding-above-chance`:** two chance levels were named without saying which decides. The code's level (64.1%) now does. The claim also says that "above chance" is read from the figure.
- **`fig2a-asr-no-effect`:** there was no outcome for a significant result with ASR lower. A significant difference in either direction now counts as not reproduced.
- **`fig2d-nested-cv-group-better`:** corrected the description of the code's tie-break error, and added that held-out predictions are not zero-padded.
- **`fig3b-classify-left` and `fig3b-classify-right`:** the expected chance level is now reported only and does not decide the outcome.
- **`figs2-patterns-similar`:** had no rule for the outcome. It is now judged by eye, as in the paper, and marked as resting on an assumption.
- **`disc-isc-less-above-chance-than-cap`:** required the effect in both conditions, which the paper does not say. The conditions are now listed as readings.
- **`figs3-entropy-individual`:** "does not change" is now "shows no significant change".
- **`results-gain-entropy-none-within`:** removed a Bonferroni variant found in neither the paper nor the code.

**Coverage:** each main finding has a claim, and every claim comes from this paper.

**Still open**
- **Delay:** the Methods shift the EEG by 54 and 70 ms, but the code applies no shift. The paper does not say whether the archived data are already shifted. This affects all the envelope tracking claims.
- **ASR power band:** the Results say 8 to 12 Hz, while the Methods, supplement and code say 2 to 8 Hz. The file follows 2 to 8 Hz.
- **Entropy increases:** the Results count 5 participants and Supplementary Figure 3 shows 3. Both are kept as readings.
- **Missing details:** the paper gives no similarity measure for the ISC patterns, and no counts or data location for the cap EEG comparison.
- **Main figures:** their images were not available, so anything read from them rests on the legends, text and plotting code.

Nothing was committed or pushed.
