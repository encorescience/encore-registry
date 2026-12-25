## Reconciliation of wang-2025-02 with wang-2025-01

The `reconciliation` block is written in `attempts/wang-2025-02.yaml`. The new notebook `entries/wang-2025/earlier_findings.ipynb` is listed in `entry.yaml`. `tools/entry.py all` passed: 0 check errors, `reproduce_wang_2025.ipynb` ran in 2325 s and `earlier_findings.ipynb` in 1022 s. The final `check` after editing the record also gave 0 errors. Nothing is committed.

**1. Blind: yes.** `blind.sh audit` printed five lines. Three are the protocol's link to pilot-notes.md, one is the registry README and one is this attempt's own runner URL. When the author listed the attempts folder in its runs, it saw only `wang-2025-02.yaml`, and its report says it saw no earlier attempt.

**2. Earlier findings**

All eight earlier findings are still present; none is fixed.

| Earlier | Problem | Status | Now |
|---|---|---|---|
| 1 | Tracking on half the time base in 5 SC011/SC022 sessions (critical) | still_present, checked in the new notebook | 8 (added, on_prompt) |
| 2 | SC026_080719: 539 trial videos for 630 trials, tongue visible at 59.7% of licks | still_present, checked | 9 (added) |
| 3 | Whole trials without tracking frames (SC066_041321, SC065_050521) | still_present, checked | 10 (added) |
| 4 | No video in the cited version | still_present | 1 |
| 5 | Timestamps step exactly 3.4 ms (294.1 Hz, paper says 300 Hz) | still_present, checked | 11 (added) |
| 6 | Only classification-good units have a CCF annotation | still_present | 2 |
| 7 | Session selection (106 sessions of 21 mice) not documented | still_present, checked | 12 (added) |
| 8 | Fig. 6 choice decoder not described | still_present | 6 |

wang-2025-02 missed earlier findings 1 to 3 because it read the tracking only for the authors' 106 sessions. None of the flagged sessions is among them.

**3. New findings in wang-2025-02:** 3, 4, 5 and 7.

**4. Outcomes that changed:** none. All three tested claims have the same outcome in both attempts, so `outcomes` is empty. The measured values do differ:
- **data-scale:** 154948 against 90324. The earlier attempt counted all sessions and the blind one only the paper's 106.
- **fig6e-marker-clustering:** 6.83 against 7.8.

**5. What did not fit the protocol**
- **No notes for the protocol versions in question:** `docs/pilot-notes.md` has no section after pilot-14, so nothing covers pilot-19 or pilot-20. I took the changes from `docs/protocol.md` itself (pilot-19 asks findings for their notebook, cell and versions; pilot-20 stops recording passed checks) and say so under `protocol`.
- **Critical finding not reviewed in this attempt:** added finding 8 keeps the critical rating. The earlier attempt's verifier agreed with that rating, but no verifier of this attempt has reviewed it, so the site will not show it as critical until one does.
- **Paper detail on finding 11:** the paper also bins spikes with a 3.4 ms stride while stating 300 Hz video. I put this in finding 11's statement.

Untracked entries such as `.bashrc` and `scripts` now show in `git status` at the repo root. They are not real files (each is a /dev/null device the sandbox puts in place), and I did not touch them. They should not be committed.
