# Wang, Zhou, Ghassemi, McBride, Casamento & Pfefer (2022) on PhysioNet face-oral-temp-data

Tests the findings of [Wang et al. (2022)](https://doi.org/10.3390/s22010215) on
[PhysioNet face-oral-temp-data 1.0.0](https://physionet.org/content/face-oral-temp-data/1.0.0/),
which holds facial temperatures from two infrared thermographs (IRT-1, FLIR; IRT-2, ICI) and the
mean oral temperature of about 1000 subjects. The analysis recomputes the cohort counts, the
correlations and ROC AUCs by ambient group, and the calibration of oral temperature from facial
temperature by six regression methods, with the clinical accuracy and screening metrics of
Tables 5 to 7, over 100 random training and testing splits.

| Claim | Outcome |
|---|---|
| Cohort counts (1020 and 1010 subjects, 111 febrile each, group sizes) | Partially reproduced |
| Table 1 demographics | Partially reproduced |
| Correlations by ambient group similar (Table 3) | Reproduced (assumed) |
| ROC AUC by ambient group similar (Table 4) | Reproduced (assumed) |
| Correlations of the four sites with Tref (Section 3.1) | Reproduced |
| Common point of the offset, ordinary and Deming lines at the density peaks | Partially reproduced |
| Quadratic fits not monotonic in some cases | Reproduced |
| Segmented fit best over the full range | Reproduced |
| Smallest bias over 37 to 38.5 C from offset, weighted or binning | Partially reproduced (assumed) |
| Repeatability 0.14 C on average, 0.07 to 0.23 C | Reproduced (assumed) |
| Best Se/Sp from offset, weighted or binning (Table 7) | Partially reproduced |
| Segmented fit worst for Se/Sp | Partially reproduced |
| Zone metrics relate to dSeSp, full range metrics do not | Not reproduced |
| Optimal and predicted cutoffs within 0.1 C | Reproduced |
| Inverse regression does not improve accuracy | Reproduced |
| Figure 6, segmented best fit, binning closest to identity and most dispersed | Reproduced (assumed) |
| Proportional bias of the segmented fit (Figure 7) | Reproduced |
| Negative correlation of the difference with Tref (Figure 9) | Partially reproduced (assumed) |
| IRT accuracy better than six NCITs (NCIT values as printed in the paper) | Partially reproduced (assumed) |
| IRT screening better than six NCITs (NCIT values as printed in the paper) | Reproduced |
| Forehead bias poorer than canthus and face (Tukey HSD) | Partially reproduced |
| Forehead dSeSp 0.31 to 0.38 | Partially reproduced (assumed) |
| Performance requirements of Section 4.2 | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

"Assumed" marks an outcome that rests on a choice the paper leaves open: how subjects without
round 1 images are handled (17 for IRT-1, 54 for IRT-2; the main reading takes their first round
with values, which gives the paper's counts), and which variable the binning calibration bins.
For binning the claims file, as a reader amended it in answer to this attempt's question, has bins
of Tref and bins of Tskin; where the binning readings differ the outcome is that of bins of Tref 0.1 C
wide, the binning reading closest to the paper's own binning values in Tables 5, 6, A1 and A2.
The notebook tabulates each claim's outcome under every binning reading. The paper also leaves open the
segmented breakpoints and the split; the claims file's readings are all run. The
attempt record, with the reasons and the differences from the paper's method, is
[`attempts/wang-2021-01.yaml`](../../attempts/wang-2021-01.yaml).

Checks made on the data: the SHA-256 of every file read, subject counts per file and group, the
ambient temperature boundaries of the groups, the units and ranges of every variable used, the
febrile counts, that the combined files equal their group files (apart from 10 cells of the IRT-1
file, a finding), and that subjects measured by
both IRTs share Tref, ambient temperature and time. Problems found: one IRT-2 subject fewer than
the paper, empty round 1 values for some subjects, one row of the combined IRT-1 file with
overwritten canthus values, one humidity of 3021.1%, one distance of 79 m, overlapping age
groups, and forehead left and right points named the other way round from the paper.

- `reproduce_wang_2021.ipynb`: the analysis. It takes about 24 minutes, nearly all of it the
  calibration fits over 100 splits, two round readings and five seeds.
- `irt.py`: loading, the calibration methods and the clinical accuracy metrics. Other notebooks on
  this dataset can import it.
