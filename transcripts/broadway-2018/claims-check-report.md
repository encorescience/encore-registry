**The claims file for `broadway-2018` is ready for an attempt (`ready: true`).** I found one real error in a criterion and fixed it. The other edits are clarifications.

**Checker:** `33 claims, 31 quotes, 39 statistical values, 2 problems`
- All quotes match, and the file fits the schema.
- The two problems are "value not found" for -.243 and -.382. Both are in the text as upper confidence bounds; the checker does not match negative decimals printed without a leading zero.

I also recomputed most of the printed tests on K, KΔ and KΔDD from Tables 1 and 2. They agree with the paper, apart from the inconsistencies noted below.

**Changes, by claim**
- **`omnibus-ancova-condition-by-drug` (the error):** the criterion let the data decide how Ospan was scaled and fell back on z-scored Ospan. It is now judged on raw Ospan, marked as an assumption, with the z-scored result shown.

| | Condition x Drug F | Other effects |
|---|---|---|
| Printed | 4.475 | p > .802 |
| Raw Ospan | 4.46 | smallest p = .803, leaving out the main effect of Ospan |
| z-scored Ospan | 0.20 | condition p < .001, so the claim could never be reproduced |

- **`dprime-same-results`:** the list of nine tests is now marked as this file's reading of "in all respects". The readings for unanswered trials were added.
- **`fa-in-subsample`:** it now says how unanswered probes count.
- **Opening comment:** it now gives the recomputed Ospan evidence. It also notes that the printed corrected p < .001 for Condition 3 against 3+2 comes out near .003 from the tables; both are significant.

No statement, source, quote, statistic, expected value or claim id changed. Every main finding has a claim, and none comes from outside the paper.

**Still open**
- **Ospan scaling:** the paper says "normalized", but some printed results fit only raw Ospan and one (distractor filtering, F < 1) fits only z-scored. Only the authors can say what was run.
- **Not stated in the paper:** how unanswered trials were treated, the denominator of the FA-in rate, the d' correction, and the N of the second Meng test. The alternative readings stay in the file.
- **Low-Ospan KΔ standard errors:** these are misprinted, so 10% tolerances stand there.
- **Figures:** I could not check them, as no PDF or images were supplied.
