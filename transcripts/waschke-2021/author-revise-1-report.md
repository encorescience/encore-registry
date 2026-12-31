The round 1 revision of `waschke-2021-01` is done, apart from a few items listed at the end. The full run passed in 36 minutes and the entry's checks give 0 errors. The new numbers match what the notebook, README and attempt record say. Nothing is committed or pushed.

**Main change:** the verifier was right that the authors' processed EEG was public and unused. The analysis now starts from their cleaned epochs. The cleaning I used before (ICLabel, an automatic artifact classifier) had caused most of the failures: its exponents correlated 0.44 with the authors' own, and the new ones correlate 0.95.

## Outcomes
There are now 24 reproduced, 6 partially reproduced, 5 not reproduced and 4 blocked. Ten of these changed:

| Claim | Before | Now |
|---|---|---|
| `fig3b-central-weaker-flattening` | partial | reproduced |
| `fig4a-auditory-tracking-electrodes` | not reproduced | reproduced |
| `fig4a-visual-tracking-electrodes` | not reproduced | reproduced |
| `supp1-cz-tracking-model` | partial | reproduced |
| `supp2-oz-tracking-model` | not reproduced | reproduced |
| `fig4s7-tracking-controlled-for-performance` | not reproduced | reproduced |
| `fig4s5-canonical-trf-predicts-exponents` | partial | reproduced |
| `fig5a-pls-latent-variable` | not reproduced | reproduced, by the paper's test only |
| `fig4s2-parameterization-fit` | not reproduced | partial |
| `fig4s6-exponent-models-fit-better` | not reproduced | partial |

The verifier had disagreed with three outcomes:
- **`fig3b-attention-roi-interaction` and `fig4s4-backward-model-visual-only`:** I kept both as reproduced. With the new data, both readings of each test now agree.
- **`fig4s1-erps-do-not-track-exponents`:** the disagreement stands. The claim's own seed gives p = 0.049, so it stays not reproduced, marked as depending on the seed.

## Added or corrected
- **New link claim:** `link-osf-epochs` shows that the authors' epochs are the dataset's recordings, in all 24 participants. I set its thresholds after seeing the fit, and the record says so.
- **Partial least squares:** the verifier's point holds. The paper's test gives p below 0.05 in 82% of simulated data sets with unrelated behaviour. The four claims on tracking and behaviour therefore carry almost no evidence either way.
- **Voltage:** my suggestion that the paper used voltage was wrong. That finding is replaced in its place in the list.
- **Extra checks:** I added 10,000-permutation cluster tests, more ridge parameters and lag ranges, and a comparison with the authors' exponents and printed tables.
- **Findings:** three new ones about the paper are at the end of the list.

## Judgement calls for round 2
- **Resolution:** I kept the Methods' 0.5 Hz, although the authors' files use 0.25 Hz. At 0.25 Hz `fig4s2-parameterization-fit` would be reproduced, and `fig4b-auditory-attention-improves-tracking` would be at least partial (p = 0.051 and 0.048).
- **`fig4s6-alpha-visual-one-electrode`:** its two readings give different outcomes, and I kept not reproduced.

## Not done
- The PLS toolbox was not run because it needs MATLAB; I read its source instead.
- I made no maps or spectra of the components ICLabel removed, since it is now only a variant.
- I did not find why the printed intercept at Cz and the resting-exponent effects differ from the authors' files.
