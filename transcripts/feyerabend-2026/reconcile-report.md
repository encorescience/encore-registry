The reconciliation of `feyerabend-2026-02` with `feyerabend-2026-01` is written. `entry.py check` gives 0 errors, and both notebooks ran from a clean environment (34 min for the main one, 1 min for the new one). The blind attempt's outcomes, statements, notes, claims file and notebooks are unchanged, and nothing is committed.

## 1. Blindness
The author was blind (`blind: true`). In its first revision it saw the filename `summaries/feyerabend-2026-01.md` in a directory listing, said so, and did not open it. The other audit lines are links to general docs, or its own notes.

## 2. Earlier findings

| Earlier | Subject | Status | Now |
|---|---|---|---|
| 1 | Location 'NA' in three M24G files | still present | 5 |
| 2 | Dendritic type and layer mostly missing | still present | 1 |
| 3 | Layer 'S' in one file | still present | 11 |
| 4 | PyrID description | still present | 11 |
| 5 | 24 of 45 reconstructions, no soma depth | still present | 2 (soma depth is 4) |
| 6 | npi amplifier not named | fixed (it was a mistake, see section 5) | none |
| 7 | No cell type or shared identifier | still present | 3 |
| 8 | Burst index is not the hero sweep's | still present | 12 |
| 9 | Adaptation is 1 minus the ratio | still present | 13 |
| 10 | Treatment of cells without a layer | still present, added on prompt | 23 |
| 11 | Undescribed stimulus offset | still present | 9 |
| 12 | 16 cells with two labels | still present | 14 |
| 13 | Time constant definition | still present | 20 |

Findings 6 and 10 were checked in the new `earlier_findings.ipynb`.

## 3. New findings
6, 7, 8, 10, 15, 16, 17, 18, 19, 21 and 22. Finding 4 (soma depth) is not pointed at by any item, but it was half of earlier finding 5, so it is not really new.

## 4. Outcomes that differ (15 of 39)

| Claim | Earlier → this | Cause | Why |
|---|---|---|---|
| `etype-labels` | reproduced → partial | reading | Judged on the match by feature values, or on the criterion's fallback, a new classification |
| `fig2b-aspiny-two-clusters` | blocked → reproduced | data_used | Not attempted earlier, for lack of time |
| `fig3b-marmoset-umap-better` | blocked → not reproduced | data_used | Same |
| `fig3b-mouse-features-better` | blocked → reproduced | data_used | Same |
| `sfig4c-human-accuracy` | blocked → not reproduced | data_used | Same |
| `fig3d-ppv` | blocked → partial | data_used | Same |
| `sfig2-amplifier-ap-height` | blocked → reproduced | data_used | This attempt took the dendritic types from the Source Data |
| `table1-fsi-rin-rheobase` | reproduced → partial | data_used | Three FSI in deep layers left out or kept (corrected p 0.047 or 0.060) |
| `fig4b-exc-length-rin` | not → reproduced | data_used | One A19W cell without an apical dendrite decides |
| `fig4d-ap-width-mixed-model` | not → reproduced | error (earlier) | The earlier time constant is over 20% off in 48 of 193 EXC cells |
| `fig3e-dendritic-type-by-prediction` | not → partial | label | Same numbers |
| `table1-exc-rin-rheobase` | not → partial | label | Essentially the same numbers |
| `fig4e-exc-surface-correlations` | not → partial | label | Neither meets the criterion |
| `fig5f-residual-burst-correlation` | not → partial | label | Neither meets the criterion |
| `fig5b-adaptation` | not → reproduced | label | Same numbers; this attempt adopted 1 minus the ratio, which the criterion does not list |

- **`fig4d-ap-width-mixed-model`:** confidence is medium. The attempts also use different amplifier levels (7 against 9), and both changes are needed to meet the criterion.
- **Checks outside the notebooks:** I ran both attempts' feature code on all 483 files and swapped one ingredient at a time. Those numbers are in the notes, but no committed notebook produces them.

## 5. What did not fit the protocol
- **No status for a mistaken finding.** All 147 files name the amplifier (`npi electronic`, `SEC-05X`) in attributes the first attempt did not read. I used `fixed`, and the note says nothing was fixed, but the dataset's page could wrongly suggest its owners changed something.
- **No cause for "not attempted".** Five claims were blocked only because the first attempt ran out of time. I used `data_used`, the nearest.
- **No rule for a partly met criterion.** When a criterion defines no partial result, one attempt recorded "not reproduced" and the other "partial". This alone explains four of the differences.
- **One pointer per finding.** `now` takes a single number, so earlier finding 5 could not point at both 2 and 4.
