The entry, the attempt record and the verifier's package are done. `entry.py check` reports 0 errors, the notebook passed in a clean environment in 27.6 min, and the handover is in `executed/gow-2017/handover/`. I did not commit anything.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| stride-series-length | Partially reproduced: mean 554 is within tolerance of 527; SD 82 (paper 46) and minimum 277 (paper 425) are not |
| table1-experts-vs-naive | Reproduced for the values the dataset holds; race and MMSE are not in it |
| table1-randomized-groups | Reproduced |
| retention-6-months | Reproduced (28 and 27 from the subject table) |
| xs-experts-higher-all-models | Reproduced |
| xs-model1-unadjusted, xs-model2-hallway | Partially reproduced: experts higher and the hallway test holds, but alpha is about 0.05 lower than the paper's |
| xs-model3, xs-model4, xs-model5 | Not reproduced: no significant expert advantage under the main reading (p 0.14 to 0.21) |
| xs-gait-speed-no-difference | Reproduced; leaving out visits with no walking time gives the paper's exact numbers (1.100 and 1.103 m/s, p 0.929) |
| xs-executive-no-difference | Reproduced, resting on an assumption (the unadjusted test) |
| rct-tai-chi-slope-greater-all-models | Reproduced, resting on an assumption (see below) |
| rct-model1, rct-model2, rct-model3 | Partially reproduced, resting on the same assumption; no reading gives the paper's effect sizes |
| rct-gait-speed-no-difference, rct-executive-no-difference | Reproduced |
| rct-dose-response | Blocked: data missing (no Tai Chi exposure hours) |

The longitudinal claims hold only when the DFA integration uses absolute deviations, as the Methods print the formula. With the standard signed sum, which the cited references use, the Tai Chi slope comes out lower than usual care.

**2. Dataset, assumptions, questions**
- **No stride times.** Stride times are not deposited, so I took them from the left footswitch channel. Its values are undocumented and follow at least four codings across records. In the main coding, the left foot's heel-and-toe state has the same value as swing.
- **One visit filed as two (rated critical).** S0618's V1 and V2 files are identical, for both the single-task and dual-task walks.
- **Subject mismatch.** S0610 has three records but no row in the subject table; S0611 has three table rows but no records. Gait numbers fit them being one person.
- **File list errors.** RECORDS names three records that are not among the files.
- **Missing values.** One walk (S0599 V1) has no left heel signal. Two subjects' hallway goes from short back to long. Twelve visits have no walking time and one has no distance. Race, MMSE and exposure hours are not in the dataset.
- **Assumptions.**
  - The executive function comparison uses the unadjusted test: its p of 0.219 is near the paper's 0.185, and the adjusted test gives 0.017.
  - Where the walking time is missing, I used 600 s.
  - I did not treat S0610 as S0611.
- **Questions for the paper's authors** (recorded as findings): which DFA integration was used; the stride detection code; and the test behind the executive function p-value. One paper inconsistency is recorded: Tables 2 and 3 give 2 and 4 degrees of freedom for hallway although the Methods name only two hallway lengths, and two numbers in the Results text differ from Table 3.
- **No questions to a reader.**

**3. Protocol issues**
1. The protocol conflicts with itself when readings disagree. Reader step 3 says a claim is reproduced if it matches under any reading the criterion lists; author step 1.6 says to adopt the best-supported reading. I applied the criterion as written and set `assumed: true` where the match rests on a non-standard reading.
2. A failure to match counts like the one I hit (the SD and minimum) has no rule for choosing between partially and not reproduced. I used partially where the claim's direction held.
3. Expected values the dataset cannot test (the Asian counts and MMSE) have no way to be recorded in `measured`. I left `measured` out for that claim and gave the values in the notes.
4. The protocol gives no guidance for a project that PhysioNet serves itself instead of the S3 bucket. Here that limits streaming to about 1 MB/s, so the notebook takes about 30 minutes. I accepted that, as it is under the 60-minute limit.
5. The records' naming (`_master`, `_er`, lower-case `v1`, walks in two parts) needed an interpretation the protocol does not cover. I mapped the expert labels to V1 and joined two-part walks part by part.
6. D5's three-level hallway reading cannot be built, because the data have only two hallway values. I recorded this as a deviation.

**4. Runtime and failures**
- **Lost time.** My first full read failed after 32 minutes because RECORDS names files that do not exist; I switched to the checksum list. My second read cached only heel strikes, then the coding turned out to vary between records, so I read everything again (30 minutes).
- **Re-run.** One conclusion quoted the wrong model's row; I fixed it and re-ran the notebook once.
- **Finish.** Analysis stopped at about 03:52 UTC, before the 05:04 cutoff. No claim was blocked for time.
