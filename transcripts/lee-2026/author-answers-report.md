# Report: lee-2026-01 after the reader's answer

The reader's answer changed one claim: `fig4e-dark-active-enriched` goes from not reproduced to **reproduced**. That was the only question in `questions/lee-2026.yaml`.

## The question on `fig4e-dark-active-enriched`

**Asked:** should ripple-predictable units be compared only with units that entered the ripple model, or with all V1 units, as the paper's code does?

**Answered:** the reader amended the claim.
- **Comparison group:** all V1 units with a finite dark rate now decide the outcome. A unit without a ripple-model result counts as not predictable.
- **Variant:** the comparison within the modelled units is reported beside the main result.
- **Statement:** it no longer says "over the neurons that are not predictable".
- **Unchanged:** the expected value, the p bound and the outcome rule.

| Claim | Earlier outcome | Outcome now |
|---|---|---|
| `fig4e-dark-active-enriched` | Not reproduced | **Reproduced** |

**The numbers behind it:**

| Comparison group | Predictable units dark-active | Comparison units dark-active | Coefficient | p (claim seed) | p over five seeds |
|---|---|---|---|---|---|
| All other V1 units (decides) | 87.6% of 540 | 62.7% of 722 | 0.263 | 1e-5 | 1e-5 in all |
| Modelled units only (variant) | 87.6% of 540 | 84.1% of 452 | 0.030 | 0.28 | 0.20 to 0.38 |

- The paper gives 87%, and the measured fraction is within tolerance under all five seeds.
- Predictable units have the higher dark-active fraction than all other V1 units in every rat.

**What the outcome rests on:**
- It depends on counting 270 units that were never tested as not predictable. They have fewer than 0.1 spikes per ripple, and only 27.0% are dark-active. Among units that were tested, the enrichment is not shown.
- The results did not change, only which comparison decides. The p-values of both groups were known when the criterion was amended. The claim's notes say both.

## Other claims

No other outcome changed. In the new run, every other claim's cell printed the same text as before. Of the 29 claims, 25 are now reproduced, 4 partially reproduced and none not reproduced or blocked.

## Files and checks

- **Updated:** `4_ripples.ipynb` (claim section, conclusion and summary), the entry's `README.md`, and `attempts/lee-2026-01.yaml`. For this claim I also added a check without the duplicated units, which gives the same result, and the 0.25 and 1.0 Hz thresholds for both groups.
- **Lock and check:** the lock file did not change, and the check gives 0 errors.
- **Run:** all four notebooks passed from a clean environment, in about 37 minutes.
- **Handover:** the verifier's files are in `executed/lee-2026/handover/`.

I did not verify my own work, and nothing is committed or pushed.
