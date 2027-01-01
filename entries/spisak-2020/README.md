# Spisak et al. (2020) from OpenNeuro ds002608

Tests the findings of [Spisak et al. (2020)](https://doi.org/10.1038/s41467-019-13785-z), the RPN-signature, on
[OpenNeuro ds002608](https://openneuro.org/datasets/ds002608/versions/1.0.2), the raw T1 and resting-state images of
the paper's Study 1. The dataset holds no pain thresholds. They come from the authors' repository, as do the
regional time series of Studies 2 and 3.

| Claim | Outcome |
|---|---|
| The images can be linked to the authors' tables and series by number | Reproduced |
| Study 1, 4 of 39 excluded for motion, mean FD 0.08 mm, 7.1% scrubbed | Not reproduced |
| Study 1 scores range from -1.45 to 1.52 | Reproduced |
| The grid search selects K = 25, ratio 0.999, alpha 0.005 | Not reproduced |
| Left-out prediction in Study 1, MSE 0.32, 39%, r = 0.63 | Partially reproduced |
| The learning curve suggests the sample was large enough | Reproduced |
| The model keeps 21 of 7503 connections | Not reproduced |
| The four strongest connections | Not reproduced |
| The four explain almost half of the variance | Not reproduced |
| The global grey-matter signal contributes | Not reproduced |
| 16 of 21 connections have bootstrap p < 0.05 | Not reproduced |
| 1.2 links per node | Reproduced |
| Pain regions are among the nodes, the posterior insula is not | Partially reproduced |
| No confounder in Study 1 | Not reproduced |
| Largest effects in Study 1 (menses, GLX) | Partially reproduced |
| Score ranges of Studies 2 and 3 | Reproduced |
| Prediction in Study 2, MSE 0.54, 18%, r = 0.43 | Reproduced |
| Prediction in Study 3, MSE 0.17, 17%, r = 0.47 | Partially reproduced |
| No confounder in Study 2 | Not reproduced (seed sensitive) |
| No confounder in Study 3 | Reproduced |
| Largest effects in Studies 2 and 3 | Reproduced |
| Correlations among the pain thresholds | Reproduced |
| A component shared by the three thresholds | Reproduced (seed sensitive) |
| The composite score captures that component | Reproduced |
| Prediction holds for each threshold and pair, pooled | Not reproduced |
| No bias against a modality | Reproduced |
| Robust to noise | Reproduced |
| Robust to drop-out | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

"Seed sensitive" here means the seed of a permutation test. The registration of the images has a seed too, and
`registration_seeds.ipynb` shows the outcomes of the claims on the images under two more of them.

FSL and AFNI are not on PyPI, and an entry is installed from a Python lock file only, so their steps are replaced by
equivalents that `preproc.py` names. Results from the images depend on small differences in preprocessing. Before the first
verification, the same code with the same seed gave different numbers on two machines. The processor kernels are now fixed so that machines
should agree, which could not be tried on a second type of processor. The authors' regional series give the paper's numbers, or come close, and are
shown beside the images for each claim.

Checks made on the data: image sizes and TR against the paper's Table 4, duplicate images, registration quality, the match of each
participant's series and FD with the authors' files, and brain volume by sex against the table.

The attempt record is [`attempts/spisak-2020-01.yaml`](../../attempts/spisak-2020-01.yaml).

- `reproduce_spisak_2020.ipynb`: the analysis. It takes about 50 minutes, half of them to read and preprocess the images.
- `registration_seeds.ipynb`: the claims on the images under two more seeds of the registration, in about 35 minutes.
- `preproc.py`: from a raw T1 and functional image to cleaned regional series and framewise displacement.
- `rpn.py`: the authors' tables and series, the pain-sensitivity score, connectivity features, the model and the tests.
