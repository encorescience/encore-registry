The `reconciliation` block is in `attempts/pagan-2025-02.yaml`. The record check gives 0 errors, and both notebooks pass from a clean environment (31 min and 4 min). The blind attempt's outcomes, statements, notes, claims file and notebook are unchanged. Nothing was committed.

## 1. Was the author blind?
I set `blind: false`. The transcripts show no sign that the author opened any file of `pagan-2025-01`. Two inputs the protocol gives the author did carry earlier results, and the author disclosed both:
- **Claims file:** it says both readings of the choice-axis angle fall outside the tolerance. Its header also gives a few results seen before the criteria were set.
- **Release notes of 0.261214.1353:** they list corrections matching earlier findings 3, 6, 7 and 9, without naming an attempt.

## 2. Earlier findings

| # | Earlier finding | Status | Now |
|---|---|---|---|
| 1 | No electrophysiology | still present | 1 |
| 2 | Units not linked to sessions | still present | 15 |
| 3 | Laser wavelength 473 nm | fixed (450 nm in all 42,596 epochs) | |
| 4 | Four rats with optogenetic epochs, paper has three | still present | 6 |
| 5 | Ages outside 6 to 24 months | still present | 3 (and 2) |
| 6 | Sessions lacking outcome or pulse columns | fixed | |
| 7 | P189 210516a missing | fixed | |
| 8 | Six sessions not in the paper's tables | still present | 20, added `on_prompt` |
| 9 | Strengths stored as integers | fixed (all float64) | |
| 10 | `good` flag and capped weights | still present | 19 (the cap only) |
| 11 | Ridge penalty differs from code | still present | 10 |
| 12 | Angle 4.73 degrees, not 1.6 | still present | 11 |
| 13 | Unit counts and slope sign | still present | 8 (and 9) |

- **Finding 6 is a judgement call:** outcome codes are now in every task session. Some sessions still omit `hit_history` or a pulse column, but the file descriptions now say this happens only when the column would be empty.
- **Finding 2 had a counting error:** the earlier 110 and 112 sessions are too low, because its notebook counted session names without the rat. Counting by rat and name gives 177 for the same rule as the 110. That check is not in the entry's notebooks.

## 3. New findings
4, 5, 7, 12, 13, 14, 16, 17 and 18. Findings 2 and 9 are not new, since they cover parts of earlier findings 5 and 13.

## 4. Outcomes that changed
All three were blocked in the earlier attempt.

| Claim | Now | Cause | Why |
|---|---|---|---|
| `fig1e-choice-axis` | reproduced | `reading`, high confidence | The paper does not say what the 81.3% and 73.3% are shares of. This attempt assumed the choice kernels (78.3% and 76.9%); the readings based on the method the text names miss the 73.3%. |
| `fig1f-irrelevant-encoded` | reproduced | `error` in the earlier attempt, high confidence | It was blocked for needing a MATLAB fit, but the fitted parameters are in the paper's repository. The evidence supports reproduced, though it leans on one rat, P100. |
| `fig5c-engineered-rnn` | partially reproduced | `error` in the earlier attempt, medium confidence | It was blocked as not runnable, but a NumPy port ran 210 networks in 507 s. The result depends on settings the paper does not give, so I marked no supported outcome. |

## 5. Where the protocol did not fit
- **Blindness:** the author is told to use the claims file and reads the release notes, so an author who opens nothing else can still see earlier results.
- **Pilot notes:** `docs/pilot-notes.md` has no headings for pilot-11 or pilot-15 to 20. I took the later rules from `docs/protocol.md` and `tools/entry.py`.
- **Earlier entry:** the `git show` command in the instructions returns the new entry, because this checkout has one commit. I used `earlier-entry/`.
- **One `now` per finding:** earlier findings 5 and 13 each match two new ones, so the second is named only in the note.
- **Errors behind matching outcomes:** the block has no field for these. The session-count error in `neural-link` is recorded only in the note on finding 2.
- **Blocked claims:** no `cause` value clearly covers a claim wrongly judged impossible to run. I used `error`, as earlier records did for wrong runtime estimates.
