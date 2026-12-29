# Verifier report, round 3

The attempt record has a `proposed` outcome on 3 of its 13 claims. I agree with all three; the agreement on `table2-impulse-counts` is weak and has conditions. Cell numbers refer to `paper_order.ipynb` unless marked "main". I did not re-run anything. I read the code and recomputed the impulse-count tallies and rankings from the printed values, and the time-constant tallies wherever the fitted times are printed.

| claim id | proposed outcome | agree? | my outcome if different | reason |
|---|---|---|---|---|
| table2-time-constants | not_reproduced | **yes** | – | Between 0 and 5 of the 12 values are within 10% in all 16 runs (cell 8), and partial needs 6. Under the claim's seed with resampling (a), 3 are within at p = 0.5 and 2 at p = 1. The smallest squared error over 50 starts gives 3 and 1. |
| table2-impulse-counts | partially_reproduced | **yes, weakly** | – | No count is within 10% in any run. Participant 4 is lowest and participant 5 highest under the claim's seed, at both p values and both resamplings (cell 10). The criterion calls that partial. It must be marked seed-sensitive. |
| table3-simulated-recovery | not_reproduced | **yes** | – | Only the R2 part holds, in all five draws at both p values (cell 14), and partial needs two parts. In the deciding first draw, both tau errors are below 10% for 3 of 6 participants (p = 0.5) and 1 of 6 (p = 1). Counts are off by up to 29 and 159. |

## Was the choice made to reach the result?

All three proposals rest on using FOCUSS+ once per start.

- **The choice comes from the paper.** The last paragraph of Methods 1.2.2 and the claims header both describe this order, and I asked for these runs in round 2.
- **It was not selected for agreement with the paper.** It weakens two outcomes and strengthens one. The p values, seeds, number of starts and kappa carry over from the main notebook or the header.
- **The code does what is claimed.** With `restart=False`, `deconvolve` calls FOCUSS+ once per start, then warm-starts GCV-FOCUSS+ from the previous u. The fits are computed from the checksummed recordings, and the paper's values enter only the comparison and the simulated-data check.

**A qualification to my round-2 wording.** An earlier paragraph of Methods 1.2.2, describing the u step, says "We initialize GCV-FOCUSS+ with the result from FOCUSS+ and then run the IRLS until convergence". Read alone, that could allow FOCUSS+ in every round. The last paragraph is more explicit and the claims header adopts it, so I keep the one-initialisation order. The text is less absolute than I made it sound.

## Notes on each claim

**table2-time-constants**
- The result does not depend on p, resampling, seed or convergence. With 120 rounds, 4 to 6 of the 6 kept starts converge, and the number within 10% stays the same.
- Even with FOCUSS+ in every round, the smallest-error solution over 50 starts gives 4 of 12 (main, cell 28).
- The z-scored cvxEDA input was not run in the paper's order. It gave 7 and 6 of 12 with FOCUSS+ in every round (main, cell 25). The header does not list it as a reading, so this does not block the change, but the record should state the gap.

**table2-impulse-counts**
- **For partial:** at p = 1, the header's standard choice, with 10 starts, the ranking holds under the claim's seed, in 3 of 5 seeds, under resampling (b), and with 120 rounds. It also holds in the smallest-error solutions, by one impulse (72 against 73).
- **Against partial:** at p = 0.5 it holds in only 1 of 5 seeds and fails in the smallest-error solutions, where participant 3 is lowest (cell 8).
- **Missing from the record:** the main notebook's own run of this order at p = 0.5, with 5 starts and other random starts, also fails the ranking: 93, 55, 33, 35, 82, 63 (main, cell 31). The record's note on this claim should mention it.
- **Size of the mismatch:** "2.1 to 9.3 times the paper's" is right for the claim's seed under (a) at 30 rounds. Over all 16 runs the range is about 1.6 to 10.1 times.
- **Meaning:** this outcome shows agreement on which participants are lowest and highest, not on the counts. The outcome note should say so.

**table3-simulated-recovery**
- No draw comes close to partial. Both tau errors are below 10% for at most 3 of 6 participants, where 5 are needed, and every draw has a count off by more than 3.
- The simulated truth is this attempt's own fit, as the criterion requires. Only 1 of the 6 kept fits had converged at each p value (cell 8). The trains hold 41 to 79 impulses at p = 0.5 and 64 to 325 at p = 1, against the paper's 8 to 35.
- The five draws vary the noise and the starts, not the truth. The test was run only with resampling (a) and 30-round truth fits.

## Limits to state beside the outcomes

1. **The failures may belong to this implementation.** In the paper's order it passes at most 4 of 12 simulated cases at any setting tried (cell 4). The notebook and README say this, and it should stay beside both `not_reproduced` outcomes.
2. **An implementation detail is misstated.** After the first round, `recover_u` limits GCV-FOCUSS+ to 30 iterations. The record says at most 100, and the paper says "until convergence". The code also applies the 0.01 amplitude cut in every round, while the paper says "finally". No output shows the effect of either. The record should list both as choices.

## Claims file

I found no misreading of the paper that affects these three claims. The criteria are applied as written.

## If the changes are accepted

The record would hold 9 reproduced, 2 partially reproduced (`table2-impulse-counts`, `fig4-participant2`) and 2 not reproduced (`table2-time-constants`, `table3-simulated-recovery`). `table2-impulse-counts` needs `seed_sensitive: true`, which its record entry does not have now. `table2-time-constants` and `table3-simulated-recovery` are marked seed-sensitive, but their proposed outcomes are the same under every seed or draw run in the paper's order, so that flag should be reviewed. The `measured` values and notes should come from `paper_order.ipynb`, and each entry's `notebook` and `output` should point there. That notebook does not appear to label its outputs by claim id.
