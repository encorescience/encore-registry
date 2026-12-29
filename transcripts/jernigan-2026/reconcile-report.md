The reconciliation of `jernigan-2026-02` with `jernigan-2026-01` is written: one earlier finding was a mistake, nine are still present, and eight outcomes differ. `entry.py check` gives 0 errors, and both notebooks passed a clean run (1017 s and 101 s). After that run I changed only the new notebook's stated runtime in `entry.yaml` and the README, so the run stamp no longer matches and `entry.py run` would execute again. Nothing is committed.

## 1. Was the author blind?
Yes, `blind: true`. The audit lines are links to the pilot notes inside the protocol, the attempt's own run address, and one `git log` call. `tools/blind.sh` moves `.git` away for that run, and the output of the call was not kept in the transcript. I found no earlier results in the author's transcripts.

## 2. Earlier findings

| Earlier finding | Status | Now |
|---|---|---|
| 1. Units tables hold only spike times | still present | 2 |
| 2. Unit ids are not the paper's numbers | still present | 1 |
| 3. EXP2_4_18 stimulus onsets collapsed | still present | 3 |
| 4. EXP3_0_Pfus_11 spikes end early | `fixed`, but never real | none |
| 5. Set 4 files described as set 3 | still present | 4 |
| 6. Scramble face misnamed (659 for 649) | still present | 7 |
| 7. Head-only faces in four files | still present, found on prompt | 16 |
| 8. Table S2 body values do not match the data | still present | 9 |
| 9. Face pattern settings not available | still present | 15 |
| 10. Peak windows not published | still present | 10 |

- **Finding 4** was the earlier attempt's mistake. It read the end of an array stored unit after unit, which gives only the last unit's final spike (4328.9 s). Over all units, spikes run to 5054.5 s, past the last stimulus at 5026.3 s.
- **Finding 7** needed one correction, which finding 16 makes: the silhouettes shown on a body are in two of the four files, not all four.

## 3. New findings
5, 6, 8, 11, 12, 13 and 14.

## 4. Outcomes that changed

| Claim | Earlier → now | Cause | Evidence supports |
|---|---|---|---|
| `data-s1-unit-link` | reproduced → partial | label | partial |
| `methods-unit-counts` | blocked → partial | label | partial |
| `fig2g-localization-set1` | partial → reproduced | reading | not stated |
| `wasp-cell-count` | blocked → partial | label | not stated |
| `figs5-tip-of-shank` | not reproduced → partial | reading | partial |
| `scramble-coselective-also-silhouette` | reproduced → blocked | label | blocked |
| `figs6b-scramble-lateral` | not reproduced → partial | label | partial |
| `scramble-mantel-null` | reproduced → partial | label | reproduced |

- **`data-s1-unit-link`:** both find that unit numbers fail and matching by selectivity indices works. The earlier attempt judged the index match; this one judged the number match that the criterion names.
- **`methods-unit-counts` and `wasp-cell-count`:** sets 3 and 4 cannot be counted. The earlier attempt blocked the claims for that; this one judged the parts it could count.
- **`fig2g-localization-set1`:** the counts are 42/30/11 against 45/33/11. The gap is three wasp 3 units accepted under a looser matching rule, two of them doubtful, so the outcome rests on single links.
- **`figs5-tip-of-shank`:** the attempts took opposite ends of the shank as the tip. The mushroom body depths favour this attempt's choice.
- **`scramble-coselective-also-silhouette`:** neither attempt finds an exception. This one followed the rule that a claim depending on blocked claims is blocked.
- **`figs6b-scramble-lateral`:** the numbers are nearly the same (62.2% and 63.9%). This attempt gave credit for the part about shapes.
- **`scramble-mantel-null`:** both find no correlation. This attempt marked it down because there was no effect to disappear, yet kept `mb-mantel-null` as reproduced in the same situation.

## 5. Where the protocol did not fit
- **No status for a finding that was never true.** I used `fixed` for finding 4, and its note says it was never in the file. The site will show it as "Fixed", which wrongly suggests the owners repaired something; a `mistaken` status would help.
- **The earlier attempt was not verified.** The prompt says both went through verification, but `jernigan-2026-01` has no verification rounds and its author run is logged as a failure.
- **The earlier entry was missing.** `earlier-entry/` was empty and the clone held one commit, so I fetched more history from the repository's own remote. I removed my copy of the entry afterwards.
- **Partly countable claims have no clear rule.** That gap accounts for two of the eight differences.
