I wrote `claims/kanitscheider-2015.yaml`. The quote checker passes with 27 claims, 27 quotes, 0 statistical values and 0 problems. Nothing is committed.

**Text read:** the version of record (PMC4451760, Europe PMC full-text XML): main text, Methods sections 1 to 9, the figure legends, and the whole supplement (S1 Text and the legends of S1 to S7 Fig). The flattened text in `paper/` drops the display equations, so I read Eqs 1 to 34 from the same Europe PMC XML. The text does not give the trial grid or the units of Figs 6 and 7, so I read them off the published figure images: T = 50, 75, 100, 150, 300, 600, 900 for the V1 data, and information in rad⁻².

**Code:** the paper's code is part of the CRCNS infe-1 package itself. Since I may not open the dataset's files, I did not read it, and no repository or commit is recorded. The file asks the author to follow that code wherever it settles a detail named as open.

**Claims:** 27 findings, every one with a quote. The paper reports no statistical tests, so there are no statistics. 26 claims have a criterion; the other one is judged on its expected values alone. 18 claims have expected values.
- **V1 recordings (12 claims):** Fig 6 (the gap between the decoder's two bounds, how many trials the bias-corrected estimator needs, firing rates, percent correct), S4 (mean squared error), S5 (I_shuffle and I_diag), and Fig 7C (short count windows).
- **Model simulations (15 claims):** Figs 1, 2, 3, 4, 5 and 7A-B, and S1, S2, S3, S6 and S7.
- Only the N = 50, g = 30 claims (Figs 1, 2A, 4, 5, and the 11.3 spikes count in Fig 7A-B) can use the synthetic data in infe-1. The rest need new simulations: Fig 2B-D, Fig 3, g = 1, and the S1 Text, S2, S6 and S7 models.

**Details the paper leaves open, with the readings named:**
- **Asymptotic value:** (a) the bias-corrected estimate at T = 900, or (b) the mean of the decoder's training and validation values at T = 900.
- **Decoder on all 900 trials:** one random split, or the mean of 100. The learning rate and the scale of the starting weights are not given.
- **"Within 10% with N trials":** at that T only, or at that T and every larger one.
- **Population firing rate:** pooled over both stimuli of the pair, or for each stimulus apart.
- **Percent-correct conversion:** Φ(dθ√I/2) or Φ(dθ√I/√2). Checked by eye against Fig 6's plotted values, the first gives 77, 61, 92 and 70%, as the paper reports.
- **Silent-trial fraction:** over the trials of the one condition, or over all conditions.
- **Simulated experiments:** subsample the deposited synthetic trials, or regenerate them from the model. The ground truth for I_shuffle and I_diag comes either from the model's analytical moments or from all 100,000 trials.
- **Other choices:**
  - "Conditions" in S4 means either the four stimulus conditions or every condition and trial-count pair.
  - The S5 condition is either the 7 deg no-noise one or all four.
  - Crossing points are found by interpolating in log T. This is a standard choice the paper does not make.
  - Where the paper uses "unbiased" or "significantly worse" without a test, I read them against the 10% band the paper itself uses.

**Missing from the paper:**
- The population sizes in Fig 2B.
- The parameters of the S1 Text model (tuning width, amplitude distribution, dθ), and those of the S6 model.
- The percent-correct formula.
- The decoder's training settings.

The Fig 7C claims need counts for 50 and 100 ms windows. If the dataset holds only 250 ms counts (its description mentions only "spike count responses"), they cannot be tested.
