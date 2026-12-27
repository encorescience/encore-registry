# Novak, Pimentel Maldonado & Novak (2019) from PhysioNet inipdmsa 1.0

Tests the findings of [Novak et al. (2019)](https://doi.org/10.1371/journal.pone.0214364), a
four week placebo-controlled pilot of intranasal insulin in Parkinson disease and MSA, on
[PhysioNet inipdmsa 1.0](https://physionet.org/content/inipdmsa/1.0/), which holds per-subject
tables of the trial's 16 consented participants, 14 of them analysed.

| Claim | Outcome |
|---|---|
| Participant flow (9 INI, 6 placebo randomized, 14 analysed) | Reproduced |
| Medications of the participants | Blocked: data missing |
| Table 1 demographics | Not reproduced (placebo disease duration 5.17 against 4.6 years; 13 of 14 values match) |
| Groups similar in demographics | Reproduced |
| Groups similar at baseline in MoCA, HY, BDI and FAS | Not reproduced (baseline FAS differs, p 0.021 to 0.041) |
| FAS total better after INI than placebo (p = 0.02) | Reproduced, assuming the group effect over both visits (the group by time test gives p = 0.27) |
| FAS change of +5.6% and -6.5% | Reproduced |
| S words differ between groups, F and A words do not | Reproduced, with the same assumption |
| FAS unchanged within each group | Reproduced |
| FAS effect size 1.33 | Reproduced |
| FAS within the normal range | Reproduced |
| HY decreased in the INI group | Reproduced |
| HY unchanged in the placebo group | Reproduced |
| HY not different between groups | Reproduced |
| UPDRS III decreased in the INI group | Reproduced |
| UPDRS III unchanged in the placebo group | Reproduced |
| UPDRS I declining trend in the INI group | Reproduced |
| Bradykinesia declining trend in the INI group | Reproduced |
| UPDRS I, II and bradykinesia not different between groups | Reproduced |
| MoCA and BDI not different between groups | Reproduced |
| Gait unchanged | Reproduced |
| Vital signs unchanged | Blocked: data missing (no post-treatment heart rate or blood pressure); the glucose part holds |
| The MSA case's scores | Reproduced, assuming the second pre-treatment block is the baseline |
| No hypoglycemia or study-related adverse events | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made of the data against its description: the file checksums; the counts of subjects by
group, exclusion and disease; the ranges of every variable used; the agreement of the two tables
on group, age, sex, ethnicity, disease and disease duration; duplicate subjects (none); BMI against
weight and height; which pre-treatment block gives the paper's baseline; and the walk distance
behind gait speed and stride. The dataset holds no time series, so no clock was compared.

What was found: no post-treatment heart rate, blood pressure or weight, no medications, levodopa
equivalent dose or adverse event records; two undescribed pre-treatment blocks of columns; gait
speed computed over 5 m and stride over about 3.66 m where a 4 m walk is described; one height
that does not fit its BMI; the MSA subject coded as a man where the paper says female; and missing
values coded four ways. The attempt record, with the reasons and the differences from the paper's
method, is [`attempts/novak-2019-01.yaml`](../../attempts/novak-2019-01.yaml).

- `reproduce_novak_2019.ipynb`: the analysis. It takes under a minute.
- `inipd.py`: loading the tables with their checksums, the column names by position, and the
  paper's tests (paired t-tests, the readings of the age-adjusted between-group test, Cohen's d,
  the Table 1 tests). Other notebooks on this dataset can import it.
