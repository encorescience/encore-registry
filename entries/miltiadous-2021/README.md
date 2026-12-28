# Miltiadous et al. (2021) from OpenNeuro ds004504

Tests the findings of [Miltiadous et al. (2021)](https://doi.org/10.3390/diagnostics11081437), who
classified epochs of resting EEG from people with Alzheimer's disease (AD), frontotemporal dementia (FTD)
and controls (CN) with six Weka classifiers, on
[ds004504](https://openneuro.org/datasets/ds004504/versions/1.0.9), snapshot 1.0.9. The dataset holds 88
people from the same hospital. The paper used 28, who cannot be identified in it, so every accuracy here is
a test of the paper's method on more and other people.

| Claim | Outcome |
|---|---|
| The sample is 10 AD, 10 FTD and 8 CN with the ages and MMSE of Table 1 | Blocked: data missing |
| 5 s epochs were chosen for their accuracy | Partially reproduced (assumed) |
| Leave one patient out, AD/CN: decision trees 78.5% | Reproduced (76.0%) |
| Leave one patient out, FTD/CN: random forests 86.3% | Not reproduced (77.7%, at least 79.2% needed) |
| Order of the classifiers, AD/CN | Partially reproduced (assumed) |
| Order of the classifiers, FTD/CN | Partially reproduced (assumed) |
| AD/FTD has low accuracies, decision trees best at 73% | Partially reproduced (56.2%) |
| Most FTD cases are called AD | Partially reproduced (assumed) |
| Decision trees, AD/CN: sensitivity 82.4%, specificity 74% | Reproduced (assumed) |
| Random forests, FTD/CN: sensitivity 87%, specificity 83% | Not reproduced (assumed) |
| The other values of Table 4 | Partially reproduced |
| Almost all 10-fold scores are above 90% | Partially reproduced (assumed) |
| 10-fold: random forests best, Naive Bayes worst | Partially reproduced (assumed) |
| 10-fold accuracy is far above leave one patient out | Partially reproduced (assumed) |
| kNN, AD/CN: 96% with 10-fold, 60% with leave one patient out | Reproduced (assumed) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

"Assumed" marks an outcome that another reading of a detail the paper leaves open, or the dataset's cleaned
recordings, would change.

**Artifacts are left in, although the paper removed them.** The marks it used are not deposited and its visual
inspection has no stated rule. The low results of Naive Bayes, the SVM and the ANN on these raw recordings are
therefore not evidence against the paper. On the dataset's cleaned recordings, which were cleaned in another way
than the paper's, 39 of 54 ten-fold scores exceed 90% (31 on the raw ones) and seven outcomes would differ. An eighth,
"almost all 10-fold scores are above 90%", is at its limit there: it needs 40, and four other seeds of the ANN give 40 to
42. The two results the paper proposes would not differ.

The decision tree result holds for the 65 people tested. In cohorts of the paper's size it is about 67.5%, below
the paper's range.

Checks made on the data: checksums, sampling rate, channels, recording lengths against all 88 sidecars and against the
README, group labels inside the files against `participants.tsv`, recordings deposited twice (none), signal
size, and the slowing of the EEG by group.

- `reproduce_miltiadous_2021.ipynb`: the data checks and all claims but one. About 30 minutes.
- `readings_miltiadous_2021.ipynb`: the other readings of the details the paper leaves open, the seeds,
  and the ANN with the other readings of band energy. About 45 minutes.
- `pairs_miltiadous_2021.ipynb`: other pairings of the held-out people, and cohorts of the paper's size. About 10
  minutes.
- `cleaned_miltiadous_2021.ipynb`: all claims but epoch length on the dataset's cleaned recordings, and the ANN's
  10-fold count there under five seeds. About 35 minutes.
- `epoch_length_miltiadous_2021.ipynb`: the claim on epoch length. About 30 minutes.
- `ahepa.py`: reads the recordings and computes the features.
- `wekafit.py`: Weka 3.8.5 from Python, a compiled port of its perceptron, and the two validations.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/miltiadous-2021-01.yaml`](../../attempts/miltiadous-2021-01.yaml).
