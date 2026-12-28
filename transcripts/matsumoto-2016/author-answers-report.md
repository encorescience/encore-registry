Both questions are answered, and both affected claims were re-run on the amended criterion. Neither outcome changed, but `fig5s1h-air-puff-below-nothing-share` now rests on an assumption.

Both questions asked which test decides whether a single neuron responds less to Odor C than to Odor B. The reader amended both criteria. They named the unpaired t-test alone and now name two readings:
- **(a)** the unpaired t-test, which the paper best supports.
- **(b)** the t-test or the rank-sum test, chosen for each neuron by the Methods' normality rule.

If the two disagree, (a) decides and the outcome is marked as an assumption. The rank-sum test for every neuron stays a variant that does not decide.

| Claim | Earlier outcome | Outcome now | (a) t-test, low vs high | (b) chosen by normality, low vs high |
|---|---|---|---|---|
| `fig5s1h-air-puff-below-nothing-share` | Not reproduced | Not reproduced, on an assumption | 24/40 vs 13/34, p = 0.062 | 25/40 vs 12/34, p = 0.020 |
| `fig5s2c-late-discrimination-share` | Not reproduced | Not reproduced | 9/13 vs 8/17, p = 0.22 | 9/13 vs 6/17, p = 0.065 |

- **`fig5s1h-air-puff-below-nothing-share`:** the readings disagree, because (b) would reproduce the claim. The outcome follows (a), as the criterion says.
- **`fig5s2c-late-discrimination-share`:** both readings fail over all neurons, so no assumption is needed. Under (b) both shares are within tolerance, but the difference misses significance. That result depends on the one neuron the files hold beyond the paper's 12: (b) reproduces the claim in 44 of the 143 ways of leaving out two neurons, and (a) in none.

**A choice I made:** the paper does not say on which values, or at what level, it tested normality. I standardized each odor's trial rates and required p of 0.05 or more for both odors, and recorded this as a deviation. Other values and levels give the same outcome for both claims. A t-test without equal variances gives the same counts as (a).

**What I updated:**
- **Entry:** the helper module, the notebook with its conclusions and summary, and the README.
- **Attempt record:** the two outcomes, plus finding 8, which asks the paper's authors which test they used and how they tested normality.

No other outcome or finding changed, and I did not edit the claims or questions files.

The entry is locked, its check gives 0 errors, and the notebook ran from a clean environment in 34 s. The handover package is in `executed/matsumoto-2016/handover/`. I did not verify my own work, and nothing is committed or pushed.
