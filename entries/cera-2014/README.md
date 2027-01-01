# Cera, Tartaro & Sensi (2014) from OpenNeuro ds000133

Tests the findings of [Cera et al. (2014)](https://doi.org/10.1371/journal.pone.0107145) on
[OpenNeuro ds000133](https://openneuro.org/datasets/ds000133/versions/00001), resting-state fMRI of 26 men
before and after modafinil (13) or placebo (13).

| Claim | Outcome |
|---|---|
| No group difference before treatment | Reproduced |
| Regions connected with the anterior insula seeds at T0 | Not reproduced |
| Regions connected with the posterior insula seeds at T0 | Not reproduced |
| Anterior and posterior seeds have distinct patterns | Partially reproduced |
| Anterior seeds' maps are similar at T1 | Reproduced |
| Anterior seeds are also connected with STG and dlPFC at T1 | Partially reproduced |
| Regions connected with the posterior insula seeds at T1 | Not reproduced |
| No drug effect for the other three seeds | Reproduced |
| Modafinil increases the connectivity of the right posterior insula | Not reproduced |
| The regions and clusters of that increase (six claims) | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Two points bear on how to read these outcomes.

- The drug effect rests on the order in which the slices were read, which the files do not give. With
  the order assumed here no voxel passes the paper's threshold. With the opposite order one voxel does, in
  two of four readings.
- The regions connected with each seed are in the data. At FDR q < 0.05 nearly all are found. At the
  paper's Bonferroni threshold the maps are far smaller than the published ones.

The data were checked for the counts of subjects, sessions and runs, duplicated runs, checksums, TR,
steady signal, head motion, EPI coverage, and whether each subject's two T1w images are of the same
person. These checks passed. The problems found are in the attempt record,
[`attempts/cera-2014-01.yaml`](../../attempts/cera-2014-01.yaml).

- `reproduce_cera_2014.ipynb`: the analysis. It takes about 30 minutes on four CPUs, most of it
  preprocessing, and about 1.6 GB of memory per process.
- `insula_fc.py`: reading the files, preprocessing, seed maps, group tests and atlas regions. Other
  notebooks on this dataset can import it.
