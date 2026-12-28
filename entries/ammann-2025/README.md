# Ammann et al. (2025) from Zenodo 15053174

Tests the findings of [Ammann et al. (2025)](https://doi.org/10.1002/mds.30171) on
[ZENODO:15053174](https://zenodo.org/records/15053174), which holds paired-pulse TMS recordings from
both hemispheres of 45 patients with Parkinson's disease and 35 controls, with their SST-12, total
MDS-UPDRS-III and resting motor thresholds.

| Claim | Outcome |
|---|---|
| Patients and controls matched for age and gender | Blocked: data missing |
| RMT and test MEP similar between groups | Reproduced |
| SICI similar at 2 and 3 ms | Reproduced |
| SICI similar between hemispheres | Reproduced |
| Less SICI in patients | Reproduced |
| SICI does not correlate with MDS-UPDRS-III | Reproduced |
| SICI and lateralized MDS-UPDRS-III | Blocked: data missing |
| Lower SST-12 in patients | Reproduced |
| The olfactory deficit is not specific to items | Reproduced |
| Anosmia in 51.1% of patients and 9.3% of controls | Partially reproduced |
| SST-12 does not correlate with MDS-UPDRS-III | Reproduced |
| SICI correlates with SST-12, all subjects | Reproduced |
| SICI correlates with SST-12, patients | Reproduced |
| SICI correlates with SST-12, controls | Reproduced |
| SICI correlates with SST-12, levodopa-naive patients | Blocked: metadata insufficient |
| SST-12 falls with age, controls | Blocked: data missing |
| SST-12 and age, patients | Blocked: data missing |
| SICI weakens with age, controls | Blocked: data missing |
| SICI and age, patients | Blocked: data missing |
| SICI and SST-12 given age, all and patients | Blocked: data missing |
| SICI and SST-12 given age, controls | Blocked: data missing |
| Disease does not moderate SICI to SST-12 | Blocked: data missing |
| Disease does not moderate SST-12 to SICI | Blocked: data missing |
| The indirect effect favours model 1 | Blocked: data missing |
| Direct effect equal in the two models | Blocked: data missing |
| ICF and SICF not increased in patients | Reproduced |
| ICF correlates with SST-12 in patients | Partially reproduced |
| SICF and SST-12 | Partially reproduced |
| Disease does not moderate ICF or SICF and SST-12 | Blocked: data missing |
| Only SICI predicts SST-12 | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Checks made: the MD5 of the file, the counts of subjects, hemispheres and trials, duplicate traces, the
sampling rate and units, the timing of the stimuli against the state codes, the item sums of the SST-12, and
the match of the hands between a subject's two recordings. The recording with the least clear target hand
(PD41, more-affected side) was also run with the other hand, and the analyses were repeated without that subject: only
the outcome of the ICF correlation depends on it. The outcome of the SICF correlation depends on which intervals and test
trials are pooled. Both are marked as resting on an assumption. The attempt record, with the reasons, the
differences from the paper's method and the problems found in the files, is
[`attempts/ammann-2025-01.yaml`](../../attempts/ammann-2025-01.yaml).

- `reproduce_ammann_2025.ipynb`: the analysis. It takes about 75 seconds, most of it reading the file.
- `sici.py`: loading, MEP measures, and the t-test, correlation, ANOVA and regression Bayes factors.
