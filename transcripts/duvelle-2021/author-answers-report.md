There was one question, about fig1i-time-per-box. Its answer changes that claim's outcome from partially reproduced (resting on an assumption) to reproduced. No other claim was affected.

**Question: fig1i-time-per-box.** I had asked whether the variable should be the time spent in each box in seconds, not its proportion of session time. A proportion sums to one in every session, so it could not give the session term F(4, 216) = 1.2 in Table 1 row I. The reader agreed the claims file had misread this and changed the criterion to time per box in seconds. The two readings, the terms tested and the threshold stayed the same.

What I changed:
- **Notebook:** the claim's cell now tests the deposited per-box times in seconds. I checked that they add up to the session duration exactly. The proportion analysis stays in as a variant. The result text and the summary table are updated.
- **Attempt record:** I rewrote the claim's notes and deviation to say what the answer changed, and removed `assumed: true`. I also removed the `methods_unavailable` finding that asked the paper's authors about this ANOVA. Both readings now agree, so the outcome no longer rests on choosing one.
- **README:** the counts are now 25 reproduced, 8 partially reproduced, 2 not reproduced, 0 blocked.

| Claim | Earlier outcome | Outcome now |
|---|---|---|
| fig1i-time-per-box | partially reproduced, resting on an assumption | reproduced |

With seconds, every term is non-significant under both readings:
- **Reading (a), two-way ANOVA on box and session:** box F = 1.11, p = 0.34; session F = 1.97, p = 0.097; interaction F = 0.28, p = 0.99.
- **Reading (b), one-way ANOVAs on session:** p ranges from 0.29 to 0.85 across the four boxes, and session duration gives F = 0.79, p = 0.53.
- **Mean session duration:** 22.78 min, within the expected 23 ± 2.3 min.

Earlier, with proportions, reading (a) found a box effect (F = 5.76, p = 0.0007) and a session term stuck at F = 0. One difference from the paper remains as a recorded deviation: this ANOVA has 580 error degrees of freedom, against the paper's 216.

I locked the entry, then ran check and the full notebook run (`entry.py all`): 0 errors, and the notebook ran through in 213 s. The handover package is in `executed/duvelle-2021/handover`. The lock file came out unchanged. I did not verify my own work, and nothing is committed or pushed.
