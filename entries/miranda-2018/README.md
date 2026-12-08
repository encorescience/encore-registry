# Miranda, Daneault, Vergara-Diaz et al. (2018) from PhysioNet culm

Tests the findings of [Miranda et al. (2018)](https://doi.org/10.1038/s41598-018-29470-y) on
[PhysioNet culm 1.0.0](https://physionet.org/content/culm/1.0.0/), the marker trajectories of ten
subjects drawing ellipses and pure frequency figures, writing "Boston" and "Harvard", reaching for
a can, moving at random and sliding a pen along a ruler with and without targets. Each axis'
velocity is cut into movement elements at its zero crossings, and the elements are compared with
the minimum-jerk profile (Equation 5), their mean velocity with their displacement (Equation 6),
and the constant K (Equation 4).

| Claim | Outcome |
|---|---|
| One-third power law in ellipse drawing (Figure 1B) | Not reproduced |
| Two x elements per ellipse repetition (Figure 1C) | Reproduced |
| Ellipse group values | Partially reproduced (K too large) |
| Pure frequency shape correlations | Reproduced (assumed per-subject mean) |
| Pure frequency scaling | Partially reproduced |
| Handwriting shape correlations | Partially reproduced |
| Handwriting scaling | Partially reproduced |
| 3D shape correlations | Reproduced (assumed per-subject mean) |
| 3D scaling | Partially reproduced |
| 1D movements with targets | Partially reproduced |
| 1D movements without targets | Partially reproduced |
| Friedman test across tasks (Figure 6A) | Partially reproduced (assumed main reading) |
| Conover post-hoc tests (Table S1) | Reproduced (assumed main reading) |
| Range of exponents and correlations (Figure 6B, C) | Reproduced |
| One-sample t-tests of the exponent (Table S4) | Reproduced |
| K across tasks and subjects (Table 1, Table S5) | Partially reproduced |
| x against y profiles (Table S2) | Partially reproduced |
| x, y and z profiles (Table S3) | Reproduced |
| Noise simulation (Figures S1 to S3, simulated data, counted apart) | Partially reproduced (assumed details) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper's code is not public. Where the paper leaves a method open (filter design, the rule for
the minimum velocity, how element correlations are summarized per subject, the units of K, the
paired units of Table S2), every reading the claims file names is run, and outcomes that differ
between readings rest on the main reading, marked as assumed in the record. The attempt record,
with the reasons and the differences from the paper's method, is
[`attempts/miranda-2018-01.yaml`](../../attempts/miranda-2018-01.yaml).

Checks made on the data: file counts per subject and task against the paper's design, the
columns, the 120 Hz time step, units and extents of every task, the order of the ellipse sizes,
task durations, the axes, and the position scale against the ruler's 2.5 cm marks. Problems found: the files' X and Y are the paper's y and x; S07's
cursive "boston" trials are named as capitals; S010 lacks one Spiral size; one file ends with a
row of zeros; the ellipses are 1.3 to 1.4 times the stated sizes, although the 1D task's displacements confirm
the position scale against the ruler's 2.5 cm marks; the marker in each file and
the subjects' identities against the paper's Table S5 are not documented.

- `reproduce_miranda_2018.ipynb`: the analysis. It takes about eight minutes: two to read the 431
  files, six for the noise simulation and its sweep of the open details.
- `culm.py`: loading with checksums, the task names, the paper's axes, and the movement element
  pipeline with the Methods' thresholds. Other notebooks on this dataset can import it.
