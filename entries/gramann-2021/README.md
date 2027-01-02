# Gramann, Hohlefeld, Gehrke & Klug (2021) on OpenNeuro ds004460

Tests the findings of [Gramann et al. (2021)](https://doi.org/10.1038/s41598-021-97749-8) on
[ds004460](https://openneuro.org/datasets/ds004460/versions/1.1.0), snapshot 1.1.0. Participants turned
their whole body in virtual reality (physR) or a joystick-controlled view (joyR) after a moving sphere, and
turned back to the heading they started from, while EEG and motion were recorded.

| Claims | Outcome |
|---|---|
| Heading error, absolute (`fig1d-`, 7 claims) | all reproduced |
| Heading error, signed (`supp-relative-`, 5 claims) | 4 reproduced; the change of sign at about 110 degrees partially reproduced |
| Reaction time (`supp-reaction-time`, `supp-reaction-time-no-direction`) | reproduced |
| Duration of the rotation and its velocity bins (`supp-velocity-bins`) | not reproduced; the durations match, the bins do not |
| Presence and simulator sickness (`supp-presence`, `supp-sickness-increase`, `supp-sickness-same`) | blocked, data missing |
| Source clusters (`fig1e-`, 3 claims) | RSC partially reproduced; the two claims on the other clusters not reproduced |
| Amplitude and velocity (`fig2-`, 6 claims) | eye and brain amplitudes reproduced; neck, joyR distances and physR distances partially reproduced; no modulation in occipital cortex not reproduced |
| Percentages of significant RSA fields (`supp-rsa-`, 5 claims) | eye, RSC, parietal and occipital partially reproduced; neck not reproduced |
| Spectral perturbations (`fig3-`, 11 claims) | 1 reproduced (no alpha desynchronization in physR), 2 partially reproduced, 8 not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The behavioural results match the paper closely. The EEG claims rest on a source decomposition and on
segments and channels rejected by hand, none of which are in the dataset. The attempt makes its own
decomposition from the raw EEG, by automatic steps, and its clusters change with the random seed and with
rounding, so the helper fixes the processor instructions used. Ten of the EEG outcomes differ between seeds.
The parietal and occipital clusters that the `fig2-`, `supp-rsa-` and `fig3-` claims are tested on lie 25 and 36
units from the paper's in the main seed, beyond the limit of 17.2, so these claims say little about the paper's own
sources. (The clusters that `fig1e-parietal-occipital-clusters` is judged on, by the plain rule of 14 participants,
are 43 and 25 units away.) Most spectral changes have the paper's direction and do not pass its threshold, for which
the test has little power here. `fig3-parietal-joyr` sits on that threshold: its partial outcome changes with the
random draw of permutations, and the second verifier judged it not reproduced. The attempt record, with the reasons and the differences from the paper's method, is [`attempts/gramann-2021-01.yaml`](../../attempts/gramann-2021-01.yaml).

- `behaviour.ipynb`: checks of the dataset, its problems, heading errors, reaction times and movement
  velocity. It takes about a minute.
- `eeg.ipynb`: decomposition of the EEG, clustering, velocity-related amplitudes with RSA, and event-related
  spectral perturbations. It takes about 45 to 50 minutes, most of it streaming and decomposing the EEG.
- `spotrot.py`: loading of trials, motion and EEG, and the measures. Its docstrings say where each
  parameter comes from. Other notebooks on this dataset can import it.

Checks made: counts of participants, trials, angles and channels; that no EEG recording is stored twice; that
the motion files share the clock of the events, by the yaw logged at the markers (not possible in sub-01 and
sub-02); the rates and gaps of the motion files; the units of the motion files; electrodes against channels; that
yaw rises in clockwise trials; that simulated dipoles are found again by the dipole fit; how often shuffled
velocities meet the criteria of Figure 2; how often another draw of permutations changes an outcome of Figure 3.
