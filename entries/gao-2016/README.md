# Gao et al. (2016) from OpenNeuro ds000213

Tests the findings of [Gao et al. (2016)](https://doi.org/10.1371/journal.pone.0164450) on
[OPENNEURO:ds000213](https://openneuro.org/datasets/ds000213/versions/00002), snapshot 00002, which
holds one functional run and a T1 image of 13 overweight and 13 average weight women.

| Claims | Outcome |
|---|---|
| Whole-brain maps (five claims) | Blocked: metadata insufficient |
| ROI group effect, interactions, simple effects and trend (ten claims) | Blocked: metadata insufficient |
| Table 1, group characteristics (five claims) | Blocked: data missing |
| Ratings of the pictures | Blocked: data missing |
| Mediation and correlations with body dissatisfaction (four claims) | Blocked: data missing |

The events file does not describe the images. All 26 participants share a visual time course that
follows blocks of about 15 s every 20 s. The events file and the paper describe 18 blocks of 14 s,
30 s apart. The conditions of the blocks in the images are not recorded, so fat, thin and control
cannot be compared. This is a statement about the deposited files, not about the paper's findings.

Checks made: counts of participants, volumes, voxel size and repetition time against the paper;
that no recording is deposited twice; that every participant's images reach the template; the
schedule in the images against the events file, in raw and in preprocessed data; head motion.

- `reproduce_gao_2016.ipynb`: the checks, the full analysis with the events as given under every
  reading of the open details, and an exploratory contrast of strong and weak blocks. It takes about
  ten minutes.
- `bodyimage.py`: streaming, preprocessing (realignment, registration, smoothing), first-level
  models, group maps, ROI statistics and the claims' criteria. Other notebooks on this dataset can
  import it.

The attempt record is [`attempts/gao-2016-01.yaml`](../../attempts/gao-2016-01.yaml).
