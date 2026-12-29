I wrote `claims/wimmer-2023.yaml` with 33 claims, and the quote checker passes: 33 quotes, 91 statistical values, 0 problems. Nothing is committed.

**Text read:** the version of record from Europe PMC (PMC9963918, JATS): main text, Methods and figure legends. I also read the full SI Appendix (Supporting Methods and Results, Tables S1–S4, Figures S1–S9) as text extracted from its PDF. I opened no figures.

**Code read:** `gewimmer-neuro/multistep_replay` at commit 1a46ec1 (2021-11-05). It holds example scripts only: preprocessing and the planning-period sequenceness analysis. Where the Methods are silent, it settles these details, which I followed:
- **First stage:** each lag gets its own regression, with all 12 states at that lag plus a constant.
- **Second stage:** one regression with forward and backward matrices for both worlds, plus self-transition and constant terms.
- **Scaling:** each trial's values are z-scored across the 60 lags.
- **Exclusions:** the first 4 trials are dropped.
- **Planning window:** 160 ms to 2.5 s.
- **Lasso parameter:** 0.002.

**Claims:**
- All 33 have quotes.
- 29 record statistics.
- 15 have expected values.
- All 33 have criteria.

They cover behaviour, decoding, lag localization, the planning/generalization and value effects, the feedback rarity effect and its controls, the RL inverse-temperature result, the double dissociation, beamforming, time-frequency and RSA.

**Details left open, with the readings named:**
- **Model direction:** (a) the task variable is the outcome and sequenceness the predictor, as the SI says; this matches z for the binary start-state outcome and t for the others. (b) Sequenceness is the outcome, as the Results wording and the figure axes read.
- **Rarity timing:** the other world's frequency is taken before or after updating with the current trial. The starting frequency is 0.5 or 0.
- **Classifier null data:** one sample at the end of fixation, or the whole 0.5 s pre-stimulus window.
- **Lag range for the permutation maximum:** 10–600 ms or 10–350 ms.
- **Per-participant effects for correlations:** separate per-participant fits, or participant-level coefficients from the multilevel model.
- **Inverse-temperature split:** the 60th percentile is taken over all trials, or over trials before a world change.
- **Structure-learning memory:** the first transition only, or all three stages correct.
- **83% better fit:** model-based against hybrid by BIC or by AIC, or against model-free.
- **Other open points:**
  - The RL fits' optimizer start points and the upper bound of the inverse temperature.
  - How coefficients become Cohen's d for the TOST tests.
  - The test for the block effect on memory.
  - Reaction-time units or transform.
  - Classifier cross-validation folds.
  - Wavelet parameters.
  - Whether the 50 ms RSA kernel is a width or a standard deviation.
  - The beamforming head model and power window.

**Inconsistencies in the paper, recorded in the claims:**
- The rarity confidence intervals have the opposite sign to the printed β (they look like the frequency coefficients).
- The hybrid model's median w is 0.802 in the SI text but 0.87 in Table S1.
- The same-start value effect prints P = 0.006 with t = 3.440, which do not match.

**Missing:**
- The paper's code has nothing for the multilevel regressions, RL models, classifiers, lag permutation, feedback-period sequenceness, beamforming, time-frequency or RSA. Those criteria rest on the Methods and SI alone.
- The paper deposited the complete behavioural data on OSF (osf.io/szjxp), not OpenNeuro. If the OpenNeuro files lack trial-level behaviour or memory probe answers, the author will need the OSF deposit.
