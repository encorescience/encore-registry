# Verification report, round 2: doi:10.1038/s41586-024-08139-9, DRYAD kkwh70sct v475316

The claims file has 44 claims. The attempt record has 44 outcomes with matching ids: 20 reproduced, 8 partially_reproduced, 7 not_reproduced and 9 blocked. I did not re-run anything.

## 1. Outcomes and assumptions

**I agree with all 44 outcomes.** Two moved to my round-1 outcome (fig1b-performance, ccg-prevalence). On one I now accept the author's outcome (fig3-confidence-lapses).

| Claim | Outcome | Comment |
|---|---|---|
| recording-yield | reproduced: agree | It relies on the 1,000-spike exclusion having been applied before deposit. This is stated in the deviations but not flagged `assumed: true`. I would flag it. |
| fig1b-performance | partially_reproduced: agree | The files do not show that both of H's tasks reach 0.73. The criterion defines no partial outcome, but this one is explained. One note is wrong (section 2). |
| fig3-confidence-lapses | partially_reproduced: accept (round 1: reproduced) | The criterion says to run both O2 readings and names no deciding one. O2 (b) meets it. O2 (a) fails in one session, which read literally is not_reproduced. A partial outcome is a fair summary, and the record states the conflict. |
| edfig5b-component-modes | reproduced: agree, fragile | Seed 0 passes under both readings. Of the other four seeds, only three pass under (b) and none under (a) (section 2). |
| fig4b-states-per-trial, fig4c-state-durations, confidently-incorrect-rare | partial, not, partial: agree | The outcomes hold in every combination of O2 and O4 shown. |
| edfig6a-off-states-carry-no-code | reproduced: agree | O2 (a) is set by the criterion. O2 (b) would be partial. |
| fig4d-tuning-by-state, edfig7-tuning-each-monkey | reproduced: agree | Seed 1 and O1 (b) confirm both. |
| fig4d-variance-explained | not_reproduced: agree | O1 (b) comes closest in all 25 sessions (8.45 and 0.82, ratio 10.3). The 11.2 under O11 (b) covers 14 sessions, and declining to use it is reasonable. |
| fig4e (3 claims) | not, reproduced, not: agree | All five seeds agree, as do O1 (b) and O11 (b). |
| ccg-prevalence | reproduced: agree | 47,340 pairs, 1.19% and 11,937 are all within tolerance under one combination, as the criterion allows. |
| fig5f-manhattan-delay | reproduced: agree | O6 (b) weakens it to P between 0.0058 and 0.065. |
| fig5f-manhattan-on, edfig9b-matched-on | reproduced: agree, weak | P = 0.12 and 0.10 with 25 shuffles. O5 (b) reverses both. |
| fig5f-manhattan-off | reproduced: agree | It also holds with time matched (P = 0.00073). |
| edfig7-manhattan-each-monkey | partially_reproduced: agree | H is significant during On states, also with time matched. |
| edfig9b-matched-delay-and-off | reproduced: agree | The location groups are not rate-matched here, and the record says so. |
| 9 blocked claims | agree | Eight are data_missing. fig5d-example-session is metadata_insufficient. |
| All others | agree | Reasons as in round 1. |

**Assumptions**
- Every outcome flagged `assumed: true` states its assumptions, and they are reasonable. The main ones are O2 (a), one label shuffle kept over time, O11 (a), O5 to O7 (a), monkeys assigned by date, and a task share of at least 40%.
- fig6b-cross-temporal-generalization and edfig5-gaussian-mixture were run only under O11 (a). The deviations say so, but neither is flagged `assumed`.

**Claims file.** I found no misreading of the paper that changes a test.

## 2. Text against the printed outputs

**Not supported by the outputs**

1. Record, fig1b notes: "Averaged over sessions, as the criterion words it, reading (a) gives 0.937, 0.809 and 0.974."
   - Decoding cell 20 prints these as each monkey's lowest session.
   - The session averages are 0.950, 0.867 and 0.982, the values the note gives first. The outcome does not change.
2. Record, edfig5b notes, against decoding cell 41:
   - "Under (b) all five seeds stay within tolerance (upper 0.684 to 0.692, lower 0.461 to 0.484)." Seed 1 prints 0.456, below the 0.46 bound. The range is 0.456 to 0.485.
   - "Under (a) the lower mode falls to 0.442 under seeds 1 and 3 and 0.454 under seed 4, outside it." The cell prints 0.437 (seed 1), 0.452 (seed 2), 0.435 (seed 3) and 0.459 (seed 4). All four are outside, including seed 2, which the note omits.
   - My round-1 reason and the response "The notes give these values" rest on the earlier run.
3. README run times: "About 25 minutes on four cores", "About 42 minutes", "About 37 minutes". The notebooks print 35.5 (decoding cell 70), 66.3 (split cell 27) and 62.5 minutes (ensembles cell 44).
4. Record, finding 12 (Fig 4e): On rates "rise in monkey H only". Split cell 17 also prints a small positive mean for J (+0.23 s.d.). No test per monkey is printed.
5. Statements with no output behind them:
   - fig4d-tuning notes: left-out units are "mostly from halves with few On states". No count per half is printed.
   - Ensembles cell 6: the explanation of the two round-1 mismatches (a single spike at that location). Only the 120 of 120 is printed (cell 5).

**Small mismatches between the text and the re-executed outputs.** None changes an outcome.

| Where | Text | Printed |
|---|---|---|
| edfig5b conclusion (decoding cell 42) and notes | lower mode 0.475 (a), 0.484 (b) | 0.477, 0.485 (cell 41) |
| edfig5b notes, by monkey | A 0.787 and 0.358; J 0.591 | 0.789 and 0.364; 0.589 |
| edfig5b notes, O11 (b) | lower mode 0.363 | 0.342 (a), 0.362 (b) |
| fig4c notes, O11 (b) | 15.6 and 116.8 ms | 15.8 and 116.7 (cell 50) |
| fig4c notes, seeds | up to 166.7 ms | 166.6 |
| fig4d conclusion (split cell 9) and notes | F = 425.7; 1,759.0 | 425.8; 1,759.1 (cell 8) |
| edfig7-tuning conclusion (split cell 15) and notes | P 1.6e-107 | 1.4e-107 (cell 14) |
| fig4e-on notes, O11 (b) | -4.36 | -4.41, from 19 sessions (cell 17) |
| fig4e-off-below-on notes, O11 (b) | 3.90, P = 0.00063 | 3.94, P = 0.000539, from 19 sessions (cell 25) |
| fig4e-off-below-on notes, Hz | 0.888 | 0.887 (cell 19) |
| fig5f-off conclusion (ensembles cell 22), notes, finding 9 | 8.75; matched 4.14 | 8.74; 4.17 (cell 21) |
| fig5f-off notes, matched O6 (b) | P = 0.0017 | 0.0016 |
| fig5f-on notes, monkey J | -5.01 | -5.02 (cell 18) |
| edfig9b Off conclusion (ensembles cell 31) and notes | 5.12; matched 2.43 | 5.11; 2.45 (cell 30) |
| edfig9b-on notes and response | matched P = 0.13; A 4.27, H 14.53, J -3.59 | 0.14; 4.28, 14.52, -3.58 (cell 33) |

The text seems to come from an earlier execution, so the seeds do not give identical numbers on re-execution. The record should be updated from this run, or say that the last digits vary.

**Omissions**
- The fig4e notes give 24 sessions. Seeds 1 and 2 have 23, seed 3 has 25 and O11 (b) has 19.
- The edfig7-manhattan notes do not say that monkey A is also significant during On states under O5 (b) (P = 0.0098, ensembles cell 24).

**What checks out**
- All other "Result" sentences match their outputs.
- The outcome tables in the three Summaries and the README match the record. The Summary prose is supported.

**My round-1 reasons.** They are reported faithfully, close to my wording, with the relevant problem numbers attached. The two `agrees: false` entries (fig1b, fig3) are consistent with my report. For ccg-prevalence, `agrees: true` beside "may be fully reproduced" is fair.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. CCG pair count | Resolved: 47,340 printed |
| 2. Shuffles and pair cap | Partly: On has 25 shuffles; delay and Off keep 12, variants 4, and the 25,000-pair cap stays |
| 3. Time in state | Resolved by the time-matched control |
| 4. Missing O1 (b) and O11 (b) | Partly: done for fig4e; O1 (b) done for fig4d |
| 5. One halving | Resolved for fig4e (five seeds); partly for fig4d (two seeds) |
| 6. fig1b bound | Resolved |
| 7. "All SGD" variant | Resolved: removed |
| 8. Five-trial shortcut | Resolved: checked in one session (On 0.82 to 0.85 against 0.90 per trial) |
| 9. Signed-rank correction | Resolved |
| 10. 480-unit conflict | Resolved: disclosed and added as a finding |
| 11. Dataset version | Resolved as a disclosure; the older version is still unread |
| 12. Session 240214 | Resolved: 21.3% falls to 6.6% with drift removed |
| 13. CCG mismatches | Resolved: 120 of 120 |
| 14. NaN session | Resolved: 221020 named |

**What remains that bears on a conclusion**
- **O11 (b) for states.** Above 100 units it leaves almost no On states (0.09 per trial). It was not run for the cross-state, cross-temporal or On and Off Manhattan claims. For Fig 4d it is in effect untested above 100 units. All claims about On states therefore depend on the default solver.
- **fig4d-variance-explained.** It is close to the partial threshold under O1 (b) (10.3 against 10.8), with only two halvings run.
- **On-state Manhattan claims.** The absence depends on O5 (a). The mean z is large (7.13 and 5.35), and the pair cap lowers z.
- **Off-state Manhattan claim.** The time-matched control supports an effect beyond unequal time. Firing rates still differ between locations and were not controlled.
- **edfig5b.** It passes or fails by seed, as above.

## 4. Critical findings

No finding is rated `critical`. Of the 18 findings, 1 is `major`, 4 are `minor` and 13 about the paper have no severity. None gives `versions` or `fixed_in`.

I would not raise any of them to critical:
- **Finding 1, missing variables (major):** right. Decoding cell 8 shows it, and it blocks eight claims.
- **Finding 2, no subject named (minor):** right. Decoding cell 10 shows it.
- **Finding 3, no fixation breaks in 2024 (minor):** right. Decoding cell 9 shows it.
- **Finding 4, units without spikes (minor):** right. Decoding cell 11 shows it.
- **Finding 18, 480 units (minor):** right. Decoding cell 10 shows the only 480-unit file is 221019 and that no 2021 session exceeds 160 units. The files assign no monkey, so this does not show data filed under the wrong subject.
