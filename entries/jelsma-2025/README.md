# Jelsma et al. (2025) from OpenNeuro ds005448

Tests the findings of [Jelsma et al. (2025)](https://doi.org/10.1016/j.ynirp.2025.100274),
"Structural and effective brain connectivity in focal epilepsy", on
[OPENNEURO:ds005448](https://openneuro.org/datasets/ds005448/versions/1.0.0), snapshot 1.0.0: the
intracranial EEG of 13 people with epilepsy during single pulse electrical stimulation, and the
structural and effective networks the authors made.

| Claim | Outcome |
|---|---|
| Structural networks are less dense than effective ones (0.20 and 0.23) | Reproduced |
| Median Jaccard index 0.25 (0.20 to 0.29) | Reproduced |
| Index above chance in all 13 patients | Reproduced |
| More effective-only connections in all eight sEEG patients | Reproduced |
| The balance differs between ECoG patients | Reproduced |
| Example patients 5 and 4 (index 0.36 and 0.21) | Reproduced |
| Structural and effective degree correlate in 9 of 13 patients | Reproduced |
| Betweenness correlates in four patients, three after correction | Reproduced |
| Intraclass correlation 0.37 | Reproduced |
| Effective degree predicts structural degree (0.13) | Reproduced |
| Node proximity predicts structural degree (-0.13) | Reproduced |
| Marginal and conditional R2 (0.04 and 0.42) | Reproduced, on an assumed definition |
| Seizure onset zone and area volume are not predictors | Reproduced |
| Final model in the eleven patients with a delineated onset zone | Reproduced |
| Node proximity and structural degree, 10 of 13 negative | Reproduced |
| Node proximity and effective degree, 12 of 13 negative | Reproduced |
| Most contact areas are 48 to 64 mm3 | Reproduced |
| Area volume and structural degree, 11 of 13 uncorrelated | Reproduced |
| Median 18% of nodes in the seizure onset zone | Reproduced |
| Onset zone nodes often have a low node proximity | Reproduced |

The claims are tested on the authors' deposited networks. The structural ones cannot be rebuilt, as
the diffusion and anatomical images are not in the dataset, so these outcomes speak for the analysis
from the networks on.

Checks made: electrode and onset zone counts against the paper's Table 1; the inclusion rule and
coordinates against the electrode and channel tables; the effective networks against the deposited
evoked responses (no difference); the amplitudes of those responses against the raw recordings, one
stimulated pair in each of the 18 runs; the node order of the structural networks against the
distances between electrodes; the multilevel model against the authors' deposited t-values; and
duplicated recordings (none).

The attempt record, with the differences from the paper's method and the problems found, is
[`attempts/jelsma-2025-01.yaml`](../../attempts/jelsma-2025-01.yaml).

- `reproduce_jelsma_2025.ipynb`: the analysis. It takes about two minutes.
- `streef.py`: loading of the snapshot's files, networks and recordings, the network measures, the
  Jaccard test and the random-intercept model. Other notebooks on this dataset can import it.
