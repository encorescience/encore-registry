The round-2 revision is finished. The entry ran cleanly (882 s, no errors), its checks pass, and nothing is committed.

## Outcomes
No verified outcome changed: 31 are reproduced, 12 partially reproduced and 10 not reproduced. The verifier agreed with all 53.

**One change is proposed for round 3:** `inverse-temperature-by-task-not-group`, from reproduced to blocked (`methods_underspecified`). The verifier called its upper bound of 50 arbitrary, so I repeated the test with eleven bounds:

| Upper bound | Outcome |
|---|---|
| 2 to 20 | partially reproduced |
| 30 to 100 | reproduced |
| 200 to 1000 | not reproduced |

The paper gives no bound. The data don't settle it either: the total log likelihood rises by only 10.7 from a bound of 30 to one of 1000.

## Outputs added
- **Learning rates:** the tests of group by cue and group by task over all four cues are now printed for the alternative fits. Both stay absent in the main reading.
- **Loss-loss comparisons:** the pairwise tests were repeated without the short-hold sessions and, for reaction times, without very fast choices. The conclusions hold in every cut.
- **Round-1 code error:** its size is now printed, and it changed no verdict.
- **Aborted trials:** a variant counts only trials where no image was reached (2.3% of aborts). It would lower two outcomes, so the definition is now recorded as a deviation on all four abort claims.

## Corrections
- All twelve unsupported sentences the verifier listed are fixed, some of them in my round-1 responses.
- The stated assumptions now say that the evidence does not favour the chosen learning measure. They also say that the task effect on learning rates depends on the fit.
- Findings 7, 8, 9 and 11 are corrected or point to better cells.
- `questions/taswell-2018.yaml` has a new question on the definition of an abort, and the two existing questions are extended.
- Round 2 is recorded for every claim. No finding is rated critical, so there was none to review.

## Not done
- **Group effect:** the paper's test is still not recovered. No set of random terms I tried gives its printed values for tasks 3 and 4.
- **MATLAB:** the ANOVA was not compared with MATLAB's own output.
- **Claims file:** I left it unchanged. The places where it may misread the paper are with a reader as questions.
