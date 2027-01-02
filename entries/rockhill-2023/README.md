# Rockhill et al. (2023) from OpenNeuro ds004473

Tests the findings of [Rockhill et al. (2023)](https://doi.org/10.1088/1741-2552/acae0a) on
[OpenNeuro ds004473](https://openneuro.org/datasets/ds004473/versions/1.0.2), snapshot 1.0.2, which
holds stereo-EEG of eight patients with epilepsy during a keypress task. All 35 claims are
tested.

| Claim | Outcome |
|---|---|
| 979 contacts in eight patients, 122 +/- 2 each | Reproduced |
| Mean response times of Table 1 | Partially reproduced |
| 94.2% to 100% of responses correct | Reproduced |
| Trials used per patient (Table 1) | Reproduced |
| Validation accuracy is highest with 50 principal components | Not reproduced |
| 50 components explain 60.2 +/- 11.8% of the variance | Reproduced |
| Movement is classified better than the null | Reproduced |
| 384 of 925 contacts (41.5%) are significant | Partially reproduced |
| Accuracies have one mode and a positive skew | Reproduced |
| Accuracy is highest in sensorimotor, then frontal, then temporal areas | Reproduced |
| Temporal areas have the most contacts and lower accuracy, some significant | Reproduced |
| 48 contacts have no anatomical label | Not reproduced |
| Beta is an important CSP band in five patients | Partially reproduced |
| Four patients are classified by alpha, Subject 10 by alpha only | Partially reproduced |
| Subjects 11 and 12 are not classified by CSP | Reproduced |
| CSP and SVM accuracies correlate over patients (r = 0.966) | Reproduced |
| CSP features are nearly identical to those of the SVM and cluster maps | Partially reproduced |
| Subject 1, LPM 1, beta decrease, weak rebound and evoked potential | Reproduced |
| Subject 5, RPLS 4, broad beta decrease and gamma increase | Reproduced |
| Subject 10, LACING 6, alpha and delta increase | Reproduced |
| SVM maps and cluster maps correspond almost exactly | Partially reproduced |
| Delta, alpha and beta are the most often significant | Reproduced |
| Alpha changes in the greatest number of contacts | Reproduced |
| Gamma is found in fewer contacts than beta | Reproduced |
| Beta falls before the keypress; beta, gamma and delta rise | Reproduced |
| Alpha rises in about as many contacts as it falls | Reproduced |
| Contacts with beta or gamma have higher accuracy than those with alpha | Reproduced |
| The beta decrease extends from sensorimotor to superior frontal areas | Reproduced |
| Gamma is more frontal and less temporal than the beta decrease | Partially reproduced |
| Alpha changes in prefrontal, sensorimotor, mid-temporal, subcortical and parietal areas | Reproduced |
| Evoked potentials of both signs in frontal, parietal and superior temporal areas | Partially reproduced |
| Delta rises in almost all areas | Reproduced |
| Each feature has its own set of areas | Reproduced |
| Locked to the cue, features are more spread in time | Partially reproduced |
| A bipolar reference gives a similar number of significant contacts | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Several outcomes rest on thresholds the paper does not give, and ten change with the random split, the
random start of the PCA solver or the folds. The number of components is not reproduced under any of
five draws of contacts, but accuracy is almost flat over a wide range around 50, so the place of its
maximum is poorly determined. The [attempt record](../../attempts/rockhill-2023-01.yaml) marks these
outcomes and lists the differences from the paper's method and the problems found in the dataset.
The linear-algebra kernels are fixed in `seeg.py`, so that the numbers do not depend on the processor.

Checks made on the data: units, sampling rate, trial counts, response times against the event files,
the clock shared by recording and trial table, the stored rejection masks, the electrode positions
against those the paper's code uses, and recordings deposited twice (the checksums and sizes of the
recordings and the response times differ between all patients). The clock could not be established from
the brain response in Subject 12.

- `reproduce_rockhill_2023.ipynb`: the main analysis, about 55 minutes.
- `bipolar_reference.ipynb`: the same classification with a bipolar reference, about 30 minutes.
- `component_search.ipynb`: the search for the number of principal components, about 30 minutes.
- `seeg.py`: streaming of the recordings, spectrograms, classification, cluster test, CSP, labels and
  feature maps. Other notebooks on this dataset can import it.
