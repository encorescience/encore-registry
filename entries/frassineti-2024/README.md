# Frassineti, Catrambone, Lanata & Valenza (2024) from the Siena Scalp EEG Database

Tests the findings of [Frassineti et al. (2024)](https://doi.org/10.1162/netn_a_00367) on
[PHYSIONET:siena-scalp-eeg](https://physionet.org/content/siena-scalp-eeg/1.0.0/), which holds EEG and ECG around
47 seizures of 14 people. The paper computes the interplay between EEG and heart rate variability in both
directions and compares the 10 min before and after each seizure.

| Claim | Outcome | Rests on an assumption |
|---|---|---|
| Heart-to-brain interplay from HRV low-frequency (LF) power to the EEG delta, theta and alpha bands is higher before seizures than after them, over most EEG channels. | Not reproduced | yes |
| The LF-to-theta heart-to-brain difference is significant at almost all of the EEG channels, although the seizures are focal. | Not reproduced | no |
| The LF-to-beta heart-to-brain difference lies mainly over the right central and occipital regions and the left frontal area. | Not reproduced | yes |
| The smallest p values of the whole comparison, down to 4.07e-5, are found for LF to delta and LF to theta in the heart-to-brain direction. | Not reproduced | no |
| In the heart-to-brain direction, preictal to postictal differences are less spread for HRV high-frequency (HF) power than for LF power. | Not reproduced | yes |
| The HF-to-theta heart-to-brain interplay is higher before than after seizures over the right posterior scalp. | Not reproduced | yes |
| The HF-to-alpha heart-to-brain interplay differs between preictal and postictal periods over frontal regions, with higher preictal values. | Not reproduced | yes |
| The HF-to-delta heart-to-brain interplay is higher before than after seizures at a small right central cluster of channels. | Not reproduced | no |
| Brain-to-heart interplay from delta and from theta activity to HRV HF power is higher before than after seizures, concentrated over central regions. | Partially reproduced | yes |
| Brain-to-heart interplay from alpha and from beta activity to HRV HF power does not differ between preictal and postictal periods. | Not reproduced | yes |
| Brain-to-heart interplay targeting HRV LF power does not differ between preictal and postictal periods for any EEG band or channel. | Reproduced | yes |
| The EEG beta band shows few significant differences, and only in the heart-to-brain LF case. | Not reproduced | no |
| Preictal to postictal differences are more extensive in the heart-to-brain direction than in the brain-to-heart direction. | Not reproduced | no |
| Where interplay differs between the two periods, postictal values are lower than preictal ones. | Reproduced | yes |
| The preictal to postictal differences in brain-heart interplay lie primarily over the right hemisphere. | Reproduced | yes |
| Alterations comparable to those of the 10-min analysis are found with windows of 5 min or more (5 and 7 min). | Not reproduced | yes |
| Differences in brain-heart interplay are less pronounced with windows shorter than 5 min (3, 2 and 1 min). | Partially reproduced | yes |
| The main functional direction of the brain-heart interplay differences stays the same across window lengths from 10 min down to 1 min. | Partially reproduced | yes |
| In the minute-by-minute course, theta-to-HF brain-to-heart interplay is higher in every preictal minute than in the postictal minutes, most clearly over the central scalp. | Reproduced | no |
| Theta-to-HF interplay is highest 5 to 3 min before the seizure, then falls, is low in the first postictal minute, rebounds in the second and stays low from the third. | Partially reproduced | yes |
| LF-to-delta heart-to-brain interplay is lower in the postictal than in the preictal minutes, peaks in the last two minutes before the seizure and shows no early postictal rebound. | Not reproduced | yes |
| For HF-to-theta heart-to-brain interplay the preictal to postictal difference is greatest close to the seizure, from the last three preictal minutes to the second postictal minute. | Not reproduced | yes |
| From 3 min after the seizure, postictal interplay tends to return to the preictal level, especially over the left and right temporal lobes. | Reproduced | yes |
| Two 5-min interictal windows separated by 1 min, taken 1 hour before the first seizure of a recording, do not differ in brain-heart interplay for any pair. | Reproduced | yes |
| Interplay in a 10-min interictal window 1 hour before the first seizure differs little from that in the preictal window. | Reproduced | no |
| Interplay in a 10-min interictal window 1 hour before the first seizure is higher than in the postictal window for several pairs. | Reproduced | yes |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The paper's code is no longer at the address it gives, and several steps are open, so each claim is run under the
readings the claims file names. Most of the outcomes marked as resting on an assumption change with the version of the
model or with how the power series are computed. Two do not: the one on the right hemisphere rests on which maps the
sentence describes, and the one on windows shorter than 5 min on running the model anew for each window. The outcomes
follow the 2019 version of the authors' model, with Wigner-Ville power of each window and MATLAB's default smoothing.
With the 2025 version, brain-to-heart interplay gives opposite answers on alpha and beta to HF, on brain to LF and on
whether postictal values are lower. In 10-min windows, heart-to-brain differences from LF to delta, theta or alpha
appear only in the 2019 version with 2 s EEG power and HRV power smoothed over 30 s or less, at up to 16 of 29
channels (alpha). LF to beta also differs at 2 or 6 channels in the 2025 version. Computing the power on whole
recordings before cutting the windows would reproduce three more of the Figure 3 claims and the central brain-to-HF
claim in full, and lose one Figure 3 claim. Its smoothing window (12 min for a 2 h recording) reaches across the
seizure, so it mixes the two periods being compared.

Checks made on the data: seizure times against the EEG and the heart rate, list times against the EDF headers, sampling
rate and units, channel names and flat or shared channels, readable heartbeats in every window, recordings deposited
twice (none), recorded time and the subject table. What did not match is in the attempt record,
[`attempts/frassineti-2024-01.yaml`](../../attempts/frassineti-2024-01.yaml).

- `reproduce_frassineti_2024.ipynb`: the analysis. It takes about 15 minutes, most of it computing the interplay.
- `siena.py`: reading parts of the EDF files, the seizure times with their corrections, heartbeat detection, the
  Wigner-Ville power, both versions of the model, and the cluster statistics. Other notebooks on this dataset can
  import it.
