# Aydin, Verdier, Chaigneau & Charpak (2022) from ZENODO:5804933

Tests the findings of [Aydin et al. (2022)](https://doi.org/10.1073/pnas.2200205119) on
[ZENODO:5804933](https://zenodo.org/records/5804933), the calcium, red blood cell velocity and flow, and pO2 traces of
anesthetized and awake mice smelling ethyl tiglate. The question is whether capillary oxygen in the olfactory bulb dips
before blood flow brings more of it.

| Claim | Outcome |
|---|---|
| At 0.02% odor only the most sensitive glomerulus responds | Not reproduced |
| Calcium, velocity and pO2 responses grow with concentration | Partially reproduced |
| Point and line scans give the same calcium trace (R2 0.97) | Reproduced |
| No obvious dip in the summed pO2 traces | Not reproduced |
| Mean initial dip of 0.26 SD over 14 mice | Reproduced |
| 7 of 14 mice have a dip | Reproduced |
| Flow starts about 1 s before pO2 | Reproduced |
| A dip is seen when flow is delayed (1.2 to 1.6 s) | Partially reproduced |
| The dip is also in pO2 Inter RBC | Partially reproduced |
| The dip does not depend on resting pO2 | Reproduced |
| No dip in 22 nonspecific glomeruli | Reproduced |
| Resting pO2 falls without oxygen supplementation | Reproduced |
| pO2 Inter RBC falls by about half | Reproduced |
| Hemoglobin saturation 73% with and 42% without supplementation | Reproduced |
| Resting velocity and flow rise without supplementation | Reproduced |
| Odor responses of velocity, flow and pO2 are reduced | Partially reproduced |
| Calcium responses do not change | Reproduced |
| Onsets of velocity and flow do not change | Reproduced |
| Vascular responses are slower without supplementation | Partially reproduced |
| The dip is slightly larger without supplementation (0.47 against 0.34 SD) | Reproduced |
| The pO2 response peaks at 2.5 SD | Reproduced |
| Awake mice, no dip in capillaries | Reproduced |
| Awake mice, no dip in tissue | Reproduced |
| Awake mice, tissue pO2 increases | Partially reproduced |
| The capillary lesion leaves the calcium response unchanged | Not reproduced |
| Tissue pO2 rises later than capillary pO2 | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

The paper gives no threshold or measure for some statements, and nine outcomes rest on an assumption. The calcium
response after the lesion fails its criterion, but none of 10,000 random shuffles of the recordings
before and after the lesion passed it either, so this is no evidence that the lesion changed the response. The attempt record,
with the reasons, the differences from the paper's method and the problems found in the dataset, is
[`attempts/aydin-2022-01.yaml`](../../attempts/aydin-2022-01.yaml).

Checks that passed: the numbers of mice (14, 4 and 6) and of glomeruli (22, 16 and 9) match the paper; the stored averages equal the mean
of the acquisitions; calcium first rises at 10.05 to 10.15 s in all but two conditions, as the alignment requires; and the stored
hemoglobin saturations follow the curve of the paper's ref. 38.

- `reproduce_aydin_2022.ipynb`: the analysis. It took 106 s in one run and 315 s in another, as much of
  the time goes to reading the files from Zenodo.
- `initial_dip.py`: reading files inside the zip, the lists of sessions, the bootstrap test, the onset fits and the exact signed
  rank test.
