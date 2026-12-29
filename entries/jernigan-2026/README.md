# Jernigan et al. (2026) from dandiset 000578

Tests the findings of [Jernigan et al. (2026)](https://doi.org/10.1016/j.cell.2026.10.052), on wasp
neurons selective for the faces of other wasps, on
[DANDI:000578](https://dandiarchive.org/dandiset/000578/0.261027.1550). The dandiset holds one file per
wasp (31 wasps, four stimulus sets) with the raw recording, the stimulus images and table, and every
spike-sorted unit. This is a repeat attempt, made blind to the earlier ones.

The units in the files carry no mark of which ones the paper analysed (the visually responsive units),
no channel or neuropil, and ids renumbered from the paper's. For stimulus sets 1 and 2 the preprint's
per-unit tables supply the units and their neuropils; they are linked to the dandiset's units by their
selectivity indices, with the front wasp index agreeing for 96% of the table's units. The claims on sets 3 and 4, and the counts
over all four sets, are blocked.

| Claim | Outcome |
|---|---|
| Unit link by the table's unit numbers | Partially reproduced (most numbers exist, most name another unit; linked by selectivity indices instead) |
| Units and wasps per stimulus set | Partially reproduced |
| Example units 186, 270, 365 prefer front wasps | Reproduced |
| Other categories' SI centred near 0 | Reproduced (sets 1 and 2) |
| Unit 270 responds less to faces without a body | Reproduced |
| Body context across units with SI > 0.2 | Partially reproduced |
| 47 set 1 front wasp selective units, 35 in the lateral protocerebrum, 11 in the mushroom bodies | Reproduced (resting on the link rule) |
| 77 wasp cells, 35 in set 1 | Partially reproduced (set 1 only, resting on the link rule) |
| More wasp cells toward the shank tip | Partially reproduced (set 1, because of one wasp, and not set 2; resting on the tip being at large depth) |
| Front wasp and silhouette SI correlate | Reproduced (sets 1 and 2) |
| Scramble SI correlates over units, not among wasp cells | Reproduced (sets 1 and 2 pooled; set 2 alone correlates) |
| Strongest single trial to a colored wasp in 30 of 35 cells | Not reproduced |
| Unit 330 varies more to front wasps | Not reproduced |
| Higher CV to front wasps than to silhouettes | Partially reproduced |
| 24% of units silhouette selective, across neuropils | Partially reproduced (across neuropils, not 24%) |
| Scramble selectivity in the lateral protocerebrum like front wasp selectivity | Partially reproduced (shapes differ, the proportion is not similar; resting on a reading of "within 10%") |
| No relationship between scramble and front wasp rates by body | Reproduced |
| Scramble SI drops below front wasp and silhouette SI | Reproduced in the population (below silhouettes only to about 540 ms; 4 of 33 single cells agree, where the paper says single units do too) |
| Face CV above body CV in all cells | Not reproduced |
| 12 of 35 cells vary more across faces (F-test) | Not reproduced |
| Face CV higher with 10 faces subsampled | Not reproduced |
| 5 of 242 SI > 0 units vary more to bodies | Not reproduced |
| Population differs among faces, no single cell does | Reproduced (resting on the peak window, and on the link of two doubtful cells) |
| Face preferences differ between cells of one wasp | Reproduced by the criterion, but weak evidence: trials shuffled over faces usually meet it |
| 9 to 10 PCs in neural and facial pattern space | Reproduced (resting on the facial pattern space computed here) |
| Neural and facial pattern distances correlate (Mantel, five claims) | Three not reproduced (wasp cells, single wasps, 239 units); the scramble absence partially reproduced and the mushroom body absence reproduced, neither informative. All conditional on the facial pattern space computed here |
| Counts over all four sets and all 77 wasp cells (nine claims) | Blocked: metadata insufficient |
| Set 3 and set 4 claims (six claims) | Blocked: metadata insufficient |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The record, with the reasons and the differences from the paper's method, is
[`attempts/jernigan-2026-02.yaml`](../../attempts/jernigan-2026-02.yaml).

Checks made on the data: the number of wasps per stimulus set, stimulus durations and spacing, trial counts
per category, the units table's columns and the number of sorted units, that spikes and stimulus onsets
share a clock (rates rise after onset, and the front wasp contrast of the table's wasp-selective units
appears after onset and not before), and that the body labels match the image
names in every set 1 file and, in a sample of 3 of the 30 faces, the images in the files of the three wasps with set 1
wasp cells.

What was found: the units table has no unit selection, location or paper unit number; wasp 19's stimulus
onsets are unusable; in seven set 1 files the electrode locations are scattered along the shank and only partly match
the published neuropils (38 to 93% of units); the set 4 files call their stimulus table set 3; set 2 pools side wasps and side
silhouettes; sets 3 and 4 have 800 ms of grey between images where the paper states 1200 ms; two set 1 files
lack a few trials; in all set 1 files the scrambles of one face carry another face's name. The preprint Table S2's body coefficients
of variation cannot be reproduced from the dandiset, whose body labels match its images; with those labels
the face over body result of Figure 5 is not found, and the direction flips (paired t = -1.85, p = 0.073). The table's body values are at the level of shuffled labels,
and its face over body F-test favours faces even with no effect. The body context result across units matches
the paper when units are chosen by their silhouette index, not their front wasp index.

- `reproduce_jernigan_2026.ipynb`: the analysis. It takes about nine minutes, most of it streaming the
  stimulus tables and spike times of the 20 set 1 and set 2 files, and needs about 8 GB of memory.
- `earlier_findings.ipynb`: the findings of the earlier attempt, jernigan-2026-01, that this attempt did not report,
  checked by the reconcile step; no outcome rests on it. It takes up to two minutes.
- `wasp.py`: streaming the files, binning spikes, selectivity indices under the claims file's readings,
  and the link to the preprint's per-unit tables. Other notebooks on this dandiset can import it.
