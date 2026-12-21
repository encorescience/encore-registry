# Giancardo, Sanchez-Ferro, Arroyo-Gallego et al. (2016) from PhysioNet nqmitcsxpd

Tests the findings of [Giancardo et al. (2016)](https://doi.org/10.1038/srep34468) on the
[neuroQWERTY MIT-CSXPD dataset](https://physionet.org/content/nqmitcsxpd/1.0.0/), version 1.0.0,
which holds the keystroke logs of 85 subjects in the paper's two cohorts (Early-PD, 18 PD and 13
controls, two typing tests each; De-novo, 24 PD and 30 controls, one test each), with each
subject's UPDRS-III, finger tapping scores, typing speed and the paper's own nQi score.

| Claim | Outcome |
|---|---|
| Group differences and covariates in the adjusted logistic regressions (Fig. 2, Table 1 footnote; four claims) | Blocked: data missing |
| Mean nQi 0.130 in PD and 0.060 in controls | Partially reproduced |
| nQi AUC 0.81 on the combined dataset | Reproduced |
| nQi AUC 0.92 on Early-PD and 0.77 on De-novo (cross-cohort training) | Reproduced |
| Window-level nQi AUC 0.79 | Reproduced |
| Alternating finger tapping AUC 0.75 with adjusted p < 0.001 | Partially reproduced (AUC 0.833; adjusted p not testable) |
| Single key tapping AUC 0.61 | Reproduced |
| nQi AUC above alternating finger tapping (DeLong) | Not reproduced |
| nQi AUC above single key tapping (DeLong p < 0.001) | Partially reproduced |
| Alternating above single key tapping (DeLong) | Reproduced |
| Table 1 means of finger tapping and UPDRS-III | Reproduced (three claims) |
| Table 2 cut-offs under three cost assumptions | Reproduced (three claims) |
| Table 3 matching of the groups (three claims) | Blocked: data missing |
| Typing tests last 14 minutes on average | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

nQi is recomputed from the hold times under each of 288 combinations of the readings the claims
file lists for the details the paper leaves open (how v_de is summarized, how the histogram is
normalized, feature scaling, the target scale, how the two Early-PD tests are combined, and how
the 30-press minimum is counted), with five seeds each. The deposited nqScore, the paper's own
score, is shown beside each nQi claim; it reproduces the paper's Tables 1, 2 and 4. The dataset holds
no sex, age, years of education or disease duration, so the tests adjusted for them cannot be run.
The deposited alternating finger tapping scores give an AUC of 0.833, above the paper's 0.75 and
its CI, so nQi does not come out above alternating finger tapping as the paper's Figure 3 reports.
The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/giancardo-2016-01.yaml`](../../attempts/giancardo-2016-01.yaml).

Checks made on the data: subject and group counts, file names against the tables' subjects, that
every keystroke file is distinct, that hold time equals release minus press, the subjects without
alternating finger tapping, UPDRS-III averaged over raters and visits, the typing speed column
against the keystrokes, the test durations, and the days between the two Early-PD tests (8 of 31
are outside the Methods' 7 to 30 days).

- `reproduce_giancardo_2016.ipynb`: the analysis. It takes about 25 minutes on 4 CPUs, most of it
  the 720 cross-validated ensembles.
- `nqwerty.py`: reading the files at the pinned version with their checksums, the loader's
  cleaning, the window features, the bagged SVR ensemble, and AUC, DeLong and Youden helpers.
  Other notebooks on this dataset can import it.
