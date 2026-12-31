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

The events file does not describe the images. The participants share a visual time course (weakly in
two of the 26) that follows blocks of about 15 s every 20 s, one weak response in every three, as in a
design of 27 blocks. The paper describes 18 blocks of 14 s that start every 30 s, and the events file
has 18 such blocks with one step of 40 s. The conditions of the blocks in the images are not recorded,
so fat, thin and control cannot be compared. This is a statement about the deposited files, not about the paper's findings.

Checks made: counts of participants, volumes, voxel size and repetition time against the paper;
that no recording is deposited twice; that every participant's images reach the template, also at the
height of the amygdala and fusiform gyrus; that a displaced image registers to the same
place, and that one participant processed twice in a run gives the same numbers; the schedule in the images against the events file, in raw and in preprocessed data, against noise and in
each participant; head motion.

- `reproduce_gao_2016.ipynb`: the checks, the full analysis with the events as given under every
  reading of the open details, and an exploratory contrast of strong and weak blocks under the same
  readings, with and without the five participants who moved most. What the criteria give in these two
  sections is not an outcome, since the labels do not fit the images or were inferred from them. It
  took 12 to 13 minutes in the runs of `tools/entry.py`, most of it the preprocessing, whose time the
  notebook prints.
- `bodyimage.py`: streaming, preprocessing (realignment, registration, smoothing), first-level
  models, group maps, ROI statistics and the claims' criteria. Other notebooks on this dataset can
  import it.

The attempt record is [`attempts/gao-2016-01.yaml`](../../attempts/gao-2016-01.yaml).
