# Jelsma et al. (2025) from OpenNeuro ds005448

Tests the findings of [Jelsma et al. (2025)](https://doi.org/10.1016/j.ynirp.2025.100274),
"Structural and effective brain connectivity in focal epilepsy", on
[OPENNEURO:ds005448](https://openneuro.org/datasets/ds005448/versions/1.0.0), snapshot 1.0.0: the
intracranial EEG of 13 people with epilepsy during single pulse electrical stimulation, and the
structural and effective networks the authors made.

| Claim | Outcome |
|---|---|
| Structural networks are less dense than effective ones (0.20 and 0.23) | Reproduced, with medians only |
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
| Median 18% of nodes in the seizure onset zone | Reproduced, counting the two undetermined patients as none |
| Onset zone nodes often have a low node proximity | Reproduced |

The claims are tested on the authors' deposited networks. The structural ones cannot be rebuilt, as
the diffusion and anatomical images are not in the dataset. "Reproduced" therefore means that the
paper's statistics follow from the authors' networks, not that the tractography was repeated.

The effective networks hold the evoked responses a rater kept in a visual check that the Methods do
not mention. Nine claims depend on that check. On all the responses the detector finds, they are not
met in full:

- the median density of the effective networks is 0.363 and the median Jaccard index 0.208, both
  outside tolerance;
- example patient 5 no longer has the more balanced ratio of the two;
- the degrees correlate in 6 of 13 patients, betweenness in two after correction, and node proximity
  with the effective degree in all 13;
- the effective degree no longer predicts the structural degree (0.050, p = 0.19), nor in the eleven
  patients (0.067, p = 0.19), and the marginal R2 is 0.034, just outside its tolerance.

Checks made: electrode and onset zone counts against the paper's Table 1; the inclusion rule and
coordinates against the electrode and channel tables; the effective networks against the deposited
evoked responses (no difference); the authors' detector run again on every stimulated pair of the raw
recordings (all 8733 responses come back, two of them one sample away); the node order of the
structural networks against the distances between electrodes and the correlations printed in Figure
S1; the multilevel model against the authors' deposited t-values; and
duplicated recordings (none).

The attempt record, with the differences from the paper's method and the problems found, is
[`attempts/jelsma-2025-01.yaml`](../../attempts/jelsma-2025-01.yaml).

- `reproduce_jelsma_2025.ipynb`: the analysis. It takes about eight minutes, most of it
  reading the recordings for the detector.
- `streef.py`: loading of the snapshot's files, networks and recordings, the network measures, the
  Jaccard test, the detector of evoked responses and the random-intercept model. Other notebooks on this dataset can import it.
