# Melillo et al. (2015) from PhysioNet shareedb

Tests the findings of [Melillo et al. (2015)](https://doi.org/10.1371/journal.pone.0118504) on
[PhysioNet shareedb 1.0.0](https://physionet.org/content/shareedb/1.0.0/), the SHAREE database of
24-h Holter ECGs and clinical values of 139 hypertensive patients, 17 of whom had a vascular event
within a year.

| Claim | Outcome |
|---|---|
| Cohort: 139 patients, 49 female, 17 events | Reproduced |
| Table 1 values (10 of 20 variables in the dataset) | Reproduced |
| No clinical difference between the groups (same 10 variables) | Reproduced |
| Chi-squared feature ranking | Not reproduced |
| Correlation-based feature subset | Not reproduced |
| Random Forest feature importance (Figure 1) | Not reproduced |
| Best feature set per classifier (Table 2) | Partially reproduced |
| Cross-validated performance (Table 2) | Partially reproduced |
| RF on the test set: accuracy 85.7%, sensitivity 71.4%, AUC 88.8% | Not reproduced |
| The other five classifiers on the test set (Table 3) | Not reproduced |
| SVM has the highest test AUC, then RF | Not reproduced |
| Echographic parameters (Table 4) | Partially reproduced |
| HRV classifiers above the echographic parameters | Not reproduced |
| Other clinical parameters have AUC below 0.5 | Partially reproduced |
| The AdaBoost tree's rules (Figure 3) | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The clinical table reproduces the cohort, half of Table 1 and the echographic AUCs. On held-out
patients the HRV classifiers built here are close to chance (median AUC 52 to 59%), while
cross-validation with SMOTE applied before the folds, as the paper's denominators imply, comes
close to Table 2. The attempt record, with the reasons and the differences from the paper's method,
is [`attempts/melillo-2015-01.yaml`](../../attempts/melillo-2015-01.yaml).

Checks made on the data: the file checksums against the version's list; record list against
`info.txt`; header fields (sampling rate, leads, format, gain) and that each signal file holds the
samples its header states; units of weight and height from BMI and BSA; the clinical ranges; that
the beat annotations share the ECG's clock (they match beats detected on the ECG within 0.1 s, and
not when shifted).

- `reproduce_melillo_2015.ipynb`: the analysis. It takes about 50 minutes with 4 CPUs: about 9 minutes
  reading the 139 ECGs (4.4 GB, streamed one record per process) and detecting beats, and most of
  the rest in the cross-validations of Table 2.
- `sharee.py`: reading and checking the files, beat detection and segment choice, the 33 HRV
  features, Weka-like feature selection and classifiers, and the repeated pipeline. Its docstring
  says where each parameter comes from.
