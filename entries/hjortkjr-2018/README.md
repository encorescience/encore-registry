# Hjortkjaer, Marcher-Rorsted, Fuglsang & Dau (2018) from Zenodo record 1158410

Tests the findings of [Hjortkjaer et al. (2018)](https://doi.org/10.1111/ejn.13855) on
[Zenodo 1158410](https://zenodo.org/records/1158410), which holds raw EEG and clean speech envelopes of 22 listeners who did a
1-back or 2-back task on spoken numbers in low or high noise.

| Claim | Outcome |
|---|---|
| Sensitivity (d') in the n-back task is lower in the 2-back than in the 1-back condition. | Blocked: data missing |
| Sensitivity (d') is not affected by the level of the background noise. | Blocked: data missing |
| Detection of 1-back targets stays high throughout the trial, while detection of 2-back targets declines as the trial progresses. | Blocked: data missing |
| In all conditions the pupil dilates to a peak 5 to 10 s after trial onset and then gradually decreases for the rest of the trial. | Blocked: data missing |
| Mean and peak pupil dilation are larger in the 2-back than in the 1-back task. | Blocked: data missing |
| The level of the background noise has no significant effect on mean or peak pupil dilation. | Blocked: data missing |
| Posterior alpha power (8-13 Hz, electrode Oz) is lower in the 2-back than in the 1-back task. | Reproduced |
| The decrease in alpha power with n-back level covers a widespread cluster of posterior and central electrodes. | Reproduced |
| Frontal theta power (4-7 Hz, electrode AFz) is higher in the 2-back than in the 1-back task. | Reproduced |
| Frontal theta power rises at the start of the trial and stays high for the rest of it. | Reproduced, on an assumption |
| Across all electrodes, trial-averaged theta power shows no significant cluster. | Reproduced, on an assumption |
| The level of the background noise has no significant effect on alpha power at Oz. | Reproduced |
| The level of the background noise has no significant effect on theta power at AFz. | Reproduced, on an assumption |
| The decline over the trial seen in 2-back performance has no counterpart specific to the 2-back task in theta power, alpha power or pupil size. | Reproduced, on an assumption (EEG part only) |
| In all conditions the TRF to the speech envelope has a late positive peak at about 170 ms. | Reproduced |
| The latency of the late TRF peak is longer at the higher noise level. | Reproduced |
| The amplitude of the late TRF peak is smaller at the higher noise level. | Reproduced |
| The n-back level changes neither the amplitude nor the latency of the late TRF peak significantly. | Reproduced, on an assumption |
| Broadband prediction accuracy, averaged over conditions, is high over the frontotemporal electrodes. | Reproduced |
| Broadband (1-13 Hz) speech envelope entrainment is lower in the 2-back than in the 1-back task. | Reproduced |
| Broadband (1-13 Hz) speech envelope entrainment is lower at the higher noise level. | Reproduced |
| N-back level and noise level interact in their effect on broadband entrainment, with a larger effect of noise in the 1-back than in the 2-back condition. | Not reproduced |
| Prediction accuracy is above the noise floor in the delta and theta bands but not in the alpha band. | Partially reproduced, on an assumption |
| Delta-band speech envelope entrainment is lower at the higher noise level. | Reproduced |
| Delta-band speech envelope entrainment is lower in the 2-back than in the 1-back task. | Reproduced, on an assumption |
| Theta-band speech envelope entrainment is lower at the higher noise level. | Reproduced, on an assumption |
| Theta-band speech envelope entrainment is lower in the 2-back than in the 1-back task. | Reproduced, on an assumption |
| EEG is predicted less well from the envelope of the noisy speech mixture than from the envelope of the clean speech. | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper cleaned the EEG by eye and does not list what it removed. Here the cleaning is automatic, with thresholds set to
give the paper's counts before any claim was tested. "On an assumption" means that another reading of the paper's methods
gives a different outcome, that the outcome depends on which three subjects are excluded, which the paper does not say, or that
the paper names no test for the claim (the decline specific to the 2-back task, where every reading gives the same outcome).
Three effects on entrainment are not robust: n-back on delta (p = 0.039), noise on theta (p = 0.045) and, through the choice of
excluded subjects, n-back on theta (p = 0.016, or 0.094 with all 22 subjects). The notebook shows what the cleaning removed, the
prediction accuracy over the penalty's weight, and each test with subjects left out.

Checks made on the data: the file's MD5, channel names, sampling rate, trial and condition counts, repeated trials, the
envelope of each speech list, the evoked response at noise onset, and, for each subject, that the EEG follows the envelope of
its own trial. The record of the attempt, with reasons and findings, is
[`attempts/hjortkjr-2018-01.yaml`](../../attempts/hjortkjr-2018-01.yaml).

- `reproduce_hjortkjr_2018.ipynb`: the analysis. Most of its run time is streaming and cleaning the EEG.
- `nback.py`: streams the zip, cleans each subject, and computes band power, TRFs, prediction accuracy, the noise floor and
  the statistics. Other notebooks on this record can import it, before numpy, as it fixes the processor code
  that numpy and OpenBLAS use so that the numbers should not depend on the machine.
