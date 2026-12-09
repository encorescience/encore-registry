# Dard et al. (2022) from dandiset 000219

Tests the findings of [Dard et al. (2022)](https://doi.org/10.7554/elife.78116) that can be tested on
[DANDI:000219](https://dandiarchive.org/dandiset/000219/0.260826.1155), which holds the 62 two-photon
calcium imaging sessions of CA1 in 35 mouse pups aged P5 to P12, with the DeepCINAC activity rasters,
cell types and movement annotations. The electrophysiology, histology and tracing of the paper are not
in it.

| Claim | Outcome |
|---|---|
| The dandiset holds the 62 sessions and 33,412 cells of Supplementary file 1 | Reproduced |
| Fraction of transients in SCEs falls linearly with age (Figure 1B) | Partially reproduced |
| Transient frequency has a minimum near P10 (Figure 1C) | Reproduced |
| Cell count per field does not depend on age | Reproduced |
| Activity is stable over the recording | Partially reproduced |
| P5-6 pups spend 74% of the time in active sleep | Reproduced |
| Movement-triggered activity switches from increase to decrease at P9 (Figure 2A) | Partially reproduced (assumption) |
| The same switch in DF/F | Not reproduced (assumption) |
| Twitches and complex movements do not differ | Not reproduced (assumption) |
| REM and wake movements both activate CA1 in a P5 pup | Reproduced |
| Post-movement activity drops at P10 (Figure 2B) | Partially reproduced |
| Inhibiting movements rise along a sigmoid (Figure 2C) | Partially reproduced |
| Immobility-associated cells rise along a sigmoid (Figure 2D) | Partially reproduced |
| Pyramidal cells and interneurons both activated at P5-8 (Figure 3A) | Reproduced |
| Pyramidal cells inhibited, interneurons activated at P10-12 (Figure 3B) | Reproduced |
| Labelled and inferred interneurons both activated | Reproduced |
| GABAergic axons activated after movement at P9-10 (Figure 4D) | Reproduced |
| E-I cross-correlogram drops at positive lags at P9-12 (Figure 5C) | Partially reproduced |
| Movement durations are log-normal | Reproduced |
| Ipsilateral and contralateral limb movements | Blocked: metadata insufficient |
| Electrophysiology, histology, tracing, axon images before P9 (seven claims) | Blocked: data missing |
| Rate and LIF models (two claims) | Blocked: too large (the rate model half holds) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made of the data against its description: the sessions, subjects, ages and cell counts against
Supplementary file 1; frame rates and frame counts; the raster values; the cell-type classes; the
movement labels; and the shared clock of the rasters and the movement epochs (activity after movement
onsets against onsets shifted by 30 s). The attempt record, with the reasons and the differences from
the paper's method, is [`attempts/dard-2022-01.yaml`](../../attempts/dard-2022-01.yaml).

- `reproduce_dard_2022.ipynb`: the analysis. It takes about 25 minutes, most of it streaming the files
  and the DF/F surrogates.
- `dard.py`: loading the files, the session tables of the supplementary files, and the measures (SCEs,
  PMTHs, post-movement activity, immobility cells, sigmoid fits, cross-correlogram). Other notebooks
  on this dandiset can import it.
