The match file `papers/match/openneuro-ds003007.yaml` now has a verdict for the one paper, and it passes validation.

**doi:10.1155/2021/8846097: `partial`**
- **Deciding evidence:** the paper's Data Availability section names this dataset as the data for its second study: "study 1 https://openneuro.org/datasets/ds002748 , study 2 https://openneuro.org/datasets/ds003007".
- **What the dataset holds:** 29 patients with pre and post resting state scans, in no treatment, CBT and neurofeedback groups. This matches study 2, which had 14 treated and 15 untreated patients.
- **What it does not hold:** study 1, the comparison of 51 patients with 21 healthy adults, is in OpenNeuro:ds002748. I listed that in `data_in`.
- **Uncertain:** the metadata I read do not say whether the depression scores are included. Study 2's correlations between connectivity and symptom change need them. I did not open `participants.tsv` to check, and the `reason` notes this.
