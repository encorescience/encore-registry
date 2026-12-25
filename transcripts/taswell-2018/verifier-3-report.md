# Verifier report, round 3: Taswell et al. (2018) on DANDI:002098

Cell numbers count from 0 in the re-executed notebook. I read the code and saved outputs and re-ran nothing. `docs/protocol.md` was not among my materials, so I could not check its definition of `blocked`.

**Counts, from the claims file and the attempt record:** there are 53 claims and 53 outcomes, with the same ids. 31 are reproduced, 12 partially reproduced, 10 not reproduced and none blocked; 13 are marked `assumed`. One outcome carries a `proposed` entry.

| Claim id | Recorded | Proposed | Agree? | My outcome if different | Reason |
|---|---|---|---|---|---|
| inverse-temperature-by-task-not-group | reproduced (assumed) | blocked, `methods_underspecified` | **Yes** | – | Under reading (a), on which the criterion judges the absences, the upper bound on the inverse temperature decides the outcome (cell 140). The paper gives no bound, optimizer or code, and the likelihood gives no usable choice between bounds of about 20 and 1000. |

## The check

**The numbers derive from the data.**
- Cell 140 refits the CUE model to all 528 sessions at eleven upper bounds, changing only that bound.
- It uses the same ANOVA and outcome rule as the claim cell (137).
- Its row for a bound of 50 matches seed 0 of cell 137: Task p=0.0031, Group p=0.1601 and Group by Task p=0.2374.
- The total likelihood never falls as the bound rises, as it should.

| Upper bound | Task p, (a) | Group p, (a) | Group by Task p, (a) | Outcome, (a) | Outcome, (b) |
|---|---|---|---|---|---|
| 2 to 20 | 0.17 to 0.99 | 0.70 to 0.93 | 0.32 to 0.79 | partially reproduced | reproduced |
| 30 to 100 | 0.0007 to 0.025 | 0.077 to 0.35 | 0.15 to 0.48 | reproduced | reproduced |
| 200 | 0.0004 | 0.016 | 0.035 | not reproduced | reproduced |
| 500 and 1000 | 0.0012 and 0.0054 | 0.0041 and 0.0047 | 0.011 and 0.016 | not reproduced | partially reproduced |

**The criterion is applied as written.** The rule in cell 137 matches the claims file in all three outcomes. The criterion says that the optimizer, bounds and starts are not given, and it names no bound. I found no misreading of the paper in this claim.

**The choice was not made to reach the result, as far as I can see.**
- The proposal gives up an outcome that agrees with the paper, so it does not favour the paper.
- The sweep covers a wide range and prints every bound.
- My materials cannot show whether 50 was fixed before its result was seen.

**No bound has a defensible basis.**
- **Paper:** the Methods say only "We then maximized the likelihood". The main text and supplement report no fitted inverse temperatures.
- **No bound at all:** this is the most literal reading, but it does not settle the claim. At 1000, 42 sessions still sit on the bound, so their estimates are set by the limit. The unbounded single Nelder-Mead descent gives "partially reproduced" under (a), while the wide bounds give "not reproduced" (cell 137).
- **Data:** the summed log likelihood rises by only 10.7 from a bound of 30 to 1000, and by 22.4 from 20 to 1000.
- **Matching the paper's statistics:** choosing the bound that gives the printed p values would be circular.
- **Figure 6C:** a bound of 2 brings the learning rates near the figure's (cell 134), but costs 5,022 log units in all.

**Why not keep "reproduced (assumption)"?** An assumption needs some reason to prefer the value adopted. Here the author gives none for 50 over 20 or 200, and all three outcomes occur across the range. In round 2 I accepted the assumption as disclosed. The sweep is new evidence and changes my view.

**If the protocol allows `blocked` only when a test cannot be run,** this proposal would not qualify. The recorded outcome with its assumption would then have to stand. The author should confirm this against the protocol.

## Corrections to the wording

None of these changes my agreement.

1. **"The data do not choose between them" is too broad** (the proposed reason, and cell 141 "between these bounds"). The reason lists bounds of 2 to 20, but the data clearly disfavour the lowest. The log likelihood lost against 1000 is 5,021.9 at 2, 577.5 at 5 and 78.7 at 10. The statement holds from about 20 upward, where all three outcomes still occur.
2. **The dependence is described without its reading.** The README and the paper finding tagged `finding-fit-settings` do not say that the 30 to 100 range is for reading (a). Under (b) the claim is reproduced from 2 to 200 and partially reproduced at 500 and 1000. The proposed reason names (a) but omits the (b) result, and should give it.
3. **The sweep uses one seed.** This should be stated. The five seeds at a bound of 50 agree closely (cell 137), so I do not expect it to matter.

## If the change is adopted

- The totals become 30 reproduced, 12 partially reproduced, 10 not reproduced and 1 blocked. The outcomes marked `assumed` fall to 12 if the mark is removed from this claim.
- These places need updating: cell 0 ("All 53 claims are tested and none is blocked", and the claim's row), cells 138 and 141, the Summary (cell 205), the README text and table, and the claim's outcome, notes and "Assumed" deviation in the attempt record.
- The sweep should stay in the notebook as the evidence for the block.
