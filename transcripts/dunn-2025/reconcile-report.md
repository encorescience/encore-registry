The reconciliation is written in `attempts/dunn-2025-02.yaml`. However, `entry.py check` still gives one error, which I couldn't fix within the rules (see section 5). Both notebooks pass a clean run (798 s and 30 s). The blind attempt's outcomes, notes, statements, claims file and main notebook are unchanged.

## 1. Blindness
The author was blind (`blind: true`). Every audit line is a README or protocol link, the instruction to stay blind, or the run's own URL. The transcripts show no access to the earlier record, entry or registry site.

## 2. Earlier findings
All eight are still present.

| Earlier | Subject | Now |
|---|---|---|
| 1 | Dandiset holds only raw images | 1 |
| 2 | 27 half-brain files with a wrong last axis | 2 |
| 3 | Template subject metadata, strain Unknown | 3 |
| 4 | FC121 turn states do not hold direction | 4 |
| 5 | Acquisition notes of seven recordings name another strain | 22, added `on_prompt`, minor |
| 6 | Unpublished methods and missing tables | 13, with parts in 5, 16 and 18 |
| 7 | RIV D of 0.248 does not fit its p | 12 |
| 8 | Undescribed 0.5 shift in the Figure 6 code | 11 |

- **Finding 2:** the blind attempt corrects the earlier reading. The 12 entries of the last axis are consecutive volumes in time.
- **Finding 5:** this was the only one that needed a direct check, in `earlier_findings.ipynb`. The strain field beside the notes is right in all 95 recordings.

## 3. New findings
6, 7, 8, 9, 10, 14, 15, 17, 19, 20 and 21 are new. Findings 5, 16 and 18 overlap parts of earlier finding 6, though no `now` points at them.

## 4. Outcomes that changed

| Claim | Earlier → now | Cause | Supports | Confidence |
|---|---|---|---|---|
| `fig2j-period-nesting` | partial → reproduced | reading | reproduced | high |
| `fig4bc-fwd-rev-amplitude-frequency` | not → partial | reading | – | medium |
| `rev-headswing-internalized` | partial → reproduced | error, earlier | reproduced | medium |
| `fig4jk-phase-stratifies-turn` | partial → not | label | – | high |
| `fig5i-termination-loading` | partial → reproduced | label | reproduced | high |
| `fig5ij-command-neurons-predict-halt` | not → partial | error, earlier | partial | high |
| `fig5m-headswing-predicts-turn` | not → reproduced | reading | – | medium |
| `fig6c-model-nesting` | reproduced → not | label | not reproduced | high |

- **`fig2j`:** the earlier attempt used summed derivatives for the headswing trace. With a dF/F projection, as the criterion names, its own code gives D 0.142, inside the band.
- **`fig4bc`:** the sine-fit code is unpublished. Starting values and amplitude bounds explain part of the gap in the frequency correlation (-0.050 against 0.252).
- **`rev-headswing`:** the earlier attempt skipped the criterion's trial filters for part 1. With them, its own fits give 0.705 in place of 0.419.
- **`fig4jk`:** the statistics are close, and the partial clause was read differently.
- **`fig5i`:** both correlations meet the criterion. The earlier attempt marked itself down for the neuron count, which the criterion does not judge.
- **`fig5ij`:** the earlier code used whichever side of OLQV was listed first. With the side nearest the objective, its own decoder gives 0.823 in place of 0.500.
- **`fig5m`:** the decoders read different headswing signals, and the earlier value (0.527) sits just under the 0.54 threshold.
- **`fig6c`:** the model runs agree. The integer peaks appear only with the plotted 0.5 offset.

The swap checks behind these diagnoses were run outside the entry; only their numbers are in the notes.

## 5. What did not fit
- **Remaining check error:** `attempts/dunn-2025-01.yaml` has no outcome for `zenodo-recordings-link`. The blind author added that claim to the shared claims file, and the checker now expects it of the earlier record too. This may fail the workflow's check. It needs either an exemption for claims added by a later author or an edit to the earlier record.
- **Earlier attempt not verified:** the brief says both attempts went through verification. `dunn-2025-01` has no verification rounds, and its only commit is marked "author (failure)".
- **Earlier entry missing:** `earlier-entry/` was empty and the clone shallow, so I ran `git fetch --deepen=200` and read the entry from commit `dcc341acc`.
- **One `now` per finding:** earlier finding 6 bundles several questions, so its note lists the other matches.
- **Before committing:** I added a line to the entry's README and listed the new notebook in `entry.yaml`. The working tree also shows untracked placeholders such as `.bashrc` and `.mcp.json`, and a `scripts` item I did not create, so files should be staged by name.
