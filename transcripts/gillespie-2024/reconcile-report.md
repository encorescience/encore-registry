The reconciliation is written to `attempts/gillespie-2024-02.yaml`. The main result is that the new attempt's `reproduced` for `fig5a-search-efficiency` rests on a labelling bug, and the evidence supports `not_reproduced`. I did not change that outcome. The entry's checks give 0 errors, both notebooks pass in a clean run (2506 s and 100 s), and nothing is committed.

## 1. Was the author blind?
Yes, `blind: true`. The audit's hits are links to the pilot notes and the author's own instructions and provenance. The author also saw the claims file's header, which says an earlier attempt and an open question exist but gives no result.

## 2. Earlier findings
Nothing is fixed; all eight are still present.

| Earlier | Problem | Now |
|---|---|---|
| 1 | Raw signal only; CA1 cell layer tetrodes not identified | 17 (added, `on_prompt`) |
| 2 | Epoch flags not marked in 000115 | 18 (added, `on_prompt`) |
| 3 | NaN position timestamps in 000115 | 9 |
| 4 | Corrupted port events in remy and gus | 4 |
| 5 | Position conversion of 0; remy's 1970 start time | 7 (start time in 6) |
| 6 | Neurofeedback phase, threshold, stable period and port not marked in 000629 | 2 (port in 3) |
| 7 | Stable period days not stated in the paper | 10 |
| 8 | Leaving the port undefined; trial parser not public | 11 |

Part of earlier finding 8 no longer stands: `label_trial_interval.m` is public in the authors' 2021 repository.

## 3. New findings
No earlier finding points at 1, 3, 5, 6, 8, 12, 13, 14, 15 and 16. Findings 3 and 6 partly overlap earlier findings 6 and 5, as the notes say.

## 4. Outcomes that changed (25)

| Claims | Change | Cause |
|---|---|---|
| `fig5a-search-efficiency` | not reproduced → reproduced | Error in this attempt |
| `fig2e-postreward-dwell`, `fig3a-speed-below-immobility`, `fig5c-repeat-accuracy-unchanged`, `fig5d-repeat-errors-balanced` | partial → reproduced | Data used: the earlier attempt left out remy; this one recovered it from the logs |
| `fig2s1h-control-dwell-increases` | partial → reproduced | Reading: when the rat leaves the port |
| `fig5b-redundant-search-balanced`, `fig1s1c-prereward-dwell-matched` | not reproduced → partial | Label: nearly the same numbers; one attempt allowed a partial level |
| 17 ripple claims | blocked → tested | Error in the earlier attempt: its size estimate rested on a slow reader and whole epochs |

- **The fig5a bug:** `phases()` in `neurofeedback.py` starts a goal block one trial too early. The authors' function gives the first trial after a goal change to the old block.
- **Its effect:** with the authors' rule, delay trials are above control by 0.043 (p = 0.211), not 0.076 (p = 0.023).
- **Other choices of days:** p stays above 0.05 with the last 10 or 7 days, or bernard from session 20 (0.090 to 0.22). I ran that check outside the notebook.
- **The other Figure 5 outcomes:** they do not change under the authors' rule.
- **The earlier attempt:** it has a different labelling error, but its fig5a outcome stands.

## 5. What did not fit
1. **fig5a needs a decision.** The reconcile step cannot change an outcome, so the record still says `reproduced`.
2. **A reader question has a wrong premise.** The second question in `questions/gillespie-2024.yaml` says the code can never reach its `.9` label. It can: 992 trials get it. The round 1 verifier made the same mistake.
3. **No cause fits "blocked as too large, then tested" well.** I used `error` in the earlier attempt, with medium confidence. Other records use `reading` or give no cause.
4. **The pilot notes stop at pilot-14.** I took the pilot-20 change from `docs/protocol.md`: checks that passed are no longer recorded as findings. It changed nothing here.
5. **The new notebook goes slightly beyond the protocol.** `earlier_findings.ipynb` also holds the fig5a diagnosis, so its numbers can be traced.
