# Revision after round 1: lu-2019-01

**Outcomes:** none changed. The verifier agreed with all 17: 16 blocked as `data_missing`, and `gender-no-influence` as `methods_underspecified`. The entry was re-run, passes its checks with 0 errors, and its text matches the new numbers. The round is recorded under `verifications`, and the handover package is rebuilt.

## What I added or corrected

| Point in the report | Change |
|---|---|
| 1. Incomplete condition search | The search now covers the names, comments and history in all 78 `.set` files, plus the patient and recording fields of the 26 BDF headers. None names a condition. Every `.set` file names only its own participant's raw file. |
| 2. Rating type | The notebook, README, notes and finding 3 now say the rating has no description, and that reading it as pain intensity is an inference from the README. |
| 3. Gender claim | The tables, README and notes now say the condition data are missing too, so the supplement alone would not unblock the claim. |
| 4. Weak timing reference | The check now rests on the peaks at 201 and 335 ms. The main reference is 1 s before each pulse, after the ratings: 4.4 uV against 15.0 uV at the pulses in the grand average. A second check compares each recording with the mean of the others. |
| 5. Simplified preprocessing | Kept, because no claim uses it. The four recordings with peaks at the window edge are now marked and named. |
| 6. Sample overlap | The text says overlap with the paper's participants is possible but not shown. If these are 26 of the paper's 30, the four missing are all men. The gap in `Pre_ID` is described, and finding 5 has both points. |

Both timing checks hold in 21 of 26 recordings. In sub-009, sub-010, sub-012, sub-016 and sub-022 they do not confirm the timing from the EEG alone, though their events do match the trigger channel.

## Not done, and why

- **Point 7, statuses in the opening table:** kept, because the protocol requires the header to say which claims are tested and which are blocked. The record notes that round 1 was therefore not fully blind.
- **Condition of the deposited block:** still unknown. It needs a condition key or the other two blocks from the depositors.
- **Gender test:** still needs Supplementary Tables 1 and 2, which were not supplied.
- **Reader questions and proposed changes:** none. The verifier found no misreading that changes an outcome.
- **Critical findings:** none are rated `critical`, so round 2 has no ratings to review.

Nothing was committed or pushed.
