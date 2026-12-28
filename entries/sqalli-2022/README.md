# Tahri Sqalli et al. (2022) from PhysioNet eye-tracking-ecg

Tests the findings of [Tahri Sqalli et al. (2022)](https://doi.org/10.2196/34058) on
[PhysioNet eye-tracking-ecg 1.0.0](https://physionet.org/content/eye-tracking-ecg/1.0.0/)
(doi:10.13026/gsr5-8b11). The dataset holds iMotions summaries per area of interest (fixation
counts, revisits, times) for 63 participants who each viewed 10 ECGs, under a grid of lead areas
and a short and long pair. It holds no gaze samples and no diagnoses.

| Claim | Outcome |
|---|---|
| Accuracy by category (97.8% to 52.2%) | Blocked: data missing |
| Accuracy differs between categories, chi-square | Blocked: data missing |
| Some ECGs easy, others hard | Blocked: data missing |
| Median total fixations by category | Partially reproduced |
| Total fixations differ, Kruskal-Wallis | Not reproduced |
| Median fixations per lead by category | Reproduced |
| Mean lead revisits by category | Partially reproduced |
| Revisits differ, one-way ANOVA | Partially reproduced |
| Experts target leads, nurses and technicians scan all leads | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/sqalli-2022-01.yaml`](../../attempts/sqalli-2022-01.yaml).

Checks made in the notebook: the SHA-256 of every file read; participants, ECGs and AOIs per
ECG; the ranges of every metric used; that AOI times fall within each ECG's display and gaze time
over the grid stays below it; that no participant's data repeat another's and every participant
has a different ECG order; and that the two AOI layouts agree on fixations per participant and
ECG.

- `reproduce_sqalli_2022.ipynb`: the analysis. Its last code cell prints the run time from loading the data,
  about 6 s in the executed copy.
- `ecg_gaze.py`: loading the two tables, the category mappings, lead cells, and the measures.
  Other notebooks on this dataset can import it.
