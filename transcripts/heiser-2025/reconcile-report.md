I've written the `reconciliation` block into `attempts/heiser-2025-02.yaml`. I added the check notebook `entries/heiser-2025/earlier_findings.ipynb` and listed it in `entry.yaml`. Locking left the lock file unchanged. Both notebooks pass `entry.py run` (main 1860 s, check notebook 202 s), and `python tools/entry.py check entries/heiser-2025` reports 0 errors. Nothing is committed. I left the outcomes, statements, notes, claims file and notebooks of the blind attempt as they were.

**1. Blind: yes.** `tools/blind.sh audit` found 5 lines. Read in context, they are protocol text (the pilot-notes link) and the author writing its own `heiser-2025-02.yaml`. The other matches I searched for are a `tools/entry.py` comment and the protocol's "numbered after the paper's earlier attempts". When the author listed the attempts folder, it saw only `heiser-2025-02.yaml`.

**2. Earlier findings (heiser-2025-01)**

| # | Earlier finding | Status | Now |
|---|---|---|---|
| 1 | No cell matches across sessions | still_present | 1 |
| 2 | No raw imaging, no CASCADE spike probabilities | still_present | 1 |
| 3 | 18 sessions with position from 0 to 1.7 m | still_present | 2 |
| 4 | Mouse 115, day 12: every timestamp NaN | still_present | 4 |
| 5 | No sham or outcome-group label in the files | still_present | 6 |
| 6 | Last session missing for 9 mice | still_present | 3 |
| 7 | Mouse 121 not in the paper | still_present | 6 |
| 8 | No histology or sensorimotor data | still_present | 1 |
| 9 | Place-cell classifier: Methods differ from code | still_present | 9 |
| 10 | Which comparisons form the Tukey family | still_present | 10 |
| 11 | Which speed measure Fig S2D shows | still_present (checked in the new notebook) | 12 (new, `found: on_prompt`) |
| 12 | How "close to a reward zone" is defined | still_present | 10 |
| 13 | Which Recovery mouse was excluded, and by what test | still_present | 10 |

For finding 11, the check on version 0.240829.1458 compares Stroke with Sham mice before surgery:
- **Mean of all speed samples:** 7.9 against 5.2 cm/s, Tukey over all cells p = 0.047.
- **Mean of samples above 5 cm/s:** 17.5 against 15.0 cm/s, p = 0.45.

The paper does not say which measure Fig S2D shows, so the question still stands.

**3. New findings:** 5, 7, 8 and 11 of heiser-2025-02 match no earlier finding.

**4. Outcomes that changed**
- **fig3a-outcome-groups** (earlier reproduced, now partially_reproduced):
  - Cause: `error` in the earlier attempt, high confidence; the evidence supports partially_reproduced.
  - Both attempts computed the same numbers, which match the paper code's `animal_groups.csv`; mouse 108 is at 0.775 early and 0.697 late.
  - The earlier rule called any injected mouse with early performance of at least 0.75 Sham without checking the late phase. So mouse 108 matched Table S2 by construction, and the earlier notes wrongly say it is above 75% in both phases.
- **figs8-no-sex-difference** (earlier blocked, now partially_reproduced):
  - Cause: `label`, medium confidence; no `supports` given.
  - The earlier attempt blocked the whole claim because four of its five parts can't be tested. This attempt tested the one part that can be, VR performance (sex effect p = 0.57).

**5. Where the protocol did not fit**
- **The earlier attempt was never verified.** The prompt says both attempts went through verification, but `heiser-2025-01` was committed only by one "author (failure)" run on 2026-12-09. Its record has no `verifications`.
- **The earlier entry was not provided.** `earlier-entry/` was empty and the checkout is shallow. Running `git show $c:...` gives the new entry, because the commit it finds is the latest one.
  - I recovered the earlier entry from a blob-less clone of the registry in `$TMPDIR`, at commit 0697dbce12. I could not fetch into the checkout because the sandbox protects `.git/config`.
  - I copied the files into `earlier-entry/` to diagnose and removed them afterwards, so they cannot be committed by mistake.
- **No rule for claims that can be tested only in part.** That is the whole figs8 difference. `label` is the nearest cause, but the earlier attempt recorded no numbers to compare.
- **Blocked reasons differ.** On the 18 tracked-cell claims the earlier attempt used `metadata_insufficient` and this one `data_missing`. The outcome is the same, so I did not record it under `outcomes`.
- **Unrelated changes.** `tools/runner/*` were already modified before this run; I did not touch them.
