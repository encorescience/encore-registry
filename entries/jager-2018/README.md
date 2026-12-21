# Jager, Libenšek & Geršak (2018) on PhysioNet tpehgt

Tests the findings of [Jager et al. (2018)](https://doi.org/10.1371/journal.pone.0202125) on
[PhysioNet tpehgt 1.0.0](https://physionet.org/content/tpehgt/1.0.0/), the Term-Preterm EHG
DataSet with Tocogram: 13 preterm and 13 term uterine records of pregnant women and 5 records of
non-pregnant women, each with three EHG signals and a tocogram, and 253 annotated contraction and
dummy intervals. The paper's four findings on the Term-Preterm EHG Database
([PhysioNet tpehgdb 1.0.1](https://physionet.org/content/tpehgdb/1.0.1/)) are tested in a second
notebook.

| Claim | Outcome |
|---|---|
| Counts of records and intervals, weeks, interval lengths | Partially reproduced |
| Split into labor and nonlabor groups (35, 12, 41, 12) | Reproduced |
| Maternal heart activity in two example spectrograms | Reproduced |
| B1 peak of term nonlabor contractions from 1.2 to 1.5 Hz | Not reproduced |
| B2 and B3 peaks are harmonics of the B1 peak | Reproduced |
| Table 1 medians of PA in B1, contraction intervals | Not reproduced |
| Table 1 medians of PA in B1, dummy intervals | Not reproduced |
| Term to preterm ratios highest in TOCO, then S2 | Not reproduced |
| PA in B1 higher for dummy than contraction intervals in EHG | Partially reproduced |
| PA in B1 strongest in S1 for dummy intervals | Reproduced |
| PA in B1 higher for term than preterm (t-test) | Partially reproduced (seed sensitive) |
| PA in B1 drops for term labor | Reproduced |
| Non-pregnant PA in B1 like preterm | Partially reproduced |
| Dummy intervals more separable than contraction intervals | Partially reproduced |
| Sample entropy in B1 of TOCO (Fig 16) | Not reproduced (assumption) |
| PA features rank highest (Table 2) | Reproduced |
| QDA on PA in B1 (Table 3) | Not reproduced |
| S2 sample entropy in B2 most selected (Table 4) | Not reproduced (assumption, seed sensitive) |
| Preterm against term classification (Table 5A, 5B) | Reproduced (assumption, seed sensitive) |
| Labor against nonlabor classification (Table 5C, 5D) | Reproduced (assumption) |
| One TOCO sample entropy separates non-pregnant records (Table 6) | Not reproduced |
| Non-pregnant against pregnant classification near 100% (Table 7) | Reproduced (assumption) |
| TPEHG DB: PA features rank highest | Reproduced (assumption) |
| TPEHG DB: sample entropies most selected | Not reproduced |
| TPEHG DB: classification of Table 10 | Reproduced |
| TPEHG DB: better than other published methods | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper gives the sample entropy tolerance as r = 0.15 without saying what it is relative to.
Taken in the units the values are stored in, it reproduces the paper's separation of
non-pregnant from pregnant records; taken as 0.15 times the standard deviation, it does not. The
outcomes marked "assumption" rest on the first reading. Under it much of the separation comes
from the 16-fold difference in stored gain between the non-pregnant and the pregnant records: with
one tolerance in mV for every record the paper's Table 6 subsets give CA 54.59% to 86.26% in place
of 98.90% to 100%, though a selection rerun still reaches 95.28% to 99.81%. This is a question for
the paper's authors.
Under the first reading the sample entropy is undefined for many non-pregnant intervals and 21
TPEHG DB records; these values are set to the largest finite value of the feature, a second
assumption, and the other treatments are shown. The attempt record, with the reasons and the differences from
the paper's method, is [`attempts/jager-2018-01.yaml`](../../attempts/jager-2018-01.yaml).

Checks made on the data: every file against SHA256SUMS.txt; counts of records, intervals and
weeks against the paper; units, gains and ranges of every channel; the depositors' filtered
channels against a zero-phase Butterworth band-pass of order 4 and 2; the clock of the
annotations, from the TOCO contrast between contraction and dummy intervals with the annotations
shifted in time; and recordings deposited twice. The data problems found are that the interval
positions of the five non-pregnant records are copied from five term records, and that the mean
length of the non-pregnant dummy intervals is 102 s, not 92 s.

- `reproduce_jager_2018.ipynb`: the claims on tpehgt. It takes about 32 minutes, most of it the
  200-run feature selection of Tables 4 and 6 under two to four readings and five seeds.
- `reproduce_jager_2018_tpehgdb.ipynb`: the claims on the TPEHG DB, about 31 minutes, most of it
  reading the 300 records and computing their sample entropies under both readings.
- `tpehgt.py`: reading both databases, the filters and features, the Bhattacharyya criterion,
  SMOTE and ADASYN, QDA with repeated cross-validation, and the feature selection.
