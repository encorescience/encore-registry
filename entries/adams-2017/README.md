# Adams (2017) from PhysioNet tappy

Tests the findings of [Adams (2017)](https://doi.org/10.1371/journal.pone.0188226) on
[PhysioNet tappy 1.0.0](https://physionet.org/content/tappy/1.0.0/), the Tappy keystroke logs of
the paper's Group A, with the paper's independent test set, the neuroQWERTY MIT-CSXPD dataset
([PhysioNet nqmitcsxpd 1.0.0](https://physionet.org/content/nqmitcsxpd/1.0.0/)), as an outside
input.

| Claim | Outcome |
|---|---|
| Complete cohort of Table 3 (217 participants, 162 PD) | Reproduced |
| Analysis subset of Table 3 (53 participants, 20 PD) | Reproduced, resting on an assumption |
| 100% sensitivity, specificity and accuracy on Group A (Table 7, Fig 6) | Not reproduced |
| Welch ANOVA of Group A probabilities (Fig 7) | Reproduced by the letter of the criterion, seed sensitive (see below) |
| Latency features more accurate than Hold features | Not reproduced |
| Ensemble better than single models | Not reproduced |
| LDA improves accuracy | Not reproduced |
| Weight 1.2 optimal | Not reproduced |
| Individual features unreliable | Not reproduced |
| Group B subset (50 subjects, 12 PD) | Blocked: the dataset has no medication records |
| Group B classification (Table 8, Fig 8) | Not reproduced |
| Welch ANOVA of Group B probabilities (Fig 9) | Reproduced by the letter of the criterion (see below) |
| Better than clinicians (Table 9) | Not reproduced |
| Less than 400 words suffice | Not reproduced |
| Two groups combined (abstract) | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper leaves its evaluation scheme, the form of its Eq 2, the scikit-learn version and some
feature details open, so the notebook runs every reading the claims file names, and data cleaning
both ways (192 combinations per seed on Group A, 256 on Group B). The best Group A combination
reaches 83% accuracy and an AUC of 0.90, and only in readings that let the test participants
into the fitting; on random features those readings reach about 80%, so they are biased upward.
Cross-validation with the pre-processing inside the folds gives about chance. The two Welch
ANOVAs match only when participants are grouped by their predicted class, which is cut from the
same probabilities; random features pass that test too, so the two matches are not evidence for
the paper. The Group B subset cannot be formed as the paper describes, as nqmitcsxpd holds no
medication records; the Group B claims run on 61 or 54 subjects instead of 50. The attempt record, with the reasons and the differences from the
paper's method, is [`attempts/adams-2017-01.yaml`](../../attempts/adams-2017-01.yaml).

Checks made on the data (in the notebook's data check): the files against their SHA-256; the
column list, units and ranges against the project page; dates against the file names; user keys
against file names; the users with and without metadata; the Impact field against Table 3;
repeated rows; latency against the timestamps and flight time; recordings shared between users
(none); for Group B, the key mapping, hold and latency ranges and kept keys per subject.

- `reproduce_adams_2017.ipynb`: the analysis. It takes about 24 minutes on 4 CPUs, most of it the
  model fits.
- `tappy.py`: loading both datasets, the analysis subset, the 27 features of Table 4, the Group B
  key mapping, and the ensemble with the readings of the open details. Other notebooks on this
  dataset can import it.
