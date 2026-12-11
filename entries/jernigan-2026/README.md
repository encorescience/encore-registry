# Jernigan et al. (2026) from dandiset 000578

Tests the findings of [Jernigan et al. (2026)](https://doi.org/10.1016/j.cell.2026.10.052), on wasp
neurons selective for the faces of other wasps, on
[DANDI:000578](https://dandiarchive.org/dandiset/000578/0.261027.1550). The dandiset holds one file per
wasp (31 wasps, four stimulus sets) with the raw recording, the stimulus images and table, and every
spike-sorted unit. This is a repeat attempt, made blind to the earlier ones.

The units in the files carry no mark of which ones the paper analysed (the visually responsive units),
no channel or neuropil, and ids renumbered from the paper's. For stimulus sets 1 and 2 the preprint's
per-unit tables supply the units and their neuropils; they are linked to the dandiset's units by their
selectivity indices, which agree for 96% of the table's units. The claims on sets 3 and 4, and the counts
over all four sets, are blocked.

| Claim | Outcome |
|---|---|
| Unit link by the table's unit numbers | Not reproduced (linked by selectivity indices instead) |
| Units and wasps per stimulus set | Partially reproduced |
| Example units 186, 270, 365 prefer front wasps | Reproduced |
| Other categories' SI centred near 0 | Reproduced (sets 1 and 2) |
| Unit 270 responds less to faces without a body | Reproduced |
| Body context across units with SI > 0.2 | Partially reproduced |
| 47 set 1 front wasp selective units, 35 in the lateral protocerebrum, 11 in the mushroom bodies | Reproduced (resting on the link rule) |
| 77 wasp cells, 35 in set 1 | Partially reproduced (set 1 only) |
| More wasp cells toward the shank tip | Not reproduced |
| Front wasp and silhouette SI correlate | Reproduced |
| Scramble SI correlates over units, not among wasp cells | Reproduced |
| Strongest single trial to a colored wasp in 30 of 35 cells | Not reproduced |
| Unit 330 varies more to front wasps | Not reproduced |
| Higher CV to front wasps than to silhouettes | Partially reproduced |
| 24% of units silhouette selective, across neuropils | Not reproduced |
| Scramble selectivity in the lateral protocerebrum like front wasp selectivity | Not reproduced (resting on a reading of "within 10%") |
| No relationship between scramble and front wasp rates by body | Reproduced |
| Scramble SI drops below front wasp and silhouette SI | Partially reproduced |
| Face CV above body CV in all cells | Not reproduced |
| 12 of 35 cells vary more across faces (F-test) | Not reproduced |
| Face CV higher with 10 faces subsampled | Not reproduced |
| 5 of 242 SI > 0 units vary more to bodies | Not reproduced |
| Population differs among faces, no single cell does | Reproduced (resting on the peak window) |
| Face preferences differ between cells of one wasp | Reproduced |
| 9 to 10 PCs in neural and facial pattern space | Reproduced (resting on the facial pattern space computed here) |
| Neural and facial pattern distances correlate (Mantel, five claims) | Three not reproduced (wasp cells, single wasps, 239 units); two absences reproduced but uninformative |
| Counts over all four sets and all 77 wasp cells (nine claims) | Blocked: metadata insufficient |
| Set 3 and set 4 claims (six claims) | Blocked: metadata insufficient |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The record, with the reasons and the differences from the paper's method, is
[`attempts/jernigan-2026-02.yaml`](../../attempts/jernigan-2026-02.yaml).

Checks made on the data: the number of wasps per stimulus set, stimulus durations and spacing, trial counts
per category, the units table's columns and the number of sorted units, that spikes and stimulus onsets
share a clock (rates rise after onset, and the front wasp contrast of the table's wasp-selective units
appears after onset and not before), and that the front wasp images' body labels match the images.

What was found: the units table has no unit selection, location or paper unit number; wasp 19's stimulus
onsets are unusable; the set 4 files call their stimulus table set 3; set 2 pools side wasps and side
silhouettes; sets 3 and 4 have 800 ms of grey between images where the paper states 1200 ms; two set 1 files
lack a few trials; one face's scrambles carry another face's name. The preprint Table S2's body coefficients
of variation cannot be reproduced from the dandiset, whose body labels match its images; with those labels
the face over body result of Figure 5 reverses.

- `reproduce_jernigan_2026.ipynb`: the analysis. It takes about five minutes, most of it streaming the
  stimulus tables and spike times of the 20 set 1 and set 2 files, and needs about 8 GB of memory.
- `wasp.py`: streaming the files, binning spikes, selectivity indices under the claims file's readings,
  and the link to the preprint's per-unit tables. Other notebooks on this dandiset can import it.
