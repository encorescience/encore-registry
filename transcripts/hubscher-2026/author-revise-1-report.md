The round 1 revision of `hubscher-2026-01` is done, and three outcomes changed. The entry ran from a clean environment in 61 s and its check gives 0 errors. Nothing is committed or pushed.

The verifier agreed with all 29 recorded outcomes, so each change below comes from fixing a problem it raised. The record now has 15 reproduced, 10 partially reproduced, 2 not reproduced and 2 blocked.

## Outcomes that changed
| Claim | Before | Now | Why |
|---|---|---|---|
| `fig3abc-cmg-arm-comparable` | reproduced | partially reproduced (assumed baseline B1) | On B1 the mean pressure rise is no longer higher in bladder filling (43.67 against 44.11 mmHg). It still is on B2 and B3. |
| `no-level-difference-except-cmg-hr` | reproduced | partially reproduced | The heart rate change during ARM now differs by injury level (p = 0.038). This is fragile and is recorded as such. |
| `cmg-pressure-most-common-trigger` | not reproduced | blocked, `methods_underspecified` | The ranking reverses between 20 and 40 s windows, and at 30 s one or two participants decide it. The paper gives no window. |

## Corrected
- **ARM insertion period:** testing other window lengths, as the verifier asked, exposed an error of mine. In six sessions "start arm", typed 2 to 27 s before the pull-through, had cut the insertion out. An untyped insertion now starts 180 s before the pull-through, the median where it was typed, or at the end of the muscle test if that is later. This moved most ARM numbers and caused the first two changes above.
- **Trigger counts:** B40, A108 and A102 are left out because their maximum bladder pressure cannot be placed in time. The A102 mismatch is added to the finding on incomplete recordings.

## Added
- **Questionnaires:** scores for every form, and pictures of all forms without a tick. No form has only cramping or spasms circled, so the bowel count stays at 29. B254 wrote "discomfort" beside "Normal"; counting it would make the bowel claim reproduced, and the notes say so.
- **Symptoms:** every matched comment is printed, and none is negated. Counting only comments typed during the fill gives 32.7%, which is outside the tolerance.
- **Triggers:** event times for each participant, with variants for clock alignment and for sensations typed at the stop.
- **Settings:** a table varying the artefact limit, baseline lengths and ARM periods. On B1, both parts of `upper-cervical-less-hr-reduction` hold with most other artefact limits and baseline lengths. I kept it as partially reproduced on B1 as defined.

## Not done, and why
- **Catheter timing:** no comment shows that the first 60 s come before the catheters, so B2 remains an assumption.
- **protocols.io records:** I read the two public pages the dataset links to. Neither defines a resting period or an event window.
- **Questions for a reader:** none added, as the verifier found no misreading that changes an outcome.
- **Critical finding (A243):** its review belongs to round 2.
- **Temporary files:** deleting my working files, including a cache of reduced data, was denied because it needed approval. They are in `/tmp/claude-1001`, outside the repository.

The verifier's opening tally (16, 9, 3, 1) does not match its own table (17, 8, 3, 1). I followed the table and noted this in the record.
