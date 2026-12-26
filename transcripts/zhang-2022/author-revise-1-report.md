I've worked through every point in the round-1 report for `zhang-2022-01`. Four outcomes changed. The final `python tools/entry.py all entries/zhang-2022` run passed with 0 errors, in about two minutes. The record now has 22 reproduced, 9 partially reproduced, 2 not reproduced and 8 blocked. Nothing is committed or pushed.

## Outcomes that changed
All four follow from the verifier's problem 2. My code counted a cell as BC-TD (between-compartment tetradirectional) if any three compartments passed both tests, which is looser than reading (b) in the claims file. Applied as written, readings (a) and (b) pick the same six cells, not nine.

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig2a-bc-td-share` | reproduced | partially reproduced | 6/67 = 9.0%, accepted range 11.7 to 14.3% |
| `fig2a-bc-td-single-compartments` | partially reproduced | not reproduced | TD scores are significantly below zero in two compartments, and three medians miss |
| `td-unclassified-share` | reproduced | partially reproduced | 33/67 = 49.3%, accepted up to 47.3% |
| `fig10c-tuning-width` | partially reproduced | not reproduced | BC-TD against HD cells gives p = 0.21 with six cells |

The nine-cell group matches the paper's count, so it is shown as a labelled variant, but it decides nothing. With it, all four claims would keep their earlier outcomes.

## Corrected
- **Vector length helper:** the unexplained 0.039 difference was a bug that put the last heading bin at the wrong end. It is fixed, and the largest difference is now 0.0004. It only fed variants.

## Added
- **Door-closed trials, relative to the box:** the hierarchy pattern remains in 26 or 27 of 71 HD cells. All of them are in sessions where each odour had its own trial. Within a single trial, HD cells keep their direction across different odours in 46 of 46 pairs, so the change follows the trial and not the odour. The outcome stays reproduced and rests on the first box baseline.
- **Per-compartment shuffle thresholds, five seeds:** BC-TD is 5 or 6 cells when scaled to the deposited thresholds and 7 to 9 when not, so that count depends on this choice.
- **Medians from spike headings:** these are further from the paper than the deposited ones for every group tested.
- **Smaller outputs:**
  - TD scores per cell in the dark trials
  - the relevant lines of the deposited code
  - all table columns and the README text
  - the recording-site counts from Table 2
  - the egocentric test without the cells that lack results

## Where I differ from the verifier
- **`fig5c-md-in-cylinder`:** the verifier expected the medians to fail without rat 911's cell. They fall within tolerance (0.159 and 0.167). Nothing says which cell the paper left out, so I kept the outcome as partial.

## Not done
- **Theta strength and egocentric maps:** these can't be recomputed, because the deposit has no LFP or positions.
- **12 ms burst window:** the deposited code has no burst function, so this value rests only on the match with the `burst_index` column.
- **Question for a reader:** none was added, because the verifier found no misreading of the paper. The reference frame missing from `fig6b-dwell-times-uniform` is recorded as an assumption and as a question for the paper's authors.
- **Critical findings:** none are rated critical, so round 2 has none to review.
