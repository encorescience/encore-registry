I've written the `reconciliation` block into `attempts/findley-2021-02.yaml`, and `python tools/entry.py check entries/findley-2021` reports 0 errors. Nothing is committed.

**1. Blind: yes.** The audit printed five lines. Four are links in the registry's own docs and one is the paper's code repository. When a later revision run listed `attempts/` for findley-2021, only `findley-2021-02.yaml` was there. The author's report says it saw no earlier attempt.

**2. Earlier findings**

| Earlier finding | Status | Now |
|---|---|---|
| 1 One trial table copied into 123 other files | still_present | 2 (the two duplicate pairs from 2071 and 2073 are now finding 5) |
| 2 Sniff signals copied across files | still_present | 3 |
| 3 No tracking, calibration or odor-map data | still_present | 1 |
| 4 The sniff `rate` field holds the sample interval | still_present | 8 |
| 5 Trial columns have no code key; session conditions missing | still_present | 7 (the session conditions are finding 6) |
| 6 Placeholder start times | still_present | 10 |
| 7 Every trial table starts with an all-NaN row | still_present | 9 |
| 8 The paper's Dryad deposit is not public | still_present | 15 (added with `found: on_prompt`) |
| 9 The Methods give no peak criterion for sniff detection | still_present | 12 |
| 10 The code's contamination rule is not in the Methods | still_present | 11 |

Only finding 8 needed a direct check. The new attempt mentions Dryad only in its outcome notes, not as a finding. I checked it in a new notebook, `entries/findley-2021/earlier_findings.ipynb`, added to `entry.yaml`. Dryad's API still answers that the deposit cannot be viewed, and doi.org returns 404 for its DOI. The lock file was unchanged, and both notebooks ran cleanly.

**3. New findings:** 4, 13 and 14 (missing sessions, the Figure 2E p-value mismatch, and the undocumented choice of mice for Figure 2D).

**4. Outcomes that differ (6)**
- **Five claims went from blocked to partially_reproduced:** fig2c-omission-slower-tortuous, fig2d-duration-tortuosity-80-60, fig2d-100-0-longer, fig3a-sniff-time-course and fig3-sampling-omission-changes. The cause is `label`.
  - Both attempts got essentially the same numbers on the testable half, for example 2.14 against 2.01 s with p = 2.1e-54. Neither could test the tracking half.
  - The earlier attempt blocked these claims. The new one gave partially_reproduced, which the criterion says directly for three of them.
  - The evidence supports partially_reproduced: with high confidence for the three, medium for the two whose criterion has no partial clause.
- **fig3bc-shorter-sniffs-in-trials went from partially_reproduced to reproduced.** The cause is `reading`, the open choice of sniff peak threshold.
  - Both attempts used the same file for the one mouse that differs (2069, 100:0 session 4).
  - That signal's large spread (1.41 to 3.57 V) makes the earlier threshold of 0.1 × interquartile range equal 0.048 V. At that threshold it finds 1.08 sniffs/s; the new 0.01 V finds 6.24/s.
  - A small check I ran shows the 0.01 V detections line up with the trials much more strongly (z 29.4 against 8.2).
  - The evidence supports reproduced, with medium confidence.

**5. What did not fit the protocol**
- **The earlier attempt was never verified.** Its record comes from an author run marked "failure" (commit b4fb1abe) and has no `verifications`, although the prompt says both attempts went through verification. It was also written under the same entry name before this attempt overwrote that entry.
- **The earlier entry was not available as expected.** The checkout is a single-commit shallow clone, so `git log -- attempts/findley-2021-01.yaml` found only HEAD, which holds the new entry. `earlier-entry/` was empty. I fetched more history and copied the earlier entry into `earlier-entry/` from b4fb1abe. That folder is untracked and should not be committed.
- **The two attempts disagree on which mouse 2070 signal is the odd one out.** The earlier one names 60:40 sessions 1–2, the new one 100:0 sessions 4–5. Both still describe the same copied-signal problem, so I noted this under earlier finding 2.
