# Jernigan, Freiwald & Sheehan (2026) from dandiset 000578

Tests the findings of [Jernigan et al. (2026)](https://doi.org/10.1016/j.cell.2026.10.052) on
[DANDI:000578](https://dandiarchive.org/dandiset/000578/0.261027.1550), version 0.261027.1550, which holds
silicon probe recordings from 31 *Polistes fuscatus* wasps shown four stimulus sets.

The files hold the spike times of every sorted cluster, with ids that are not the paper's cluster numbers, and
no flag for the visually responsive units and no unit position. The units of stimulus sets 1 and 2 are linked to
the preprint's per-unit tables (doi:10.1101/2024.04.11.589095, kept in `inputs/`) by their selectivity indices,
which agree for more than 99% of the matched units; 30 of the paper's 35 set 1 wasp cells are found. Claims on
stimulus sets 3 and 4 are blocked, as their wasp cells cannot be identified.

| Claim | Outcome |
|---|---|
| Units link to the preprint's tables, and front wasp SI agrees | Reproduced |
| Unit and wasp counts per stimulus set | Blocked: metadata insufficient |
| Three example units fire selectively to front wasp images | Reproduced |
| SI counts over all 1616 units (1212 positive, 103 selective, 3 overlapping) | Blocked: metadata insufficient |
| Other categories' SI centred near 0 | Reproduced |
| Unit 270 responds weakly to faces without a body (t = 14.03 against 14.08) | Reproduced |
| Body context across units with SI above 0.2 | Partially reproduced |
| 47 set 1 selective units, 35 in the lateral protocerebrum, 11 in the mushroom bodies | Partially reproduced |
| 77 wasp cells over four sets, and the five fig3c co-selectivity counts | Blocked: metadata insufficient |
| More wasp cells toward the shank tip | Not reproduced |
| Front wasp and silhouette SI correlate; scramble SI does not among wasp cells | Reproduced |
| Scramble co-selective wasp cells are all silhouette selective | Reproduced |
| Strongest single trial to a colored wasp in 30 of 35 cells | Not reproduced |
| Unit 330 varies most to front wasps (Bartlett tests) | Not reproduced |
| Front wasp CV above silhouette CV | Partially reproduced |
| 24% of units front silhouette selective, across neuropils | Partially reproduced |
| Scramble selectivity in the lateral protocerebrum like front wasp selectivity | Not reproduced |
| No relation between scramble and front wasp rates by body | Reproduced |
| Scramble SI falls below front wasp and silhouette SI over time | Reproduced |
| Set 4 U-shape across scramble levels | Blocked: metadata insufficient |
| Face variation exceeds body variation (CV, F-tests, subsampling, SI above 0 units) | Not reproduced (four claims) |
| Population differs among faces, no single cell does | Reproduced |
| Ranked face preferences differ between cells | Reproduced |
| Neural and face pattern spaces need 9 to 10 PCs | Reproduced, on a stated assumption |
| Neural and face pattern distances correlate (Mantel), in single wasps and with relaxed cutoffs | Not reproduced, on a stated assumption (three claims) |
| No correlation with scramble responses or in the mushroom bodies | Reproduced, on a stated assumption (two claims) |
| Set 3 and set 4 face feature claims | Blocked: metadata insufficient (five claims) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The face against body claims rest on the preprint's Table S2, whose face CVs the dandiset reproduces exactly
and whose body CVs match those of body labels permuted within face; with the dandiset's body labels, which
track the bodies' silhouette responses, the body CV is the larger in 19 of 30 cells. The Mantel claims rest on
a stand-in for the paper's patternize face pattern space, which is not available.

Checks made in the notebook: files and wasps per stimulus set against the paper; trial counts, onset spacing
and image duration against the Methods; the response at the true onsets against onsets shifted by 0.9 s, and
the front wasp against control contrast under both, per session; the face and body labels against the images'
silhouette responses.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/jernigan-2026-01.yaml`](../../attempts/jernigan-2026-01.yaml).

- `reproduce_jernigan_2026.ipynb`: the analysis. It takes about eight minutes, most of it streaming the files.
- `wasp.py`: loading the files, the selectivity index, the match of the preprint's units to the dandiset's, and
  the measures of the Methods. Other notebooks on this dandiset can import it.
- `inputs/`: the preprint's supplementary tables media-1, media-2, media-4 and media-5, checked by hash.
