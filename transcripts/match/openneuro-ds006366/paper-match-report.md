**doi:10.1093/sleepadvances/zpaf025: `partial`**

- **Deciding evidence:** the archive README says the dataset "has been used and is fully described in" this paper, but that it holds "EEG recordings with sleep scores from 92 healthy mice". The paper's narcolepsy classifier was trained on "11 WT mice and 19 DTA mice", and the dataset has no DTA mice.
- **What can be tested:** training the sleep stage classifiers on wild-type mice, and probably how well they perform in wild-type mice (Figure 2A and 2C). The five labs in the README match those behind cohorts A to F.
- **What cannot be tested:** the 97% accuracy of the narcolepsy classifier, the comparisons between genotypes, and the tracking of disease progression in seven DTA mice. These are the paper's headline findings, so an attempt would cover only the sleep staging part.
- **Uncertain:** which wild-type mice are included. The dataset has 92, while the paper counts 83 in cohorts A to E and 11 more in cohort F, 94 in total. If the cohort F wild-type mice are missing or cannot be told apart, the wild-type performance figures cannot be reproduced exactly.
- **Where the other data are:** the paper names no deposit for the DTA recordings and offers its data "on reasonable request", so I left out `data_in`.

`papers/match/openneuro-ds006366.yaml` passes validation. I opened no data files.
