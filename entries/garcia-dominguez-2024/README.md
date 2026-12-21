# Garcia-Dominguez, Kipkorir and Srichawla (2024) from PhysioNet patient-level-data-covid-ms

Tests the findings of [Garcia-Dominguez et al. (2024)](https://doi.org/10.1097/ms9.0000000000001676)
on [PhysioNet patient-level-data-covid-ms 1.0.1](https://physionet.org/content/patient-level-data-covid-ms/1.0.1/),
the COVID-19 in MS Global Data Sharing Initiative table of 1141 people with MS. The paper cites
version 1.0.0; its data file is the same as in 1.0.1 (same SHA-256).

| Claim | Outcome |
|---|---|
| Cohort, age, COVID-19 status, symptom, DMT, treatment, hospitalization, ICU and comorbidity counts (10 claims) | Reproduced |
| Hypertension, CKD and neuromuscular disorder associated with worse outcome | Reproduced |
| ICU stay, any comorbidity and immunodeficiency associated with worse outcome | Partially reproduced (B far from the printed values) |
| Cardiovascular disease, malignancy, lung disease and diabetes not associated | Reproduced, on an assumed reading |
| Confirmed case, loss of smell and taste and ventilation associated; any symptom and fever not | Partially reproduced |
| Sex, age, BMI, current DMT, MS type, disease duration, DMT efficacy and corticosteroids not associated (5 claims) | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/garcia-dominguez-2024-01.yaml`](../../attempts/garcia-dominguez-2024-01.yaml).

Checks made of the data against its description: the SHA-256 of every file read; the row and
column counts; the identifier prefixes against the report source; the outcome levels against hospital
admission, ICU stay and ventilation; the confirmed case column against the diagnosis; the current DMT
against the DMT type; rows identical apart from the identifier; and which columns the project page
describes. The problems found are in the record's findings.

- `reproduce_garcia_dominguez_2024.ipynb`: the analysis. It runs in under a minute.
- `gdsi.py`: loading the table with its checksum, the variable coding, the regression readings, and
  Fisher's exact test for r by 2 tables. Other notebooks on this dataset can import it.
