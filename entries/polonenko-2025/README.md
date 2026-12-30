# Polonenko & Maddox (2025) from OpenNeuro ds005408

Tests the findings of [Polonenko & Maddox (2025)](https://doi.org/10.1523/eneuro.0561-24.2025) on
[ds005408](https://openneuro.org/datasets/ds005408/versions/1.0.1), snapshot 1.0.1: two-channel EEG of 25
participants hearing one, two, three or five talkers, with the stimuli and their glottal pulse times.
The behavioral thresholds are not in the dataset and are read from the paper's code repository.

| Claim | Outcome |
|---|---|
| Speech reception thresholds in speech maskers do not differ significantly between unaltered speech (1.20 ± 0.31 dB, mean ± SEM) and peaky speech (1.38 ± 0.33 dB) | Reproduced |
| Clear ABRs are present in all four SNR conditions, with wave V the prominent peak of the grand average at about 7.5 ms | Reproduced (assumption) |
| The earlier waves I (about 3.5 ms) and III (about 5.5 ms) are visible in the grand averages and present in most participants, but are less distinct than wave V | Reproduced |
| In the grand averages wave III seems to fall in amplitude with masking as wave V does, without much change in latency | Reproduced (assumption) |
| Mean wave V amplitude falls with decreasing SNR, from 0.15 µV for clean speech to 0.10, 0.08 and 0.05 µV at 0, −3 and −6 dB | Reproduced |
| Wave V amplitude falls with decreasing SNR in every one of the 25 participants | Reproduced |
| SNR has a strong, significant effect on wave V amplitude, which falls by 0.046 ± 0.002 µV for each doubling of the number of talkers from 0.159 ± 0.008 µV for one talker (estimates ± SEM of the mixed model) | Reproduced |
| Male participants have smaller wave V amplitudes than female participants in the clean condition (by 0.037 ± 0.014 µV) and a shallower fall with masking (slope change 0.012 ± 0.004 µV per doubling of talkers) | Reproduced |
| The three oldest participants had three of the four smallest wave V responses of the group | Reproduced |
| Wave V amplitude is reduced by about two thirds between the clean and the −6 dB conditions | Reproduced |
| Wave V amplitude in the clean condition and its change with SNR are highly related; participants with larger responses have proportionally steeper slopes | Reproduced (assumption) |
| Wave V amplitude normalized to each participant's clean amplitude falls strongly and proportionally with SNR, by 0.286 ± 0.010 for each doubling of the number of talkers from an intercept of 0.997 ± 0.022 | Reproduced |
| Once amplitude is normalized to the clean condition, gender no longer has an effect, neither on the size nor on the slope with SNR | Reproduced |
| Mean wave V latency rises with worsening SNR, from 7.60 ms for clean speech to 7.64, 7.68 and 7.73 ms at 0, −3 and −6 dB | Partially reproduced |
| All 25 participants show an overall increase in wave V latency with worsening SNR when fitted with a line | Partially reproduced |
| SNR has a significant effect on wave V latency, which rises by 0.061 ± 0.011 ms for each doubling of the number of talkers from 7.458 ± 0.083 ms for one talker (estimates ± SEM of the mixed model) | Partially reproduced |
| Male participants have longer wave V latencies than female participants, by 0.375 ± 0.138 ms | Reproduced |
| The change of wave V latency with SNR does not differ between male and female participants (no interaction between gender and SNR) | Reproduced |
| In the clean, 0 dB and −3 dB conditions, 90% of recordings reach a waveform SNR of 0 dB in about 3 min, and all of them in under 5 min | Reproduced |
| In the −6 dB condition, 90% of recordings reach a waveform SNR of 0 dB within 8 min and all of them within 9 min | Reproduced |
| The median time to reach a waveform SNR of 0 dB is under 2 min in all four SNR conditions | Reproduced |
| After 30 min of recording per condition the mean waveform SNR is 15.8, 15.5, 14.7 and 11.8 dB for the clean, 0, −3 and −6 dB conditions, a difference of 4 dB between the extremes | Reproduced |
| The slope of wave V amplitude with SNR can be found from the clean and −6 dB conditions alone; these slopes explain 99.7% of the variance of those from all four conditions | Reproduced |
| The slope of wave V latency with SNR can be found from the clean and −6 dB conditions alone; these slopes explain 97% of the variance of those from all four conditions | Reproduced |
| Slopes from the two inner conditions alone (0 and −3 dB) explain only 36% (amplitude) and 8% (latency) of the variance of those from all four conditions, so the high values for the extreme conditions do not come from the shared data points | Partially reproduced |
| The change of wave V amplitude with SNR, in microvolts, is not significantly correlated with the speech reception threshold across participants (r = −0.09) | Reproduced |
| The change of normalized wave V amplitude with SNR is not significantly correlated with the speech reception threshold across participants (r = 0.13) | Reproduced |
| The change of wave V latency with SNR is not significantly correlated with the speech reception threshold across participants (r = 0.15) | Reproduced |
| The behavioral files in the paper's code repository and the EEG recordings in the dataset carry the same participant numbers for the same people | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The four partial outcomes all concern latency. Three of them (the means, the effect of SNR, the two inner
conditions) come from the paper's Methods and its deposited code picking wave V differently. This attempt follows
the Methods, as the claims file says. The deposited code's picking, shown as a variant, gives the paper's mean
latencies, its latency model and its value for the inner conditions. The effect of SNR also depends on one pick,
participant 6's at -6 dB, which the Methods put at the later of two nearly equal peaks and the code at the earlier.
The fourth, that latency rises in every participant, is not explained by the picking: 24 of 25 participants have a
rising latency by the Methods and 22 of 25 by the code, where the paper says all 25.

Some reproduced outcomes have limits. The three on recording time (Figure 5A) rest on the code's extrapolation
from 30 min; with responses from growing numbers of trials none of them would hold. The three on Figure 6 show
that no correlation is detected, not that there is none. That waves I and III are present in most participants
could not be tested. The attempt record, with the reasons, the assumptions and the questions for the authors, is
[`attempts/polonenko-2025-01.yaml`](../../attempts/polonenko-2025-01.yaml).

Checks made on the data: participant counts and ages; trials and minutes per condition and story; condition
and story labels in `events.tsv` against the raw triggers; header units and sampling rate; the clock of the
pulse times against the EEG, with another trial's pulses as the reference; duplicate recordings; and the files
of snapshot 1.0.1 against those of 1.0.0, which the paper cites.

- `reproduce_polonenko_2025.ipynb`: the analysis. It streams 16 GB of EEG and takes about five minutes.
  Under "Values for checking" it prints the 100 amplitudes and latencies and stores the responses.
- `peaky.py`: loading, deconvolution, wave V picking, waveform SNR, mixed models and behavioral thresholds.
  Other notebooks on this dataset can import it.
