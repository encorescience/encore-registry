# Mantas, Contestabile, Skara et al. (2024) from dandiset 001828

Tests the findings of [Mantas et al. (2024)](https://doi.org/10.1101/2024.12.22.629963) that can
be tested on [DANDI:001828](https://dandiarchive.org/dandiset/001828/0.261203.1528), which holds
photometry, pose, open field kinematics and reaching events of 181 mice.

| Claim | Outcome |
|---|---|
| Evoked dopamine release in dCP, lower in cCP | Reproduced, on an assumption |
| Anxa1+ and DAT+ axons peak at the water touch, then fall | Not reproduced |
| Dopamine in dCP follows the axons; in cCP it follows reward | Partially reproduced |
| AUC changes from baseline, only dLight-cCP second window significant | Partially reproduced |
| Anxa1+ axon activity and dCP dopamine rise with speed | Partially reproduced |
| cCP dopamine falls with speed | Reproduced |
| Anxa1-TeTx mice move slower, with more immobility | Reproduced |
| Anxa1-TeTx locomotion is like the early PD models | Reproduced |
| Small speed deficit on maze day 4, no change in immobility | Partially reproduced, on an assumption |
| Controls learn the rewarded arm, Anxa1-TeTx mice do not | Partially reproduced |
| Controls gain efficiency, Anxa1-TeTx mice do not | Reproduced, on an assumption |
| Reaching improves in controls, not in silenced mice | Partially reproduced |
| Anxa1 is down in both mitochondrial PD models (RNA-seq) | Blocked: other (no cMfn2KO data public; the MitoPark half agrees) |
| Histology, cell counts, tracing and RT-qPCR (twelve claims) | Blocked: data missing |
| Nosepoke tasks (three claims) | Blocked: data missing |
| Open field motifs (ten claims) | Blocked: data missing (the files hold labels of 42 clusters, neither the paper's 37 motifs nor the 47 it merged) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

Two outcomes rest on an assumption about a detail the paper leaves open that decides them (evoked
release and maze efficiency), and the maze speed outcome on the choice of tracked point. The
preference for the rewarded arm fails its criterion on one part, by the claims file's definition of
a transition. Another definition, whose counts agree within one with every mouse's rewarded
transitions in Figure S6A, meets every part, and a reader is asked about it
(`questions/mantas-2024.yaml`). The
attempt record, with the reasons, the differences from the paper's method and the problems found
in the dataset, is [`attempts/mantas-2024-02.yaml`](../../attempts/mantas-2024-02.yaml).

- `reproduce_mantas_2024.ipynb`: the analysis. It took from 1.5 to 3 minutes in our runs; in the
  last one the RNA-seq fits took more than half of it.
- `anxa1.py`: loading and reducing the files, the ANOVAs, and the photometry, maze and reaching
  measures. Other notebooks on this dandiset can import it.
