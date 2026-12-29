The round-2 revision of `gonzalez-2026-02` is written and `python tools/entry.py check` gives 0 errors. However, `python tools/entry.py all` was not completed, because the four notebooks together need more time than was left. The next workflow run has to execute the entry in full.

**Outcomes:** none changed and none is under `proposed`: 19 reproduced, 14 partially reproduced, 3 not reproduced, 3 blocked. fig1i no longer carries the seed flag, because all five seeds agree. fig1g, ed5a, ed5b and ed6 are now marked as resting on an assumption, the half-window dimension count.

**What ran**

| Notebook | Run of the present code |
|---|---|
| 1 | All sessions with the claim's seed only, outside `entry.py`. A two-at-a-time attempt with notebook 2 hit its 90-minute limit and left no output. Old numbers match the last full run to the last digit or two. |
| 2 | Not re-run to completion. Only a line printing memory was added to the code. |
| 3 and 4 | Complete, in the locked environment, 83 and 85 minutes side by side. |

I estimate about 70 minutes for notebook 1 with five seeds, against the workflow's limit of 120. The five-seed lines of its new checks have never been run.

**Added, on all sessions**
- **fig1g, ed5a, ed5b, ed6:** halves without overlap. Compared within the same halves, CA1 and RSC now support the paper and CA3 does not. Against the whole-session angle, no region does. This is not one of the claims file's readings, so the outcomes stay.
- **fig1g, fig2d:** M05_ses-20240731 as deposited gives the same outcomes. The fig2d drop holds when pairs of runs alternate.
- **fig4c, ed14c:** with rows in random order, fig4c holds fully. The ed14c temporal index holds at the 50th and 75th percentiles and not at the 25th.
- **fig1i:** the networks explain about 1% of the variance. A 45-degree starting angle gives the paper's pattern, but the paper states no angle, so the outcome stays.

**Corrected**
- The numbers in notebooks 3 and 4 had drifted with the number of threads. That number is now fixed, and the texts use the new run.
- "Nothing in the file shows it" in finding 1 was wrong, because the file's position timestamps are irregular. The rating stays `critical`, as the verifier agreed.
- Numbers without an output are gone from the notes, and the README's account of the runs is rewritten.
- Round 2 is recorded for all 39 claims, with one new question on ed14c.

**Not done, for lack of time**
- The two Allen claims stay blocked as `too_large`, as the protocol prescribes, and wait for a new attempt.
- fig4c and ed14c on all time bins in every session.
- SiNAPS fits conditioned on one region.
- 10 ms smoothing outside ed3b.
- Reading (a) of fig5b-pre with the session as deposited.
