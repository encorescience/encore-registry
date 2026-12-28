The entry for garud-2026 is written, locked, checked (0 errors) and run from a clean environment. The notebook took 10.2 min at 0.53 GB peak memory. The handover package is in `executed/garud-2026/handover/`, and the record is `attempts/garud-2026-02.yaml`. I did not verify my own work, and I did not commit anything.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| floeder-subjects-sessions | Reproduced: 18 mice; 16 to 24 sessions each (22 to 24 in the dLight-ramp2 mice once two duplicate files are counted once); both conditions in every mouse |
| fig4a-lick-short-above-long | Reproduced: 2.39 vs 1.60 licks/s, higher in 16 of 18 mice, p = 0.00067 |
| fig4b-long-iti-dip-below-baseline | Partially reproduced: the long-ITI dip is below zero under all 8 readings (p < 1e-8). The short-ITI last bin is also below zero, so the short-ITI part fails |
| fig4d-dip-deepens-with-training | Not reproduced, resting on an assumption: under the adopted reading p = 0.64 (r within subject -0.28). 8 of 16 readings give p < 0.05 (which would be partial); none gives p < 0.001 |
| fig4c-lick-rate-rises-with-training | Reproduced: p = 1.2e-5, r = 0.65 |
| 12 claims on the Krausz et al. data (Figures 2, 3, 5) | Blocked, `not_runnable`: Mendeley lists hexLevelDf, but its download link sends scripts a Cloudflare challenge (HTTP 403). I did not try to get around it; the notebook prints the refused download |
| figs2-no-velocity-coupling-without-goal | Blocked, `methods_underspecified`: its method is in the supplement, which was not supplied |

**2. Dataset, assumptions, questions**
- **Version:** I pinned 0.250828.1728, the version the paper cites. Version 0.250903.1802 has identical files.
- **Groups:** there are 27 mice. 9 FP and 9 dLight-ramp2 mice have events; the 9 VR-FP mice have photometry only and are not usable here.
- **Findings, critical:**
  - Photometry and events run on different clocks. The offset is 3.6 to 251 s and the rates differ by up to 0.16%. Only the TTL channels relate them, and the files do not say what those channels are. I aligned each session by fitting the ttl2 pulses to the cue events (residual about 2 ms).
  - Two recordings are each deposited twice: ramp2-F2 Day3 = Day4, and ramp2-F4 Day5 = Day6. After the copy, F4's day labels are off by one up to Day9.
- **Findings, minor:**
  - The FP photometry time base is 1000 times too fast in 64 files.
  - ramp2-F4 Day20 and Day22 share one start time.
  - One event code (2621440) is not in the files' code list.
  - The VR-FP files hold no task information.
- **Findings about the paper:**
  - Its ITI values (8 and 55 s in the Results, 15 and 45 s in the Methods) each mix two definitions: cue to next cue, and reward to next cue.
  - The Methods say conditions "alternate across days", but they come in blocks of 8 sessions.
  - The paper's code at osf.io/g3e2d is not public (the OSF API returns 401).
- **Assumption (fig4d):** a trial's ITI runs from reward to the next cue, and an "observation" in the rule that drops bins with fewer than 20 is a trial. The reason is that the paper's trace is locked to reward, and the task software's own ITI starts after the trial ends, not at the cue. This is recorded as a question for the paper's authors (`methods_unavailable`).
- **Questions to a reader:** none.

**3. Protocol points**
1. Outside data that are public but refuse scripted downloads have no matching block reason. I used `not_runnable` and showed the refused download in the notebook.
2. Two rules conflict: criteria that say "under one reading" and step 1.6's "adopt the best-supported reading". For fig4d, the readings carried over from fig4b are method details, so I adopted the best-supported one. I applied "under one reading" only to the session-numbering and r readings.
3. A finding about the paper (condition blocks) needed a cell tag of its own. The `sanity` tag is used on several cells, so I added the tag `condition-blocks`.

**4. Runtime and failures**
- The session ran from 10:55 to about 12:04 UTC.
- Nothing failed in the final run. During development the alignment failed in 6 sessions (the clock drift) and the mixed-model fits had convergence warnings; both were fixed before the final run.
- An empty `.claude/` directory, probably created by the harness, remains in `entries/garud-2026/`. I left it.
- I came across no earlier attempt's results.
