# Yang, Inagaki and colleagues (2025) from dandiset 001610

Tests the claims of [Yang et al. (2025)](https://doi.org/10.1038/s41586-025-09778-2),
"Integrator dynamics in the cortico-basal ganglia loop for flexible motor timing", on
[DANDI:001610](https://dandiarchive.org/dandiset/001610/0.251125.0504) (version 0.251125.0504, the
only published one). The dandiset holds 261 sessions of ALM and striatal spike-sorted recordings in
48 mice under the switching delay condition, with ALM silencing and D1-SPN inhibition.

| Claim | Outcome |
|---|---|
| Block adaptation of lick timing within about 10 trials (Fig. 2b,c) | Reproduced |
| Trial-history regression, switching against constant delay (Fig. 2d) | Blocked: data missing |
| Cortical silencing screen (Fig. 2e) | Blocked: data missing |
| Single-cell peaks and monotonic ramping (Extended Data Fig. 2a-d) | Not reproduced |
| Temporal scaling of single cells (Extended Data Fig. 2e-g) | Not reproduced (assumption) |
| Population activity unfolds faster or slower with lick time (Fig. 3b-d, g-i) | Reproduced |
| Three modes explain most task-modulated activity (Extended Data Fig. 3) | Not reproduced |
| Middle and ramp modes scale in time (Extended Data Fig. 3k,l) | Reproduced |
| Striatal cell types (64% SPN, 30% FSI) | Not reproduced |
| ALM and striatal timing coupled trial by trial (Extended Data Fig. 4) | Reproduced |
| Trial-history mode predicts striatal ramp slope (Extended Data Fig. 4f-i) | Blocked: data missing |
| ALM and striatal ramps reach 75% at the same time (Extended Data Fig. 4k) | Not reproduced |
| ITI activity predicts upcoming lick time in 22.8% of ALM cells (Extended Data Fig. 2k) | Not reproduced |
| Trial-history encoding, mode, orthogonality and cue intensity (Extended Data Figs. 2l, 3m, 5) | Blocked: data missing (four claims) |
| ALM delay silencing shifts lick time by 0.47 s (Fig. 4a,b) | Reproduced |
| 60% of striatal neurons decrease during ALM silencing (Fig. 4c) | Not reproduced |
| ALM activity recovers after silencing (Fig. 4f-i) | Partially reproduced (assumption) |
| ALM decodability lost and recovered (Extended Data Fig. 7c,d) | Partially reproduced |
| Striatal dynamics during ALM silencing (Fig. 4j-m) | Reproduced (assumption) |
| Bilateral D1-SPN inhibition shifts lick time by 1.0 s (Fig. 5c,d) | Reproduced |
| Unilateral inhibition has about half the effect (Fig. 5c,d) | Reproduced |
| Efficacy of D1-SPN inhibition (Fig. 5e) | Not reproduced |
| Striatal rewind during D1-SPN inhibition (Fig. 5h-k) | Partially reproduced |
| ALM rewind during D1-SPN inhibition (Fig. 5l-o) | Partially reproduced |
| Rewind direction in the ramp-middle plane (Extended Data Fig. 11) | Blocked: too few states |
| Onset dependence, durations, weak silencing, attenuation, D2 and DMS (five claims) | Blocked: metadata insufficient |
| Timer model, pause against rewind (Fig. 6a-c; simulation) | Partially reproduced (assumption) |
| Two-region network models (Extended Data Fig. 1; the paper's code) | Partially reproduced |
| Feedforward network models (Extended Data Fig. 9; MATLAB) | Blocked: not runnable |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The record, with the reasons and the differences from the paper's method, is
[`attempts/yang-2025-integrator-01.yaml`](../../attempts/yang-2025-integrator-01.yaml).

What was found about the dataset: the 370 striatal units of 16 optrode days are also in the ALM files
of those days, labelled as ALM units; the stimulation codes are not defined and differ between the
two files of some days; the constant delay, random delay, cue-intensity and clear-skull sessions and
the laser parameters are not in the files; and more units pass the paper's selection than it
reports, with no quality metrics to narrow them.

Checks made in the notebook: counts of files, mice, units and trials by area and experiment;
`FirstLick` against the reward flags (it is relative to the cue); the cue response in every file
against a control window (one file with four units shows none); the timing of each stimulation code
from ALM silencing; identical spike trains and trial tables across files.

- `reproduce_yang_2025_integrator.ipynb`: the analysis, about 17 minutes, four of them streaming
  the files.
- `seeds_1000_2000.ipynb`, `seeds_3000_4000.ipynb`: the random parts under the four further seeds,
  about 29 minutes each.
- `integrator.py`: loading (per-trial spike counts aligned to the cue, unit selection), the
  hierarchical bootstrap and small shared measures. Other notebooks on this dandiset can import it.
