Round 3 is applied. The verifier agreed with all three proposed changes, so three outcomes changed and no proposals still stand.

| claim | before | now |
|---|---|---|
| `table2-time-constants` | partially reproduced | **not reproduced** |
| `table2-impulse-counts` | not reproduced | **partially reproduced**, sensitive to the seed |
| `table3-simulated-recovery` | partially reproduced | **not reproduced** |

- **`table2-time-constants`:** 0 to 5 of the 12 values are within 10% in all 16 runs, and a partial outcome needs 6.
- **`table2-impulse-counts`:** the verifier agreed only weakly. The ranking of participants matches the paper under the claim's seed, but not under every seed. The counts themselves are 1.6 to 10.1 times the paper's.
- **`table3-simulated-recovery`:** only the R2 part of the criterion holds, in every draw, and a partial outcome needs two of the three parts.

The record now has 9 claims reproduced, 2 partially reproduced and 2 not reproduced; the other ten outcomes are unchanged.

**Record**
- The three claims now take their values, notes and cells from `paper_order.ipynb`, which follows the paper's order of steps.
- I removed the seed-sensitive flag from `table2-time-constants` and `table3-simulated-recovery`, because every seed or draw gives the same outcome.
- I reworded one deviation of `table2-goodness-of-fit`, because it referred to the old description of `table2-time-constants`.
- Round 3 is recorded under `verifications` with one result for each of the three claims.
- The notebooks, README and helper docstring match the record.

**Limits now stated**
- Both "not reproduced" outcomes may be failures of this implementation. In the paper's order it passes at most 4 of 12 simulated cases.
- The effects of the 30-step limit on GCV-FOCUSS+ in later rounds and of removing impulses below 0.01 in every round were not measured.
- The z-scored input and the later counting segment were not run in the paper's order.

**Checks:** the full re-run passed for both notebooks (29 minutes each) and the entry check gives 0 errors. The new outputs match the previous run apart from timings and a few small numerical differences, none of which affects an outcome. Nothing was committed or pushed.
