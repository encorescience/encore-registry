The `reconciliation` block is written in `attempts/chang-2023-02.yaml`, along with two added findings, and the entry's check gives 0 errors. The new notebook, `earlier_findings.ipynb`, checks four earlier findings directly. All four notebooks ran clean from a fresh environment in 18 min 41 s. I also added the new notebook to `entry.yaml` and one bullet to the README. No blind outcome, statement, note, claim or notebook was changed, and nothing was committed.

## 1. Was the author blind?
Yes (`blind: true`). The audit lines are links in the protocol text, the run's own provenance, and one directory listing. That listing showed the filename `summaries/chang-2023-01.md`, and the transcripts show no sign that it was opened.

## 2. Earlier findings

| Earlier | About | Status | Now |
|---|---|---|---|
| 1 | Removed trials not documented | still present | 1 |
| 2 | Units cannot be identified | still present | 21 (added) |
| 3 | No electrode locations | still present | 4 |
| 4 | Undescribed trial columns | still present | 3 |
| 5 | `start_time` equals stimulus onset | still present | 7 |
| 6 | Trials without light labelled `Stim_Vis` | still present | 2 |
| 7 | Three odd laser trains | still present | 6 |
| 8 | 88 and 91 count blocks, not switches | still present | 17 |
| 9 | Normalization in code and Methods differ | still present | 10, rest added as 22 |
| 10 | False alarm trials not resampled | still present | 13 |
| 11 | Coding-dimension session counts | still present | 12 |
| 12 | Clock not established in three sessions | fixed (see section 5) | none |
| 13 | One sham session fails the performance check | still present | 6 |

- **Finding 12:** the files did not change; the earlier check was too weak. The units of all three sessions tell licking from no licking. Their spike counts match the authors' own arrays in all but at most 0.12% of bins.
- **Finding 13:** the session is `YT080_190503`. It fails only because its short laser-only trials are timed from the laser's onset. With those realigned, all 101 cross-modal sessions pass.

## 3. New findings
Findings 5, 8, 9, 11, 14, 15, 16, 18, 19 and 20 are new. Findings 21 and 22 are marked `found: on_prompt`.

## 4. Outcomes that changed
None can be listed, so `outcomes` is empty. The claims were rewritten from the eLife version, and only `fig2f-prestim-predicts-touch-response` has the same id in both attempts. It is reproduced in both.

Several claims on the same results have new ids and different outcomes. These are my readings from the records and code. Only Figure 5b is in the block, in its `protocol` text.

| Result | Earlier | Now | Likely reason |
|---|---|---|---|
| Figure 5b switch counts | not reproduced | reproduced | Same counts; the new criterion also accepts all blocks |
| Laser-only licks | not reproduced | reproduced | Different lick windows and trial removal |
| Choice dimension, right against left licks | partial | reproduced | The new criterion has no tolerance on the value |
| ALM hit rate before the stimulus | reproduced | not reproduced | Random draw, with a bound at 0 |
| ALM tactile sensitivity before the stimulus | partial | reproduced | Random draw, with a bound near 0 |
| Rule-selective units (Figure 2c) | partial | reproduced | Mostly the random draw |
| Stimulus-selective units (Figure 2e) | reproduced | partial | Mostly the random draw |
| Random forest decoding | reproduced | partial | Out-of-bag scoring instead of ten-fold, and the draw |
| ALM light-to-touch transition | reproduced | partial | Fraction of trials ranked instead of the posterior |

## 5. What did not fit in the protocol
- **No status for a mistaken finding:** `fixed` is the closest for finding 12, but it suggests that the files were corrected. The note says they were not.
- **One `now` per finding:** earlier findings 2 and 9 are each covered by more than one new finding, so the rest is in the notes.
- **Matching by claim id:** when the claims are rewritten, this misses nearly every difference in outcome. A field linking old and new claim ids would help.
- **Missing pilot notes:** `docs/pilot-notes.md` has no section for pilot-11 or pilot-15 to 20. I took what I could of those changes from `docs/protocol.md`.
