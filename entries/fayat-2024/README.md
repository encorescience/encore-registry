# Fayat et al. (2025, DISSeCT) from EBRAINS dataset 8ATR-V87

Tests the findings of [Fayat et al.](https://doi.org/10.1101/2024.09.20.613901) that can be tested on
[EBRAINS:8ATR-V87](https://doi.org/10.25493/8ATR-V87) (version v1), which holds head accelerometer and gyroscope
recordings and 3D pose of four freely moving rats, with the segments and clusters of the paper. The mouse
recordings, the videos and the observer's labels are not in it.

| Claim | Outcome |
|---|---|
| The deposited segments and clusters are those of the paper | Reproduced, on an assumption |
| Change-point detection gives about 44 322 segments, median 377 ms | Reproduced, on an assumption |
| Parallel detection equals the detection on 30 minutes | Reproduced |
| A Gaussian kernel isolates wet dog shakes better than a linear one | Partially reproduced, on an assumption |
| 30 principal components | Reproduced, on an assumption |
| 48 mixture components with full covariance | Reproduced |
| Change-point segments are modeled better than fixed windows once immobility is removed | Reproduced, on an assumption |
| Outliers: 1.7% of segments, 3.7% of the time | Reproduced |
| Outliers are immobility (17%), vigorous movements (21%) and mostly shakes | Partially reproduced, on an assumption |
| Sparse clusters: 2.1% of segments, 1.0% of the time | Reproduced |
| Shares of locomotion, idle and grooming (Fig 1D) | Reproduced |
| Rapid rotations: 18 clusters, constant angle, shorter when faster, separated by pitch (Fig 2, four claims) | Reproduced, one on an assumption |
| Locomotion and idle clusters (Fig 3, six claims), roll follows turning | Reproduced, one on an assumption |
| Clusters with a high sniffing score (Fig 4B) | Partially reproduced, on an assumption |
| Their pitch is bimodal, and their peak frequencies | Reproduced |
| Roll and yaw coupling and the tilt of body licking (Fig 5A) | Reproduced |
| Body licking at 4 Hz with a harmonic at 8 Hz (Fig 5C) | Not reproduced |
| Hidden Markov model with 16 states | Reproduced, depends on the seed |
| Transitions stay within categories (Fig 6B) | Reproduced, on an assumption, depends on the seed |
| Characteristic sequences (Fig 6C) | Partially reproduced, depends on the seed |
| States group left and right versions | Reproduced |
| States split clusters 12 and 19 | Not reproduced |
| Keypoint-MoSeq finds fewer units; the two clusterings overlap little | Reproduced |
| Keypoint-MoSeq has more short and intermediate instances | Partially reproduced |
| Keypoint-MoSeq separates body licking from facial grooming and does not isolate scratching, hindpaw licking or shakes | Partially reproduced, on an assumption |
| Purity, categories and grooming actions from labels (eight claims) | Blocked: data missing |
| Mice (ten claims) | Blocked: data missing |
| Run time against Keypoint-MoSeq on a GPU | Blocked: not runnable |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: the counts of rats, blocks, segments, frames and clusters; the units of the signals;
gravity recomputed with the paper's Kalman filter; the clock shared by video and IMU; the axes against the video;
recordings deposited twice (none); all 240 features against the paper's code release. The first 14 blocks lack about 3.4% of their
samples, which the description does not say.

- `clusters.ipynb`: the data check, the clusters and their kinematics, and Keypoint-MoSeq. It has the table of all claims.
- `sequences.ipynb`: the hidden Markov model.
- `segmentation.ipynb`: change-point detection.
- `model_selection.ipynb`: principal components, mixtures, fixed windows, and the run time of the steps.
- `dissect_imu.py`: reading the files, gravity, change points, the 240 features and the wavelets. Other notebooks on
  this dataset can import it.
- `clusters.py`, `hmm.py`, `segmentation.py`, `gmm.py`: measures and models of the notebooks.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/fayat-2024-01.yaml`](../../attempts/fayat-2024-01.yaml).
