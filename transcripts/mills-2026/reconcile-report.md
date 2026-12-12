The reconciliation block is in `attempts/mills-2026-02.yaml`. The new `entries/mills-2026/earlier_findings.ipynb` is listed in `entry.yaml`. Lock, check and run all pass: the three notebooks run in 140 s, 337 s and 197 s, and the check reports 0 errors. Nothing is committed.

**1. Blind: yes (`blind: true`).** The audit prints five lines:
- Three are the protocol's own link to the pilot notes.
- One is this run's own runner URL.
- One is the author writing its own `mills-2026-02` record.

None shows anything of `mills-2026-01`. The blind record does say "the first attempt" in a few notes (fig2-recorded-neurons, fig5j, figs13 and the helper's docstring). I checked those against `author.md`: they mean the author's own first round, whose first record had 112/0/22/0 for fig2 and name-based groups for fig5j. They do not mean `mills-2026-01`, but a reader could take them that way.

**2. Earlier findings**

| Earlier | Status | Now | Evidence |
|---|---|---|---|
| 1 Open Ephys pose off the spike clock | still_present | 1 | same problem, shown from speed at the shocks |
| 2 Neuropixels files have no events | still_present | 4 | |
| 3 no per-unit region, counts | still_present | 5 | same counts, 1515/885/633 |
| 4 uncurated ROIs | still_present | 6 | same counts, 847/608/1189/625 |
| 5 missing experiments | still_present | 8 | |
| 6 duplicates of 6197 and J933 | still_present | 3 | 6197 is reported as finding 2 |
| 7 Open Ephys group not stated | still_present | 11 | |
| 8 pose has no pixel scale | still_present | 9 | |
| 9 frame rate, imaged trials, clip start | still_present | 14 (on_prompt) | earlier_findings.ipynb |
| 10 checks that passed (severity none) | not_checked | – | rerun: holds except session 3026 |
| 11 questions for the authors | still_present | 12 | |
| 12 near-still pose frames | still_present | 15 (on_prompt) | earlier_findings.ipynb |

**3. New findings in mills-2026-02:** 7, 10 and 13. Findings 2 and 3 split the earlier finding 6 between them.

**4. Outcomes that differ (8 claims)**
- **fig3h-cs-decoded-paired-only** (earlier not_reproduced, now partially_reproduced): `random`. Both run the same decoder on the same 6 mice from the claim's seed, but they use the random generator differently. Under that seed the earlier attempt gets U = 32, p = 0.026 and this one U = 34, p = 0.0087. Only 1 of the 10 seed runs across both attempts reaches p < 0.01, so I set `supports: not_reproduced`.
- **The other seven are `label`**, all with high confidence. Both attempts got essentially the same numbers, and this attempt blocked claims the earlier one judged:
  - fig2-recorded-neurons (earlier not_reproduced): blocked for no per-unit region.
  - fig5j, fig5h, fig5k and fig5m (earlier partially_reproduced or not_reproduced): blocked because the curated ROIs are not marked in the files.
  - fig2o-region-differs-cs-reward and figs10-no-reward-relationship (earlier partially_reproduced): blocked because only one part of the test can be run.

**5. What did not fit the protocol**
- **Pilot notes:** `docs/pilot-notes.md` has no section after pilot-14. I took the pilot-19 and pilot-20 changes from `docs/protocol.md` instead: pilot-19 asked each finding for its code and versions, and pilot-20 stopped recording passed checks as findings. Neither change affects a differing outcome.
- **Earlier finding 10:** it records a check that passed, so none of the statuses fits. I used `not_checked` with an explanation, although I did rerun the check.
- **Earlier entry:** the history is squashed into one commit, so `git show $c:entries/mills-2026/...` returns the new entry. The only copy of the earlier code is `earlier-entry/`.
- **Stray files:** the sandbox puts `/dev/null` placeholders (`.bashrc`, `.idea`, `scripts`, …) in the repo root. They show as untracked in `git status`; I left them alone, and the workflow's commit should leave them out.
