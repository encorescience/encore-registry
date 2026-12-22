I've written the `reconciliation` block into `attempts/even-chen-2019-03.yaml` and added `entries/even-chen-2019/earlier_findings.ipynb` to `entry.yaml`. The lock file did not change, `python tools/entry.py check entries/even-chen-2019` reports 0 errors, and both notebooks passed `run` from a clean environment (848 s and 71 s). Nothing is committed.

**1. Blind: yes.** The audit found six lines. Five are links to the pilot notes, the README and the website, read as part of the docs. The sixth is the runner URL in the record the author wrote. None of them points at even-chen-2019-02's results.

**2. Earlier findings**

| Earlier | Problem | Status | Now |
|---|---|---|---|
| 1 | 8 of J's 16 sessions missing | still_present | 1 |
| 2 | R's line-session dates exchanged | still_present | 2 |
| 3 | No-delay shares (J 19.6%, R none), R delays up to 1000 ms | still_present | 4 (finding 3 covers R's missing no-delay trials) |
| 4 | R's x-axis targets 5.2 to 120 mm, 10.4 mm apart | still_present | 2 |
| 5 | J's reaction time does not depend on the delay | still_present, checked in the new notebook | 7 (`on_prompt`) |
| 6 | R's 912 of 1340 trials in save_tag blocks 6, 8 and 10 | still_present | 5 |
| 7 | Question to the authors: how R's two line tasks' distances were grouped | still_present, the data side checked in the new notebook | 8 (`on_prompt`) |

On finding 5, the check gives J r = -0.020 to -0.045 with the delay, and its 0 and 1 ms trials have the same median reaction times as the delayed ones. R's r is -0.39 to -0.42.

**3. New findings:** 6 (the SVM hyperparameters question). Findings 7 and 8 are the two `on_prompt` additions above; the other five all match earlier findings.

**4. Outcomes that changed.** The claims file was rewritten from the paper between the two attempts, and that explains almost all of the changes.

| Claim | Earlier → now | Cause | Why |
|---|---|---|---|
| session-configurations | partially → not_reproduced | claims_changed | Same data. The old criterion's "partially when only horizontal and vertical are exchanged" clause is gone. Supports not_reproduced. |
| j-sessions-complete | not_reproduced → blocked | label | Same 8 sessions and trial counts. The earlier attempt wrote its own criterion because the file had none. Under the protocol, missing data means blocked. Supports blocked, medium confidence. |
| spatial-plane-variance | partially → not_reproduced | claims_changed | Nearly identical shares. The old 4-of-7 partial clause is replaced by "all eight". |
| plane-timecourse | partially → not_reproduced | claims_changed | The old measure was rescaled to its own minimum, which forces it to reach 0. The new one is a share of the value at onset (never below 11 to 25%), and the tolerance dropped from 50 to 25 ms. |
| on-greater-than-off | partially → reproduced | claims_changed | Both get J vertical p ≈ 0.07 with the whole-session baseline. The new file adds baseline reading O1 b, under which J vertical has p = 3e-3. |
| svm-3rings-by-ring | partially → not_reproduced | claims_changed | Accuracies agree under default hyperparameters. The old partial clause is gone. |
| arc-error-distance-independent | not_reproduced → reproduced | claims_changed | Both find a difference under defaults. The new file names tuned hyperparameters as a reading, which gives p = 0.088 and 0.195, but this is seed-sensitive. |

**5. Where the protocol did not fit**
- `earlier-entry/` holds even-chen-2019-01's entry (version 0.220124.2156, `premotor.py`), not -02's. The clone is shallow (one commit), so `git log -- attempts/even-chen-2019-02.yaml` gives HEAD, where the entry is -03's. A `git fetch --deepen` timed out. I read -02's code from the file writes in `transcripts/even-chen-2019/attempt-02/author.md`. That transcript covers only -02's first author run, so later revisions were checked against its record and notebook text.
- The claims file changed between the two attempts, so `claims_changed` is the cause for most outcomes. The prompt's "same protocol" note is true, but it does not cover this.
- Earlier finding 7 is a question about the paper. I counted it as still present because the data behind it are unchanged, and added it as finding 8. If questions about the paper should not be re-added this way, `not_checked` would be the alternative.
