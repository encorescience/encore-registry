Both proposed changes are applied, because the verifier agreed with each. No proposals still stand, and nothing is committed.

| Claim | Was | Now | Why |
|---|---|---|---|
| `fig6-v1-stimulus` | reproduced | partially reproduced | With 100 pooled neurons, all 8 combinations of readings have the peak, but decoding ends by 6.0 s where the paper has 9.2 s. This holds under all five seeds. |
| `fig6-v1-choice-weak` | partially reproduced | not reproduced | Choice is weak, as the paper says, but with 100 pooled neurons it never peaks after 8 s, under any seed. |

The record now has 12 claims reproduced, 15 partially reproduced, 4 not reproduced and 15 blocked. The verifier's report expected 16 partially reproduced, but its numbers add to 47 for 46 claims. The record notes this.

**Other updates**
- **Corrections:** I made the ones the verifier asked for in the notebook, README and record. `fig6-v1-stimulus` is no longer marked seed-sensitive, and `fig6-v1-choice-weak` now depends on the assumed stimulus onset.
- **Notebook code:** the variants cell now scores the two V1 claims on the 8 combinations with 100 pooled neurons. The decoding cells also print those outcomes for each seed.
- **Round 3:** it is recorded under `verifications` with a result for each of the two claims.

**Open points**
- **`fig6-fmc-choice` stays partially reproduced:** it is not held to the 100-neuron requirement as the V1 claims are, and with 100 pooled neurons it would be not reproduced. No change was proposed for round 3, so the record states this and leaves it to a new attempt.
- **The check depends on an environment variable:** `python tools/entry.py all entries/goard-2016` passed (0 errors, 405 s) with `ENCORE_LOCAL_DATA=/tmp/dryad/km140`. Without that variable it stops on one error, "names a local path", for `goard.py`. I did not change that file, and an earlier round reported the same error.
