**Checker:** `claims/roumi-2023.yaml: 54 claims, 54 quotes, 95 statistical values, 0 problems`

The file is ready for an attempt (`ready: true`). I checked it against the full text, the three supplementary files, the publisher's figure images and the authors' code at the cited commit. The complexities, deviant positions, cluster windows and signs, statistics and expected values agree with the paper. The `checks` entry is added, no claim id changed, and nothing is committed.

**Changes by claim**
- **Opening comment:**
  - The dataset versions the paper cites (1.0.0) are added.
  - The code calls a MEG filtering step whose settings are missing from the repository; this is now stated.
  - The code z-scores regressors over all trial types before selecting one; this is added.
  - Secondary findings without a claim are listed with the reason.
- **`fig6s1-gfp-deviant-minus-standard`:** The quote described trial selection, not the finding. It is now the figure legend, and the criterion says the negative sign is read from the figure.
- **`fig6s4-transition-regressor-latencies`:** The 250 ms search limit now has a reason, and the peak times printed in the figure are given.
- **`fig2a-dprime-complexity`, `fig2a-rt-complexity`, `behav-bracketing-surprise`:** The quotes now cover the whole statement.
- **`fig2b-surprise-improves-fit`:** New claim. Adding surprise lowers the AIC for every metric, by 18.54 on average for sensitivity and 18.49 for response time.
- **`fig2c-bracketing-lot`:** The Methods treat two bracketings of Repeat and Alternate as equivalent, which the criterion had left out. It is added with two readings.
- **`fig3a-habituation-positive-network`:** The table labels both lobule VIII clusters left. The first is now read as right, from the coordinates in the Methods.
- **`fig3s1-standard-trials-network`:** Three missing negative regions are added to the criterion.
- **`fig4-deviant-negative-network`:** The right pars triangularis is added.
- **`fig4-detected-deviants`:** The remaining positive medial frontal cluster is added to the statement, quote and criterion.

**Still open**
- The MEG filter settings, the random seeds, and the cleaning and window timing of the whole-sequence epochs are not settled by the paper or the code.
- The paper does not say whether the bracketing questionnaires were deposited, so the two bracketing claims may lack data.
- I could not compare Table 1 with the published version. The text has lost its minus signs, so the side of that lobule VIII cluster rests on the Methods coordinates.
