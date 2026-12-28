# Yang et al. (2025) from dandiset 001610

Tests the findings of [Yang et al. (2025)](https://doi.org/10.1038/s41586-025-09778-2), "Integrator dynamics in the
cortico-basal ganglia loop for flexible motor timing", on
[DANDI:001610](https://dandiarchive.org/dandiset/001610/0.251125.0504): spikes from the anterior lateral motor cortex (ALM)
and the striatum of 48 mice that time their licks, with ALM silencing and D1-SPN inhibition in part of the sessions.

| Claim | Outcome |
|---|---|
| Lick time follows the block's delay within about 10 trials | Reproduced |
| Lick time depends on the last lick times and their reward | Partially reproduced |
| Of seven cortical areas, silencing the ALM delays licks most | Blocked (data missing) |
| Peaks near cue or lick, and monotonic ramping | Partially reproduced |
| Warping to the lick time reduces across-trial variance | Not reproduced |
| Population activity unfolds faster before earlier licks | Reproduced |
| Three modes explain most of the task-modulated activity | Reproduced, on an assumption |
| Middle and ramp modes scale with lick time, the cue mode does not | Reproduced |
| Shares of striatal cell types | Reproduced, on an assumption |
| ALM and striatum agree trial by trial | Reproduced |
| Trial-history activity predicts the slope of the striatal ramp | Partially reproduced |
| The two areas reach 75% of their ramp at the same time | Reproduced, depends on the seed |
| Activity before the cue goes with the next lick time | Reproduced, on an assumption |
| Activity before the cue holds the previous lick time | Partially reproduced, on an assumption |
| The trial-history mode predicts lick time in the ALM only | Partially reproduced |
| Ramp and trial-history modes are orthogonal | Reproduced |
| Fainter and louder cues | Blocked (data missing) |
| ALM silencing in the delay shifts licks by about its duration | Reproduced, on an assumption |
| Most striatal units fall silent with the ALM | Reproduced |
| ALM activity returns to where it was | Partially reproduced, depends on the seed |
| Decoding of lick time is lost and comes back | Partially reproduced |
| The striatum decays but keeps its trial order | Partially reproduced, on an assumption, depends on the seed |
| D1-SPN inhibition delays licks by more than its duration | Reproduced, on an assumption |
| One side has about half the effect of two | Reproduced, on an assumption |
| How many units D1-SPN inhibition reaches | Not reproduced |
| Striatal activity recedes through D1-SPN inhibition | Not reproduced |
| ALM activity does not bounce back after D1-SPN inhibition | Partially reproduced |
| Direction of the ALM state during inhibition | Partially reproduced, on an assumption |
| Two onsets and the hazard rate | Blocked (metadata insufficient) |
| A timer that pauses or rewinds | Reproduced, on an assumption |
| Longer inhibition, and no-lick trials | Blocked (metadata insufficient) |
| Weak ALM silencing | Blocked (metadata insufficient) |
| Effects weaken over days | Blocked (metadata insufficient) |
| D2-SPN, pan-SPN and dorsomedial inhibition | Blocked (metadata insufficient) |
| Feedback networks, striatal integrator | Reproduced, on an assumption |
| Feedforward networks, striatal integrator | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

"On an assumption" marks a result that rests on a choice the paper leaves open. The notebook shows it under the other readings
too. "Depends on the seed" marks a result that is not the same under all five random seeds, or, for the
striatum during ALM silencing, one of whose parts is not.

Checks made on the data: the counts of files, mice, units and trials; the ranges of lick times, delays, spike widths and rates;
Rewarded against lick time and delay; that spikes and trial table share trials and the cue's time, per file (not established in 7
of the 261 files, five of them with at most one unit); the time of the light from the drop of the ALM rate, from the
striatal projection neurons' rate with unilateral D1-SPN inhibition, and from the change of the ALM rate with bilateral D1-SPN
inhibition; spike trains and lick
times present in more than one file; and that the two files of a day hold the same lick times. The problems found are in the
notebook under "What is wrong or missing in the files". Two to know before using the files: on 16 days the ALM file also holds
the units of the striatal file, labelled as cortex; and the files hold
more units than the paper used, without a flag. Leaving out units with violated inter-spike intervals
brings the numbers near the paper's. That rule is assumed to be the paper's: its methods cite another work for the quality metrics,
and the rule is that work's.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/yang-2025-integrator-02.yaml`](../../attempts/yang-2025-integrator-02.yaml).

- `reproduce_yang_2025_integrator.ipynb`: the analysis. It streams all 261 files and takes 40 to 50 minutes.
- `timer_io.py`: loading and unit selection. `timer_behaviour.py`: lick times and the hierarchical bootstrap. `timer_cells.py`:
  single-cell measures. `timer_pop.py`: pooled population modes. `timer_single.py`: single-session decoding and modes.
  `timer_models.py`: the timer and network models.
