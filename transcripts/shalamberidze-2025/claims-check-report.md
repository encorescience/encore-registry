**Checker result:** `claims/shalamberidze-2025.yaml: 30 claims, 30 quotes, 27 statistical values, 0 problems`

The file is **ready** for an attempt (`ready: true`). I found no wrong statistic, expected value, source or quote, and no claim from outside this paper. No PDF was supplied, so I checked the figure claims only against the legends and the Results text. No claim ids changed.

**Changes to claims**
- **`pz-less-variance-than-fz`**: the statement covered all Pz models, but the quoted sentence is about parietal power only. I narrowed the statement and criterion to the Pz power model. The Pz oscillation model is now reported but does not decide the outcome, and it is no longer in `depends_on`.
- **`fig3-reliability-plateau`**: the paper does not say whether Fz and Pz entered the bootstrapped regressions separately or together. This is now named as open, with both readings.
- **`asymmetry-osc-model-not-significant`**: added that the Discussion calls the F8-F7 eyes-open predictor "a weak trend".

**Changes to the opening comment, which the criteria cite**
- Three points are now marked as inferred, not stated by the paper: averaging a condition's two phases, two-sided tests without correction, and the tables' "beta" being standardised.
- Two open details are now named: whether the logarithm of power is taken before or after averaging, and which participants were excluded.
- One inconsistency is added: eyes-closed alpha oscillations at Fz have a Bayes factor of 3.22, above the paper's threshold of 3, but only p < 0.1.

**What remains open**
- The Discussion says power and oscillations differ significantly between eyes open and eyes closed, but the paper prints no test or value. There is still no claim for it.
- The paper does not give the power scale, final reference, filters or electrode mapping. Outcomes that depend on them rest on assumptions.
- The paper gives no measure of the Figure 3 plateau and does not say how segments were drawn, so those decision rules are readings.
- The paper names no Bayesian priors. The JASP defaults in the criteria are not from the paper.
- The two Bayes factor claims have no `statistics` entry, because the schema accepts only p-values and intervals there. Their values are under `expected`.
