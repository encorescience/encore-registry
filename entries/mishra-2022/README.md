# Mishra, Srinivasan & Tiwary (2022) on OpenNeuro ds003751

Tests the findings of [Mishra et al. (2022)](https://doi.org/10.3390/brainsci12060702) on
[OPENNEURO:ds003751](https://openneuro.org/datasets/ds003751/versions/1.0.6) (DENS), snapshot 1.0.6: EEG and ECG
of 40 participants who watched emotional film clips, clicked when they felt an emotion, and rated each clip.

| Claim | Outcome |
|---|---|
| 235 trials with an emotional click, 40 participants | Reproduced, on an assumption: 237 to 255 trials and 37 participants once the ECG of any three participants is left out (264 and 40 before) |
| The stimulus adds no variance to the linear models | Blocked: data missing |
| ECG power and right parietooccipital alpha power | Blocked: data missing |
| ECG power by familiarity on EEG power (Figure 4, four region and band pairs, and their summary) | Blocked: data missing |
| Predictors of high arousal (Figures 5 and 6, left frontocentral alpha, left parietooccipital lower beta) | Blocked: data missing |
| No interaction with familiarity in parietooccipital regions (two claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Why most claims are blocked. 31 of the 40 signal files (`.fdt`) hold less than their headers describe (the
files are the same in every snapshot that has them; 1.0.0 to 1.0.3 lack two recordings, so 30 of 38 there), and six participants have no ratings. A click segment and ratings are both present for 85 trials of 24
participants; the paper has 235 of 40. With the paper's own effect sizes, those trials would give a significant result
21% to 46% of the time. The paper's preprocessing and models are run on what is left, and shown without deciding an
outcome. The preprocessing uses stand-ins where the paper gives no rule: an amplitude limit for its manual rejection of
electrodes and samples, an ICLabel eye probability for blink components, and EEGLAB's default kurtosis rule for its automatic
channel rejection. Those numbers are fragile: the ICA cleaning changes with its starting point, and the residuals of the linear
models are far from normal.

The assumption. The paper deleted "three ECG recordings" without saying whether they were participants or single segments.
They are taken as three participants. If they were three trials, 261 would be left, and if three click segments, 261 to 264, as a trial can have several clicks.
Both are outside the tolerance.

Checks made. Click times agree between the events and ratings files (median difference 9 ms). The short files hold the
start of each recording with the channels in order. The occipital response to the rating screens shows that events and
signals share a clock for the recordings as a group. All clicks fall within the 60 s clips.
No recording is deposited twice. Age and sex match the paper.

- `reproduce_mishra_2022.ipynb`: the analysis, about 45 minutes, most of it the two rounds of ICA.
- `dens.py`: listing and streaming the files, the trial table, the preprocessing, the band powers, and linear (REML,
  Kenward-Roger) and logistic (Laplace, Wald) mixed models. Its docstring says where each parameter comes from.

The attempt record is [`attempts/mishra-2022-01.yaml`](../../attempts/mishra-2022-01.yaml).
