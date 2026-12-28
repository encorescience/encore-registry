The round-1 revision is done, and I answered every point in the verifier's report. The final `python tools/entry.py all entries/meijer-2020` passed with 0 errors (about 6 and 30 minutes for the two notebooks), and the conclusions match that run. Nothing is committed or pushed.

## Outcomes
The record now has 26 reproduced, 12 partially reproduced and 14 not reproduced (before: 27, 13 and 12). Four outcomes changed:

| Claim | Before | Now | Why |
|---|---|---|---|
| `responsive-fraction-per-condition` | partial | not reproduced | The criterion has no partial outcome, and the auditory test fails. |
| `fig5e-hit-neuron-count` | partial | reproduced | The verifier was right that some readings match. Two of five seeds would give partial. |
| `fig5e-fewer-visual-hit-neurons-in-al` | reproduced | partial | Follows from the new hit-neuron rule. |
| `fig5f-visual-reportability-stronger-in-v1` | reproduced | not reproduced | Follows from the new hit-neuron rule, which no seed supports here. |

**New hit-neuron rule:** the ten claims that use hit neurons now follow the one reading of 64 that matches the paper's fractions in both Figure 1M and Figure 5E. It was picked by that fit and relies on inferred recording days; the record says so.

**Differences from the verifier:** three outcomes now differ from what the verifier gave, and each has its reason in the record: `fig5e-hit-neuron-count`, `fig5e-more-both-hit-neurons-in-al` and `fig5f-visual-reportability-stronger-in-v1`.

## Added
- **Hit neurons:** the outcome under each of the 64 readings, with five seeds for the main ones.
- **Figure 4:** a shuffled-label control. Several of these results also appear when no neuron is modulated; "weaker at low contrast" appears in 40 of 40 shuffles. Those outcomes stand, but the notes say they are not evidence of the effect.
- **Figures 4G and S3G:** decoding by preferred direction. It can give the paper's result, but shuffled labels do too (7 of 20 in AL, 15 of 20 in V1), so I kept the original version and marked both claims as assumed.
- **Figure 5H:** a day-drift check. Drift does not explain the early V1 lead, but the paper's test often finds an AL lead in shuffled labels.
- **Inferred days:** every result that uses them, repeated under other ways of cutting the days.
- **Record:** the verification round, one new question for the authors and two findings about the paper. I also corrected the wrong Figure 1G description.

## Close call
Some neurometric fits are not pinned down by the data, so their thresholds shift with rounding between processors. `figs2hi-audiovisual-sensitivity` sits on the limit: it stays not reproduced (p = 0.056), but 11 of 20 rounding-level repeats would make it partial.

## Not done
- **Cannot be settled from the files:** whether the inferred days are right, and what the undocumented neuron flags mean. Both stay as findings.
- **Reduced decoder runs (Figure S5):** kept to limit run time, and stated in the record.
- **Decoding by direction per inferred day:** not run, because too few trials are left.
- **`questions/` entry:** not needed, as the verifier found no misreading of the paper that changes a test.
