# Rouy, Roger, Goueytes, Pereira, Roux & Faivre (2023) from OpenNeuro ds004367 and ds004368

Tests the findings of [Rouy et al. (2023)](https://doi.org/10.1038/s41537-023-00333-4) on
[ds004368](https://openneuro.org/datasets/ds004368/versions/1.0.2) (preprocessed EEG, with the
behaviour of the kept trials in the file headers) and
[ds004367](https://openneuro.org/datasets/ds004367/versions/1.0.2) (raw EEG, used for checks). Both
are read at version 1.0.2. 14 participants with schizophrenia spectrum disorder (SSD) and 19 controls
are analysed, as in the paper.

| Claim | Outcome |
|---|---|
| Groups matched on age, education and premorbid IQ | Blocked: data missing |
| SSD more depressed, higher cognitive insight | Blocked: data missing |
| More trials with early or late onsets in SSD | Reproduced |
| Changes of mind similar | Reproduced |
| Accuracy matched | Reproduced |
| Lower motion variance in SSD | Reproduced |
| Confidence level and variability similar | Reproduced |
| Movement onsets similar | Reproduced |
| Response bias to the left in SSD | Not reproduced |
| M-ratio similar | Reproduced |
| Confidence falls with movement onset | Reproduced |
| Weaker relation of confidence and onset in SSD | Reproduced |
| Confidence history, no more in SSD | Reproduced |
| Cz, C1, C2 depend on correctness | Reproduced |
| Errors more negative after movement onset | Partially reproduced |
| ERN-like potential not blunted in SSD | Reproduced |
| No group effect in the correctness cluster | Reproduced |
| Share of correct trials similar | Reproduced |
| Eleven electrodes depend on confidence | Partially reproduced |
| Amplitude rises with confidence | Partially reproduced |
| Confidence effect similar in both groups | Reproduced |
| No group effect in the confidence cluster | Reproduced (seed-sensitive) |
| Ten electrodes depend on movement onset | Reproduced |
| Short onsets less negative | Partially reproduced |
| Early interaction, smaller effect in SSD | Partially reproduced |
| Late interaction, reversed | Partially reproduced (weak, assumption) |
| Confidence effect beside onset | Partially reproduced |
| Time-frequency, confidence, no group difference | Reproduced |
| Time-frequency, correctness, no group difference | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The partial outcomes agree with the paper in the direction of the effects and differ in details. Two
have the largest effect at another time (correctness, confidence, and for confidence its size there is
0.11 µV against 0.41), four end at another time (movement onset, both interactions, the confidence
covariate), and the list of confidence electrodes has one to three electrodes more than the paper's.
The late interaction is the weakest. Its direction holds in the slopes inside the cluster and not at the
time the authors' code would read it (914 ms), and its run of 55 ms is no longer than runs found with
shuffled predictors.

The preprocessed files keep 50 Hz noise, which the authors' own low-pass lets through, and it splits
some of the significant periods. With the noise filtered out, the effect of movement onset would be
reproduced; the other outcomes on significant periods would not change. The outcomes rest on the files
as deposited, which the authors' code reads. The paper's mixed model gives p-values that are too small
on these recordings, which the notebook measures. The attempt record, with the reasons and the differences from the paper's
method, is
[`attempts/rouy-2023-01.yaml`](../../attempts/rouy-2023-01.yaml).

Checks of the data that were made:

- participants, groups and the exclusion rule, which returns the paper's 14 and 19;
- trial numbers and response times against the raw triggers, for every recording;
- channel labels against the signals of neighbouring electrodes, for every recording;
- recordings stored more than once;
- the time zero of the epochs against the stored movement onset;
- the labels of all 63 channels in both datasets;
- the list of late trials in the file headers against the raw response times;
- the mixed-model code against statsmodels, and against exact values on balanced synthetic data.

Files:

- `reproduce_rouy_2023.ipynb`: the analysis. It takes about 40 minutes on four CPUs, most of it
  sampling the Bayesian models. Numpy, OpenBLAS and XLA are held to the instructions of AVX2
  processors, so that the samplers draw the same numbers on different machines.
- `rouy.py`: loading both datasets, the trial selection, the mixed models with Satterthwaite tests,
  the Bayesian models, HMeta-d and the time-frequency port. Other notebooks on these datasets can
  import it.
