The round-1 revision of `bullock-2026-01` is finished. The entry re-ran clean (0 errors, about 4 minutes), and I updated the conclusions, summary, README and attempt record from the executed outputs. Of 52 claims, 24 are tested: 9 reproduced, 5 partially reproduced and 10 not reproduced. The other 28 are blocked. Nothing is committed.

## Outcomes that changed

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig2d-lfp-peak-times` | partial | not reproduced | Neither peak time is within tolerance, and the criterion names no partial outcome. |
| `fig2d-gp-lfp-peaks-later` | reproduced | partial | Drawing as many sites as each region has gives an interval that includes 0. The earlier 20 draws came from only two values. |
| `fig2c-su-stimulus-modulation` | reproduced | not reproduced | The published code's test found the two units, but neither stands out from data with the response removed (p = 0.07 to 0.27). |
| `fig4-secondary-components` | partial | not reproduced | With enough cross-validation repetitions, all five seeds pick the same lambda, and LFP is then higher than units. |
| `fig2c-su-inc-dec-counts` | blocked | not reproduced | The partial outcome could be tested, so I tested it. |
| `fig3a-gp-inverted-u` | blocked | not reproduced | The order could be tested. It is middle, soft, loud, where the paper has middle, loud, soft. |

The first four now match or go beyond the verifier's view. For `fig2c-su-stimulus-modulation` the verifier would give partial, and I recorded that disagreement.

## Added or corrected
- **Sliding-window test:** on the real data with the response removed, the published code's version finds responses in 41% of LFP sites and 69% of units. It is now used only to compare STN with GP, where the stricter version leaves too few sites. I added this as a finding about the paper's code.
- **Noise blocks:** the permutation test now uses the 10-trial blocks the Methods describe. My first version merged neighbouring blocks. No outcome changed because of this, but `fig3e-lfp-proportions` is now marked as depending on the seed.
- **Outputs the verifier asked for:**
  - autocorrelation of each site
  - silent-gap and speech-mark checks
  - weights and variance per unit
  - a plot of the noise component
  - the bootstrap reading of unit types
- **Wording:** the stimulus-response result is now described as weak evidence. The caveat about DM1037's unconfirmed neural clock sits beside the timing claims.
- **Download retries:** the paper's code host kept returning 503 errors, so the helper now retries.

## Not done
- **`noise-coding-more-common-in-units` stays blocked.** The verifier noted it meets its own criterion, but the protocol blocks a claim that depends on a blocked one. The notes say so.
- **The paper's Source Data files were not used.** They were not supplied with the text. The notebook names them as a route for a later attempt.
- **No question for a reader was added**, because the verifier found no misreading in the claims file that changes a test.
