`claims/speed-2020.yaml` is ready for an attempt (`ready: true`). I found no wrong printed values; the faults were mostly in the criteria. I corrected those and added one missing claim.

**Checker:** `claims/speed-2020.yaml: 50 claims, 47 quotes, 46 statistical values, 2 problems`

The two problems are p-values printed only in the supplement (0.16 in `figs3`, 0.31 in `figs5`). I confirmed both by reading. With the supplement's text added, the checker reports 0 problems. The supplement is not under `paper/`, so I fetched it, the peer review file and the main figures from the public PMC bucket the header names.

**Changes, by claim**
- **Header:**
  - Added the contrast units for the gain analysis: the supplementary axis is twice the deviation from grey.
  - The unstated samples now include those of the signed-rank and sign tests.
  - The 0.075 to 0.15 s LFP window is marked as one the paper uses only for probes.
- **`text-lfp-same-time-constant`:** added. The Results say twice that LFP growth shares the time constant of the behavior. The limit for "same" is this file's choice and is labelled so.
- **`figs1d`:** the criterion now tests the reduction (p = 0.04) that the statement claims.
- **`fig1gj`:** the sign test was given as over sessions, which the paper does not say. Sessions and blocks are now both readings.
- **`fig3b` outside RF:** says which response measure decides.
- **`figs4c`:** the unit is confirmed as microvolts from the page image.
- **`figs10` (spiking):** says how the claim is judged, and notes that 100% gratings conflict with the 90% maximum in the Methods.
- **`figs10` (LFP):** added the printed 95% interval.
- **`figs7`:** added the eight p-values printed in the panels.
- **`figs8`:** now needs p >= 0.05, to match "does not differ". Pairing by neuron is marked as an assumption.
- **`text-noise-correlations-reduced`:** the spike train bin is named as open (25 ms or 1 ms). This also applies to `fig5a` to `fig5c`.
- **`fig6b` L4:** the figure's arrow is near -0.2, not the printed -0.07, so the median is to be shown too.
- **`fig7d` SD:** the tolerance on the 23% is now the printed 1.1, not an unexplained 2.3.
- **`figs6`:** the totals of 106 FS and 306 RS neurons are now in the expected values.

**Still open**
- The paper contradicts itself in two places: the chance-level test in Fig. 1c, and contrast gain for RS neurons. On the second, results equal to the paper's own would count as partially reproduced.
- The gamma band, layer and dB reference are given nowhere, so both gamma claims depend on the deposited code.
- The rounded RS rates in Fig. 3f give 16%, against the printed 13%.
- `figs11b` rests only on 2016 recordings for which the paper names no public deposit.
- I did not read the dataset's code or the prior study the Methods cite (Speed et al. 2019).

Nothing was committed or pushed.
