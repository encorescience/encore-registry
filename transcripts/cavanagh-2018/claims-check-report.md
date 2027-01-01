**The claims file is ready for an attempt (`ready: true`).** Checker result: `claims/cavanagh-2018.yaml: 35 claims, 35 quotes, 15 statistical values, 0 problems`.

I read the file against the full text and against the authors' scripts, fetched again from the link it records. I had no figure images and did not look at the dataset. No quote, statistic, expected value, tolerance or claim id changed. Each main finding has a claim, and no claim comes from outside the paper.

**Changes to the shared methods**
- **E (permutation test):** the authors' code shuffles all 50 rows without keeping pairs in every paired test. The file said this only for a single group against zero. Swapping within pairs is now the variant for all paired tests, and how clusters are joined is stated.
- **O2 (sign of the change):** the Figure 4C legend gives first minus last, unlike the Figure 2 legend.
- **O5 (confidence):** the code's signed score belongs to the control class, so the signed variant would have come out reversed.

**Changes by claim**
- `table1-groups-matched`: notes that the quote covers only education and premorbid intelligence. The rest is read from Table 1.
- `fig1-standard-enhanced-in-pd`: the paper marks 400 to 700 ms for the topographic plots, not for the "late" effect. Using it for "late" is now named as a choice.
- `fig1-novel-enhanced-on`: the statement called the OFF trend "not significant", which the paper does not say. It now follows the paper's wording.
- `p3a-highpass-1hz-reverses-trend`: no script makes the 1 Hz files, so the filter used is now marked as an inference.
- `no-on-off-eeg-differences`: notes that the scripts hold no ON against OFF time-frequency test.
- `fig5c-confidence-years-dx-on-only`: under reading (b), OFF must now show no correlation in any of the three conditions, as the Figure 5 legend says.

**What remains open** (all recorded in the file)
- The sign of the change over trials: the paper contradicts itself. Claims on direction follow the words of the Results, and a significant effect of the opposite sign counts as partial.
- The blink components were chosen by eye, so they cannot be repeated exactly.
- The FFT feature is "power" in the Methods and amplitude in the code. Both are run.
- Neither the paper nor the scripts say how confidence was correlated with years since diagnosis, or how the tertile difference was formed for classification.
- The paper gives no numbers for "common pattern", "specific", "similarly" or "slightly". The rules for these and for partial outcomes are the file's own.
