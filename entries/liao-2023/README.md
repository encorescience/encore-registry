# Liao and Kleinfeld (2023) from dandiset 000540

Tests the findings of [Liao and Kleinfeld (2023)](https://doi.org/10.1016/j.cub.2023.04.008) on
[DANDI:000540](https://dandiarchive.org/dandiset/000540/0.230515.0530), which holds the breathing,
head and torso orientation, EMG envelopes, torso tracking and trial annotations of the 33 rats of
the paper, in 495 NWB files.

| Claim | Outcome |
|---|---|
| Cohort: 33 rats with head sensor and thermocouple, 17 with a torso sensor, EMG counts per muscle | Reproduced |
| Head pitch is fit by three Gaussians with thresholds at -16.5 and 43.5 degrees | Reproduced |
| Head-torso yaw is fit by one Gaussian (SD 19.7 degrees) | Reproduced |
| Sniffing near 11 Hz in foraging and 8 Hz in rearing, separated in 32 of 33 rats | Reproduced |
| Foraging dominates as the rat approaches the food (1,167 trials, 10 rats) | Reproduced |
| Rearing is more frequent near the wall | Reproduced |
| Head-torso yaw velocity is coherent with breathing at 8 to 12 Hz | Reproduced |
| CW and CCW yaw velocity are locked to breathing in both states; their sum is not | Not reproduced |
| The yaw peak lags 11 ms more in foraging than in rearing | Not reproduced (assumption) |
| Equal numbers of CW and CCW movements in foraging | Reproduced |
| Pitch velocity shifts by pi relative to breathing between states | Not reproduced |
| Roll velocity is locked to breathing in foraging only | Reproduced |
| All five neck muscles are locked to head movement | Reproduced |
| Neck envelopes are modulated at inspiration onset; SM most in rearing, the others in foraging | Reproduced |
| NL and DN are delayed in rearing; VI timing is unchanged | Reproduced |
| Neck muscle subgroups fire at distinct phases that shift with state | Not reproduced |
| All neck muscles are coherent with breathing in both states | Reproduced |
| SM, CM, SP and BC shift by pi, CT by pi/2 | Partially reproduced (assumption) |
| Orofacial activation phases in foraging and rearing | Not reproduced |
| VI and NL shift by pi/4, DN by 0.65 pi | Partially reproduced |
| Bilateral DN activation predominates; unilateral is more common in foraging | Reproduced |
| DN lags CT in foraging and leads it in rearing | Reproduced |
| Ipsilateral VI and DN are more active during head turns | Reproduced |
| Yaw velocity peaks form an inspiratory and an expiratory cluster | Reproduced (assumption) |
| Inward turns fall in inspiration (16 of 17 rats) | Reproduced |
| The dependence is weaker in rearing (CCW significant, CW not) | Reproduced |
| INS and EXP turns differ in radial position, locomotion and turn speed (5, 11, 16 rats) | Reproduced |
| Expiratory turns are faster | Reproduced |
| Left and right neck muscles are coactivated at zero lag; CM has side peaks at 0.25 s | Not reproduced |
| Three-oscillator model values (19.2 and -13.2 rad/s) | Reproduced |
| Two-oscillator model value (11.8 rad/s) | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The counts of rats, implants per muscle, the 1,167 trials of Figure 1I and the coherence segments
in the dataset match the paper closely. The trial counts of the CW and CCW index (254 and 471) could
not be matched, and the onset counts of Figures 3E and 4D are 2.3 to 4.5 times the legends' in the
scripts' example rats. The orientation columns are stored without the 9.5 ms sensor delay
correction that every figure script applies (cell tagged `finding-sensor-delay`). The NWB files do not name the 36 columns of the main data matrix, the muscle of each EMG
channel, or which files have the torso sensor; these come from the authors' analysis repository
(https://github.com/Rhythm-n-Rodents/CURBIO_SL_DK, linked from the dandiset's description), which
this entry reads at a fixed commit and whose figure scripts it follows for the choices the paper
leaves open. The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/liao-2023-02.yaml`](../../attempts/liao-2023-02.yaml).

Checks made on the data (notebook, cell tagged `sanity`): counts per rat and session type; table,
video and thermocouple sampling rates; the time column against the video frames that bound each
file; coverage of the torso tracking; duplicate breathing traces (none); ranges of every variable
used; the stored per-rat percentiles against the data; a time-shift contrast for the shared clock
of breathing and head movement; that each angular velocity is the derivative of its angle; and the
duration of the rising and falling phases of the thermocouple signal, against the polarity the paper
states. A cell tagged `code-sources` checks the channel map, channel lists and session types used
here against the authors' repository and prints the script lines the analysis follows.

After the first verification, the Figure 2D claims are judged against a control for the way the
code splits snippets into CW and CCW (which by itself puts a peak at onset), and the coherence
claims with breathing are also run with the inspiration onsets as a point process. "(assumption)"
marks an outcome that rests on a choice the paper leaves open; the attempt record says which.
After the second verification two changes of outcome were proposed, and a third verification round
agreed with both: the Figure 2D lag difference is not reproduced, since no reading compares peaks
near onset and the corrected difference mostly reflects the longer rearing cycle, and the phase
shifts of Figure 5B are partially reproduced, since the claim's criterion accepts the onset-train
reading of the coherence, under which three shifts are within tolerance.

- `reproduce_liao_2023.ipynb`: the analysis. It streams about 85 GB of the NWB files' main matrix
  (9 to 12 minutes in the runs made, printed in the first cell; the whole notebook ran in 15 to 16 minutes) and keeps every fourth sample (500 Hz) in memory, then runs every claim.
- `liao2023.py`: loading, inspiration onsets, sniff cycles, multitaper coherence and peak and phase
  measures, with the source of each parameter. Other notebooks on this dandiset can import it.
