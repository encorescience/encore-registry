The round-2 revision is finished and `tools/entry.py check` gives 0 errors, but I could not complete one `tools/entry.py all` run of the whole entry. This machine was about 1.4 times slower than the last one, so a single run would have passed the two-hour limit on one command.

Instead I ran each of the five notebooks with `tools/entry.py run`, on a copy of the entry listing only that notebook. All five passed. As a result there is no whole-entry run stamp, and the next `all` will execute everything. The regressor notebook took 56 minutes here, close to the 60-minute limit.

**Outcomes**
- No outcome changed and none is proposed: 21 reproduced, 8 partially reproduced, 4 not reproduced and 10 blocked.
- The verifier agreed with all 43, and no finding is rated critical.
- Numbers that were already in the entry came out the same as in the verified run.

**Added**
- **New notebook:** `importance_and_control_by_the_codes_schedule.ipynb` runs the code's own training schedule on ten sessions with all units.
- **fig7b-distance-importance-small:** the miss is now stated as not settled.
  - With the code's schedule, the median would be about 0.72 cm (95% interval 0.61 to 0.81; lower limit 0.657).
  - The 95th percentile would be about 1.77 cm (1.72 to 2.09; lower limit 1.798). One of the two values would still miss, so the outcome stays partial.
- **Shuffled control:** its 1500 training steps are now a declared deviation on the four claims tested against it. Training it longer, or by the code's rule, gives practically the same error.

**Corrected**
- The wrong reason given for the run-and-stop assumption.
- "Seven claims are affected" is now six, and they are named.
- The clock sentence, the unsupported explanation of the 6 s optimum, the schedule intervals, the two outdated notes about the verifier and the run times.
- The `ParsedData` finding gave the wrong reason for the 58 trials left out. The rule in the paper's `BehavDataParser.m` explains all 58.

**Not done**
- The code's schedule was run on one fold of ten sessions, not all 40, because of time. The fig7b and fig7c misses therefore stay open.
- After their runs I changed only text cells in two notebooks: the conclusions of the new one, and one interval in `training_schedule_and_unit_checks.ipynb`. Their executed copies show the earlier text.
- I added no question for a reader, since the verifier found no misreading of the paper that changes an outcome.
