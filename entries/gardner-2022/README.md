# Gardner et al. (2022) from EBRAINS:R5FR-EDG

Tests the findings of [Gardner et al. (2022)](https://doi.org/10.1038/s41586-021-04268-7),
"Toroidal topology of population activity in grid cells", on
[EBRAINS:R5FR-EDG](https://doi.org/10.25493/R5FR-EDG) version v1, a deposit of Neuropixels
recordings from 19 rats made for a later paper of the same lab, which EBRAINS also lists as
documented by this one. Its recordings 25691_1, 25843_1, 25843_2 and 25953_5 are the paper's rats
Q, R (days 1 and 2) and S: the link claim shows this against the paper's own deposit on figshare
(article 16764508, version 6), whose session times and spike trains match them.

| Claim | Outcome |
|---|---|
| The paper's rats and modules can be found in the dataset (link) | Reproduced (assumed) |
| 7,671 units, six modules, 140 to 544 grid cells per session | Not reproduced |
| Grid scores higher in the masked open field than on the wagon wheel | Not reproduced |
| Six principal components, with a drop at the seventh | Partially reproduced |
| UMAP view of R2 is a torus | Not reproduced |
| Toroidal barcodes in the open field, six modules | Partially reproduced |
| Toroidal barcodes on the wagon wheel | Partially reproduced |
| Decoded axes at 60 degrees; R2 rhombus 0.67 and 0.72 m | Partially reproduced |
| Rhombus consistent across conditions | Not reproduced |
| Toroidal information above spatial information (five and four modules) | Not reproduced |
| Toroidal field centres preserved between OF and WW (31.5 degrees) | Not reproduced (assumed) |
| Toroidal rate maps correlated between OF and WW (r 0.79) | Not reproduced (assumed) |
| Common parametrization: 16.0 degrees, r 0.95 | Not reproduced |
| Toroidal barcodes in REM (five modules) and SWS (four) | Not reproduced |
| Toroidal tuning preserved between wake and sleep | Not reproduced (assumed) |
| R1's bursty cells alone give a torus in SWS | Not reproduced |
| Three classes of grid cells from autocorrelograms | Not reproduced |
| Class T holds 80% of conjunctive and 11% of pure cells | Not reproduced |
| Spike width differs between classes | Partially reproduced |
| SWS correlations within classes | Partially reproduced |
| GLM deviance higher for the torus than for space (five modules) | Not reproduced (Q2 fails in WW, probably from its degenerate OF parametrization) |
| Single toroidal fields, sleep tuning, class analyses in sleep, minimum cell number, simulated tori (seven claims) | Blocked: not run (fig3b and ed8e for time, ed4f, ed8d, ed8fg, ed4e and ed7 not run in any author run) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/gardner-2022-01.yaml`](../../attempts/gardner-2022-01.yaml). The main differences: the
dataset keeps tracking and spikes only at speeds above 5 cm/s (the paper uses 2.5 cm/s); its grid
modules are its own clusters (seven, the paper six); rat S's wagon-wheel sessions are not in it;
the persistence shuffles were run 25 times per module and condition (five under each of five
seeds, two of them to dimension 2) in place of 1,000 times, for time, five times for fig4c and
the variants, and 75 times (10 to dimension 2) for the three sleep calls near a threshold; and the separate toroidal
parametrizations are aligned by the Methods' cosine fits, which fail where a parametrization's
two axes run in one direction (Q2 in the open field, R2 in SWS, Q1 and Q2 in REM; in each, another
pair of the three longest H1 bars gives a hexagonal rhombus). The dataset units matched to the paper's own
cells are run as a variant of the module cell sets.

Checks made of the data against its description: the speed filter (minimum speed 5.0 cm/s in every
session, and every spike within 5 ms of a kept sample); positions in metres spanning the 1.5 m box;
the sleep files' spikes all inside their SWS and REM epochs, and their units those of the OF file
of the same recording; in rat Q, the paper's cells that share one dataset unit (their spikes and the unit's refractory violations); every session time against the paper's deposit, and the file list for rat
S's wagon-wheel sessions; the dataset's sleep-state parameters (printed) against the Methods.

- `reproduce_gardner_2022.ipynb`: data checks, the link claim, unit and module counts, grid scores,
  principal components, the UMAP view and the cell classes (about 10 minutes).
- `reproduce_gardner_2022_barcodes_awake.ipynb`: persistent cohomology in the open field and on
  the wagon wheel (about 42 minutes, four processes).
- `reproduce_gardner_2022_barcodes_sleep.ipynb`: persistent cohomology in REM and SWS, and by
  cell class in R1 (about 42 minutes, four processes).
- `reproduce_gardner_2022_decoding.ipynb`: cohomological decoding, the rhombus, information, GLM
  deviance and the preservation of toroidal tuning (about 28 minutes).
- `reproduce_gardner_2022_barcodes_sleep_more.ipynb`: more shuffles for the three sleep barcodes
  near a threshold (S1 in REM and SWS, R1 in SWS; about 25 minutes, four processes).
- `gardner.py`: streaming and decoding the MATLAB files (MATLAB string objects need mat-io), rate
  maps, grid scores, the persistence pipeline of the Methods, cohomological decoding and toroidal
  maps. Other notebooks on this dataset can import it.
