The `reconciliation` block for `lohani-2022-02` is written, and the record check gives 0 errors. The full entry run passed: 1253 s for the main notebook and 157 s for the new `earlier_findings.ipynb`. I also added one paragraph on that notebook to the entry's README. The blind attempt's outcomes, its own ten findings and its verifications are unchanged. Nothing is committed.

## 1. Blindness

The author was blind, so I set `blind: true`. Every line the audit printed is protocol text, the instruction to stay blind, or this attempt's own provenance.

## 2. Findings of `lohani-2022-01`

| Earlier finding | Status | Points at |
|---|---|---|
| 1. ΔF/F times 49.9 s early | fixed | |
| 2. FaceMap, pupil, eye and video times | fixed | |
| 3. Parcellated series: imaging plane, masks, start time | fixed | |
| 4. ΔF/F descriptions, Allen parcels absent | fixed | |
| 5. VisualStimulus columns shifted | fixed | |
| 6. No Airpuff table in grabAM07 11262019 | fixed | |
| 7. Selection of air puffs not stated | fixed | |
| 8. Units and sign of wheel speed, pupil units | fixed | |
| 9. 263 pixels without calcium data | partly fixed (zeros are now NaN, the data are still absent) | 3 |
| 10. Side of the monitor not given | still present | 11 (added, `on_prompt`, minor) |
| 11. Missing mice and data | still present | 2 |

## 3. New findings

Findings 1, 4, 5, 6, 7, 8, 9 and 10 of `lohani-2022-02` are new.

## 4. Outcomes that differ

| Claim | Earlier | Now | Cause | Confidence |
|---|---|---|---|---|
| `fig3c-ach-sustained-face` | reproduced | partially | reading | medium |
| `fig3c-calcium-sustained` | partially | not reproduced | dataset changed | high |
| `fig3d-ach-frontal-above-visual` | reproduced | partially | dataset changed | high |
| `fig4a-ach-correlations-up-with-face` | reproduced | not reproduced | dataset changed | high |
| `s3-hemodynamic-correction` | blocked | partially | data used | medium |

- **The three `dataset_changed` claims:** these turn on the session grabAM07 11262019. The earlier version had no Airpuff table for it, so it was left out. The draft has the table, and the session adds a fourth mouse with one epoch per state. When I left the session out on the draft and kept the last quiet period, the earlier attempt's means and p-values came back.
- **`fig3c-ach-sustained-face`:** neither change is enough alone. The p-value is 0.027 in the earlier attempt, 0.042 with the session added, 0.048 with the quiet period after the last run left out, and 0.065 with both. The open choice is whether that quiet period counts.
- **`s3-hemodynamic-correction`:** the earlier attempt said the ACh3.0 part could be recomputed from the raw movies but did not do it. This attempt did.
- **Supported outcomes:** I gave `supports: partially_reproduced` for the ACh claim, `fig3d` and `s3`. I left it out for the calcium claim and `fig4a`, because one epoch in one mouse decides them.

## 5. What did not fit in the protocol

- `docs/pilot-notes.md` has no headings for pilot-11 or for pilot-15 to pilot-20. I read those changes from `docs/protocol.md`. No outcome differs because of a protocol rule.
- `cause` takes one value, but `fig3c-ach-sustained-face` needs two changes together. The note says so.
- `dataset_changed` is a slightly loose fit for the three claims: the session's recordings were in both versions, and only its Airpuff table was missing.
- Step 4 asks for claims "tested by both attempts", but `s3` was blocked earlier. I included it, as other records do.
- The claims file still says that grabAM07 11262019 has no air-puff table. The blind attempt has already put this to a reader.
