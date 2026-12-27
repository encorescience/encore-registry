**One outcome changed, and no proposals stand.** The final re-run passed with 0 errors, and nothing is committed.

| Claim | Before | Now |
|---|---|---|
| `fig3a-pressure-dependence` | partially reproduced (not reproduced proposed) | not reproduced, on an assumption |

This was the only proposal, and the verifier agreed with it. Counting each tissue once, 20 against 10 mmHg has p = 0.12. The criterion needs both comparisons with 10 mmHg to hold, even for a partial result.

The attempt now has 14 claims reproduced, 4 partially reproduced, 4 not reproduced and 17 blocked.

**Limits the verifier asked to have stated:** these are now in the notebook conclusion and the attempt notes. I added a few lines to the claim's cell to compute the numbers.
- **The test could hardly have passed.** With two tissues at 10 mmHg, the smallest possible p is 0.047 when the 60 mmHg responses are the largest, as the verifier found, and 0.042 in any order. The outcome is not evidence against the paper's finding, and the README and notebook summary say so too.
- **The excluded tissue does not change the outcome.** The verifier could not test this. With the viability rule dropped, p = 0.053, so the claim is still not reproduced.
- **The claims file's "any combination" rule does not rescue the claim.** It covers the medians and not the tests. Counting every distension would still give reproduced, so the outcome stays marked as resting on an assumption.

Round 3 is recorded under `verifications` in `attempts/elfers-2023-01.yaml`, with the verifier's reason, lightly condensed, and my response.
