The reconciliation of `azcorra-2023-02` with `azcorra-2023-01` is written, and `python tools/entry.py check` gives 0 errors. Both notebooks ran from a clean environment. The blind attempt's outcomes, notes, findings 1 to 17 and notebook are unchanged. Nothing is committed.

## 1. Was the author blind?

No, by a narrow margin, so I set `blind: false`. The author read the start of the archive's release notes for this version. They mention a reproduction attempt, and their first item (coordinates changed from ML, AP, DV to AP, ML, DV) is the earlier finding 1. The author reported this and stopped there. The transcripts show no earlier outcome or measured value, though long outputs in them are cut.

## 2. Earlier findings

| Earlier finding | Status | Now |
|---|---|---|
| 1. Coordinate order | fixed | |
| 2. Description of the 405 nm cross-correlation column | fixed | |
| 3. dF/F normalization not stated | fixed | |
| 4. Exclusion flags missing | fixed | |
| 5. Unconsumed rewards missing | fixed | |
| 6. Subject ids ending in L, and ages | partly fixed (ids fixed, age still a range) | 18 |
| 7. Paper link and asset summary | partly fixed (link fixed, summary not) | 19 |
| 8. Fibers without coordinates | still present (1281 of 2137) | 20 |
| 9. Response windows, Methods against code | still present | 9 |
| 10. Reported lags and uncorrected p-values | still present | 9 |
| 11. Artifact edge conditions | still present | 8 |
| 12. Inconsistencies within the paper | still present | 13 |

- **Added findings:** 18, 19 and 20 are marked `found: on_prompt`. I rated 20 major, and 18 and 19 minor.
- **Matches that cover only part:** the blind attempt's finding 9 covers the trough lag of earlier finding 10. Its finding 13 covers the mouse count of earlier finding 12. The parts it missed still hold, and the notes say so.
- **New detail in finding 20:** the only five SNc fibers with coordinates (`sub-Raldh-1849`, 2021-06-23) are placed at AP +0.50, a slice of the striatum.

## 3. New findings

1, 2, 3, 4, 5, 6, 7, 10, 11, 12, 14, 15, 16 and 17.

## 4. Outcomes that changed

I ran both attempts' code. On the same recordings it gives the same numbers for `fig5ab` and nearly the same for `ed1h`.

| Claim | Earlier | Now | Cause |
|---|---|---|---|
| `recording-counts-locomotion` | not reproduced | partially reproduced | `reading` |
| `fig5ab-transient-scaling` | partially reproduced | reproduced | `reading` |
| `ed1h-aldh1a1-depth` | partially reproduced | reproduced | `error`, in the earlier attempt |

- **`recording-counts-locomotion`:** the earlier attempt judged each second fiber by its own 405 nm artifacts, as the Methods read. This one used the first fiber's result, as the published code does. The counts are 50, 28, 82, 89, 85 against 42, 22, 43, 64, 73. I left `supports` out, because the outcome depends on which rule is meant.
- **`fig5ab-transient-scaling`:** this follows from the same choice. The earlier attempt's own values over this attempt's recordings give 213.8, 243.5 and 196.7%, which match this attempt's 214, 243 and 197%. The evidence supports reproduced.
- **`ed1h-aldh1a1-depth`:** the earlier notebook (cell 76) counted a recording at exactly 3.0 mm as below 3 mm, which turned the mean from -0.0005 to +0.0001. The criterion supports reproduced, but the sign rests on four recordings and cannot be told from zero.

## 5. What did not fit in the protocol

- **Release notes break blindness:** the author must read the archive's metadata, and here it describes the earlier attempt's findings. The prompt could tell authors to skip release notes, or `tools/blind.sh` could supply them with that text removed.
- **One `now` per finding:** earlier findings that list several problems (10 and 12) match a new finding only in part, and only the note can say so.
- **`reading` or `error`:** the earlier attempt meant to follow the code's selection and missed the first-fiber rule, so `error` could be argued. I chose `reading` because the Methods support what it did and the rule needed a reader's answer.
- **Pilot notes stop at pilot-14:** I took later changes from `docs/protocol.md`. None of the protocol changes caused a changed outcome.
- **No older claims file:** this checkout's history is one commit, so I could not compare the claims file word for word. I relied on the tolerances and conditions in the earlier record and notebook.

I also added `earlier_findings.ipynb` and its helper `earlier_checks.py` to the entry, and listed both in `entry.yaml` and the README.
