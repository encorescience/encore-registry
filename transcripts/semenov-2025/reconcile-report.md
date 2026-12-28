The reconciliation of `semenov-2025-06` with `semenov-2025-05` is written. All 14 earlier findings are still present, and ten outcomes differ because the claims file was rewritten. `tools/entry.py check` gives 0 errors, and nothing the blind attempt recorded was changed.

Both notebooks ran cleanly (444 s and 67 s). I then edited text in `earlier_findings.ipynb`. Its code is identical to the executed copy, but the stored run stamp no longer matches, so the workflow may run the entry again.

## 1. Was the author blind?
**No (`blind: false`).** In its second revision run the author printed `summaries/semenov-2025-05.md`, a paragraph giving the earlier attempt's main results. `tools/blind.sh` does not hide `summaries/`.
- **Effect:** probably small. The outcomes were already set and had been through two verification rounds, and that run changed none of them.
- **Disclosure:** the transcript cut the printed text, and the run's report does not mention it.
- **Other runs:** the first author run and `author-revise-1` show no earlier results.

## 2. Earlier findings

| Earlier | Subject | Status | Now |
|---|---|---|---|
| 1 | 001274: no ROIs or cell identity | still present | 9 |
| 2 | 001273: no ROIs or shape groups | still present | 9 |
| 3 | 001034 is a copy of 001032 | still present | 1 |
| 4 | Tetrodotoxin text is wrong | still present | 8 |
| 5 | No 250-ms gluconate sessions | still present | 5 |
| 6 | Volts not calibrated | still present | 3 (also 4) |
| 7 | 3 of 8 Di-8-ANEPPS neurons | still present | 6 |
| 8 | 16 x 16 pixels, frame counts, first frame | still present | 17 (also 12) |
| 9 | 140-um electrode gap | still present | 16 |
| 10 | 001030 subjects, short recordings | still present | 13 (also 14) |
| 11 | 001274 recordings in tetrodotoxin | still present | 31, added on prompt |
| 12 | Soma ROI question | still present | 17 |
| 13 | Volts to field question | still present | 23 |
| 14 | AP counting question | still present | 21 |

I checked three directly in `earlier_findings.ipynb`:
- **Finding 8:** the frame counts are unchanged; 59 of 178 recordings in 001032 have 900 frames.
- **Finding 9:** the earlier statement is wrong about 001035, whose 254 files give no gap at all.
- **Finding 11:** 112 of the 136 recordings in the last series are described as made in tetrodotoxin. They date from 2024-08-02, not 2024-08-24.

## 3. New findings
2, 7, 10, 11, 15, 18, 19, 20, 22, 24, 25, 26, 27, 28, 29 and 30. Findings 4, 12 and 14 also have no pointer, but they cover parts of earlier findings 6, 8 and 10.

No verifier has reviewed finding 30 (it was added in the last revision) or finding 31.

## 4. Outcomes that changed
All ten have the cause `claims_changed`, with high confidence.

| Claim | Earlier | Now | Evidence supports |
|---|---|---|---|
| `fig1-excitation-block` | not reproduced | partial | not settled |
| `fig2-modulated-locks-to-beats` | not reproduced | partial | partial |
| `fig3c-sustained-firing-2s` | reproduced | partial | not settled |
| `fig4-no-pole-difference` | blocked | not reproduced | not settled |
| `fig4-discharging-slower` | blocked | partial | partial |
| `fig4-pooled-time-constants` | blocked | not reproduced | not settled |
| `fig6b-pulse-sensitivity` | blocked | not reproduced | not settled |
| `fig6c-sine-sensitivity` | blocked | partial | not settled |
| `fig6d-sine-less-than-pulse` | blocked | partial | partial |
| `threshold-depolarization-estimate` | blocked | not reproduced | not settled |

- **First three:** the criteria differ.
  - Excitation block: 3 of 42 neuron and carrier pairs under the old rule, 3 of 7 neurons under the new one.
  - Beats: sustained depolarization is now allowed in up to 10% of sessions.
  - 2-s waves: the block must now appear in more than half of the neurons; it does in 2 of 4.
- **Other seven:** the old claims file blocked any claim whose ROIs were not in the dataset, and the new one has them rebuilt.
- **Camera level:** subtracting the camera's level without light would make `fig4-no-pole-difference`, `fig6b` and `fig6c` reproduced, so those outcomes are not firm.

## 5. What did not fit in the protocol
1. `tools/blind.sh hide` leaves `summaries/` in the checkout, so later repeat attempts can see earlier results the same way.
2. The audit matches attempt ids and web addresses only. It caught this case because the id was in the file name, and the cut transcript hides what was printed.
3. `docs/pilot-notes.md` has no section after pilot-14. I took the changes for pilot-18 to pilot-20 from `docs/protocol.md`.
4. `earlier-entry/` was empty, so I read the earlier entry from git.
5. An earlier finding can have only one `now`, but findings 6, 8 and 10 are each split over two new ones.
6. Three earlier claims (`fig2d-20khz-twofold-threshold`, `figs1-di8-anepps-control`, `figs2-ttx-blocks-depolarization`) have new ids, so their outcomes are not compared.
