I set `bland-altman-wake-error` to reproduced (assumed), and that is the only outcome that changed. Not every step finished: the full `python tools/entry.py all entries/walch-2019` run did not complete, so there are no stamped executed copies.

**Outcome changed**
- `bland-altman-wake-error`: blocked (too_large) is now **reproduced (assumed)**. The verifier agreed in round 3. I removed `proposed` and `blocked_by` and added the deviation for the assumed 23:00 PSG start. The notes now carry the values the notebooks print: WASO rho +0.417, SE rho -0.143, REM errors 89.4, 34.2, 30.5 and 29.1, and +0.525 and -0.385 at the 0.37 wake threshold. They also say the SE sign is weak and rests on one run, and that the outcome would drop to partially reproduced if it flipped.

**Proposals still standing:** none. This was the only proposal.

**Other changes**
- **Conclusion cells (both notebooks):** they no longer quote decimals. They give the signs and orders the criterion reads and point to the printed outputs.
- **Summaries and README:** they now say the SE result is fragile, and the README table now shows the outcome as reproduced (assumed).
- **Round 3 record:** added under `verifications`, with the verifier's reason in its own words and my response.
- **Cause of the wrong numbers:** I re-ran `bland_altman.ipynb` and `bland_altman_hr.ipynb` and they printed exactly the values the verifier read. So the mismatched numbers came from an earlier run, not from fits that change from run to run.
- `tools/entry.py check` reports 0 errors.

**The full run**
- **Why it didn't finish:** the run takes about 3.8 hours. A single foreground command is capped at 2 hours here, and a run started in the background was killed when its shell call ended.
- **What it cost:** that killed attempt had already deleted the previous run stamp. `executed/walch-2019/` now holds the two re-executed notebooks next to the older copies of the other five. The two re-executed copies also have slightly older conclusion wording, from before two small wording fixes.
- **What happens next:** CI will run the whole entry from a clean environment when the workflow commits, since the entry's hash has changed. The record notes that the full run was not done in this session.

Nothing is committed or pushed.
