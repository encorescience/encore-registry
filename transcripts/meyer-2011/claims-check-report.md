**Checker:** `claims/meyer-2011.yaml: 52 claims, 52 quotes, 27 statistical values, 1 problems`

The one problem is p < 10^-5 in `fig10a-conjunction-spatial-contrast`. The text extraction lost the exponent sign, and I confirmed the value on PDF page 8. I also checked the signs, bounds and approximate bar heights against PDF pages 3 to 9. No expected value, tolerance or recorded statistic needed correcting.

**Changes**
- **Header:**
  - The increase-only rule for responsive neurons is now credited to the Results and Figure 3; the Methods say only "significantly different".
  - I listed two more inconsistencies in the paper, covered under the last two claims with changes below.
- **`fig7-generalized-increase`:** I added a reading of the neuron base that the Figure 7 legend allows. The criterion now says the reduced contrast is judged in the two selectivity index claims.
- **`fig6-delay-rate-feature-spatial-training`:** The statement had made the greater spatial increase a consequence of the feature decrease, which the paper does not say. The comparison can now be read with or without the baseline subtracted.
- **`response-bias`:** The criterion now says how the spatial and feature values are averaged.
- **`hemisphere-control`:** The drop in shape selectivity (46% before training) was in the expected values but not the statement, so I added it.
- **`delay-both-selective-pre-post`:** The criterion now says where the base of the 7% comes from.
- **`fig11-rate-principal-superior-post`:** The paper says the trained neurons come from "two monkeys", but the pooled stages involve three. The criterion had left this out, and now names the readings.
- **`shape-no-region-difference-trained` (new):** The Discussion says shape selectivity does not differ between regions after training. Figure 9's bars imply p near 0.02 for the percentages, and the criterion notes this.
- **`recruitment-ventral-delay` (new):** This is the Discussion's conclusion that training recruits more neurons, especially in ventral cortex and during the delay.

**Still open, because the paper does not say**
- How responsiveness is tested across stimuli, how unstable recordings are truncated, and what base the selectivity percentages use. The header names the readings.
- Which two monkeys gave the 700 and 146 neurons, and which monkey was recorded in both hemispheres.
- How latency was measured, so `latency-no-difference-pre` cannot be judged from the paper.

**Ready:** yes. The `checks` entry is dated 2026-12-22 with `ready: true`, and nothing was committed or pushed.
