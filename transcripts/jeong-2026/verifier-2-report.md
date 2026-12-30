**Verifier report, round 2: doi:10.7554/elife.93994 on DRYAD:v9s4mw78c (version 418976)**

Cell indices are 0-based. BE = `behaviour_and_events`, DR = `distance_regressor`, EQ = `equalised_data_and_other_decoders`, TS = `training_schedule_and_unit_checks`.

The claims file and the attempt record both hold 43 claims, in the same order. The record has 21 reproduced, 8 partially_reproduced, 4 not_reproduced and 10 blocked. The README table matches it row by row.

## 1. Outcomes and assumptions

**I agree with all 43 outcomes.** Two of these are changes from round 1:

- **fig5s2-type1-type2-overlap, not_reproduced (I gave partially_reproduced).**
  - The claims file names the first lick as the main reading, and the weighted average is used for every clustering claim.
  - Under that reading HW2 overlaps cluster 3 (45 units) more than HE2 (39), so the partial rule fails (BE 61).
  - Taking the beam break for this claim alone would choose the reading by its result.
- **fig7d-event-importance-small, reproduced and `seed_sensitive` (I gave partially_reproduced).**
  - Both values pass under the claim's seed (0.0053 and 0.0643) and under none of the other four (BE 87).
  - I accept this because the record says the protocol takes the claim's own seed. `docs/protocol.md` was not supplied, so I could not check that rule.
  - The seed dependence is stated in the conclusion, notes, summary and README.

The notes of both claims still say "The verifier would give partially reproduced". That should be updated.

**The ten blocks hold.** BE 11 now lists every file by kind. There are 40 sessions with spikes and tracking, nine with behaviour only, one label file and no pre-surgery session.

**Assumptions (`assumed: true`)**

| Claim | Stated | Reasonable |
|---|---|---|
| fig5s1-run-and-stop-no-modulation | yes | Yes, but one reason given is wrong (section 2, item 1) |
| fig5s2-type1-type2-overlap | yes | yes |
| fig6d-type2-discriminates-aw | yes | Yes. The code's clusters agree (p = 5.7e-06); the unweighted average does not (p = 0.44) (BE 84) |
| fig7f-importance-scores-uncorrelated | yes | Yes. The claims file directs it |

I found no other outcome that needs the flag. I found no misreading of the paper in the claims file that changes an outcome.

## 2. Sentences the outputs do not support

**Bearing on a stated reason or a conclusion**

1. **Record, fig5s1 deviation:** "since only definitions that allow this find events in every session".
   - BE 58 shows the code's displacement rule finding 2536 events in all 40 sessions, and that rule has no 0.5 s gap.
   - The outcome is unaffected, since that rule also passes.
2. **TS 17:** "only the tolerance of fig7c-distance-without-top-units is that close".
   - This was not tested for fig7b. Its median (0.626 cm) misses the 0.657 limit by 0.031 cm, and no importance was computed under the code's schedule (see section 3).
3. **Record, `code_mismatch` finding on clustering:** "Seven claims are affected."
   - The outputs show six outcomes that change under the code's clusters: fig5b, fig5d, fig5s2-overlap, type-proportions, fig5s4 and type-no-difference (BE 51, 61, 67, 70; DR 38).
   - Name the seventh or write six.
4. **DR 0:** "Network, loss, optimiser, gradient clipping, folds, control and the choice of weights … follow the paper's code" and "each fit here takes 4500 steps".
   - In `ann.py` the shuffled control takes 1500 steps (`STEPS_CONTROL`) and keeps its last weights.
   - The code trains the control alongside the original and restores it from the original's best epoch.
   - No notebook, record deviation or README line says this, and I missed it in round 1.

**Wording only**

5. **DR 5:** "Distance is decoded best with no shift in 39 of 40 sessions". DR 4 compares zero only with shifts of 30 s or more. The per-session comparison with 2 and 10 s is not printed.
6. **TS 7:** "The entry's errors are therefore slightly too high."
   - TS 6 gives p = 0.054 and an interval printed as "-0.00 to 0.46", so the reduced-unit difference is not significant.
   - The record prints the lower end as 0.00.
7. **DR 48:** "which costs about 0.2 cm", and TS 17, "about 0.2 cm above the code's".
   - That figure is for networks without the top 20% of units.
   - With all units, as in most regressor claims, the two sessions run give 0.42 and 0.35 cm (TS 5). The record's repeated deviation quotes only 0.23.
8. **TS 12:** "The optimum at 6 s comes from pooling a session in which the relation between activity and distance changes". This is an interpretation. The first third alone has a second peak at 6 s (r = 0.28, TS 10). The conclusion of no offset rests on the hardware stamps and stands.
9. **Findings that name a cell showing only part of the statement:**
   - Labels: the 9401 and 7179 bins are in DR 47, not DR 46.
   - Coincident units: r = 0.100 to 0.229 is in TS 14, not BE 18.
   - ParsedData: the reason trials are left out is not printed in BE 17.
10. **README run times** (3, 45, 36 and 38 minutes) are above the printed ones (2.1, 41, 30 and 33). This is trivial.

Every other sentence in the "**Result:" cells, summaries, README and notes agrees with the outputs.

**My round-1 reasons** are given faithfully. The text is mine, with points from my section B merged in and a few linking phrases added ("Same reason as for the claim before it in the report"). The count "41 of 43 agree" was correct for round 1.

**Column exchange behind 17.35 cm.** I checked this in the paper's public code at commit 2b74d2c. `LocationRegressor_FI.py` writes the random-removal network to column 5 and the network without the top units to column 6. `review_program.m` reads column 5 as `err_noace` and column 6 as `err_control`. The finding is correct, and its caution that this proves nothing is right.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 Clustering algorithm | Resolved. The mismatch and the reversal of type-no-difference are stated everywhere |
| B2 Tie-break between averages | Resolved, stated |
| B3 fig7d and the seed | Resolved, stated |
| B4 Run-and-stop gap | Resolved, apart from item 1 above |
| B5 fig7c and the schedule | Resolved as far as possible. The estimate of 18.95 cm (18.72 to 19.18) spans the limit of 19.085, and the record says the miss is not settled |
| B6 Schedule validation | Resolved for reduced inputs (ten sessions, one fold); thin for all units (two sessions) |
| B7 False positives of the 3 sigma rule | Resolved. 41.3% pass around random times (DR 41) |
| B8 One fold of five | Disclosed, accepted |
| B9 Weak fig1s1 rule | Resolved, stated |
| B10 Clock of #21JAN5-210723-180401_IL | Resolved. Spike lag is 1 to 3 ms in every session; events and frames are within 0.001 ms of the stamps (TS 11) |
| B11 Label file | Resolved, discussed (DR 45, 47) |
| B12 Shared and low-rate units | Resolved (TS 14–15). fig7b and fig7f keep their outcomes; effects on fig7d and the overlap are stated |
| B13 Units ranked on the scoring folds | Resolved, stated as a deviation |

**What remains that bears on a conclusion**

- **fig7b-distance-importance-small.**
  - The low median may come from the training schedule, as with fig7c. The code's schedule fits all-unit networks better by about 0.4 cm, against a gain over shuffled of 5.75 cm.
  - If importance scaled with that gain, the median would rise by about 7%, and 5% would bring it inside the limit. This is a rough argument, not a result.
  - The conclusion should say the miss is not settled, or the importance should be run under the code's schedule on a few sessions.
- **The control's 1500 steps.**
  - This should be declared as a deviation for every claim tested against the shuffled regressor.
  - I do not expect it to change an outcome. The main error (16.85 cm) and the reduced one (19.20 cm) are also below guessing the median (21.93 cm).

## 4. Critical findings

**No finding is rated `critical`.** Of the 19 findings, four are `major`, five are `minor` and ten, about the paper, have no severity.

I would not raise any of them. The closest is number 4, the 37 pairs of units that share spikes:

- BE 18 shows the 37 pairs, 62 units, 20 sessions, the maximum of 93% and the median of 0.16%.
- It does not show that a pair is one cell deposited twice. BE 7 finds no identical spike trains, and the finding says the files do not settle it.
- Leaving out the smaller units changes the size of one correlation but not its outcome. `major` is right. It would be `critical` only if the pairs were shown to be duplicates.

No finding gives `versions` or `fixed_in`.
