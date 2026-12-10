# Ludlow et al. (2026) from dandiset 001851

Tests the findings of [Ludlow et al. (2026)](https://doi.org/10.7554/elife.112125) that can be
tested on [DANDI:001851](https://dandiarchive.org/dandiset/001851/0.260521.0237). The dandiset holds
the body and wing kinematics of 866 free-flight movies of *Drosophila*, some with magnetic roll
perturbations, with the i1, i2 or b3 wing steering motor neurons activated (CsChrimson) or
inhibited (GtACR1).

| Claim | Outcome |
|---|---|
| Upper wing stroke amplitude falls, lower rises, during roll correction (Fig 1I-J) | Partially reproduced |
| Upper wing peak pitch and lower wing pitch amplitude fall (Fig 1L-M) | Reproduced |
| Inhibiting single motor neurons leaves the stroke and pitch changes unchanged (Fig 1N, 1O, 1P-Q) | Partially reproduced (three claims) |
| Roll controller gains unchanged by inhibition (Fig 1 supplement 2) | Partially reproduced |
| i1 activation pitches flies down and shortens the stroke (Fig 2A-C) | Reproduced |
| i2 activation gives similar results (Fig 2D-F) | Partially reproduced |
| b3 inhibition lengthens the stroke and pitches flies up (Fig 2G-I) | Reproduced |
| i1, i2 inhibition and b3 activation have no effect (Fig 2 supplement 1) | Partially reproduced (i1 only; no b3 activation data) |
| Two functional groups of muscles (Fig 2J-K) | Partially reproduced |
| Quasi-steady roll torque: stroke amplitude adds little, upper wing pitch dominates (Fig 3D-F) | Reproduced (two claims) |
| Quasi-steady z torque driven by stroke amplitude, not wing pitch (Fig 3H-J) | Not reproduced |
| Deviation and lower wing pitch give little torque (Fig 3 supplement 2) | Reproduced |
| i1 unilateral torques (Fig 4C-F) | Not reproduced |
| i2 unilateral torques (Fig 4G-J) | Reproduced |
| Stroke increases give 2 to 4 times smaller torques (Fig 4K-P) | Partially reproduced |
| Connectome clustering in the BANC dataset (Fig 5C, 5D) | Blocked: not runnable |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

What was found about the dataset. 69 recordings are deposited twice under two genotypes: every
i1 roll perturbation movie is also filed as i2, and every i2 activation movie is also filed as a
CsChrimson control, where its data show the activation phenotype. No file marks the magnetic
perturbation; the roll sign is undocumented and opposite to the paper's code; the files hold only
-10 to 40 ms around LED onset, though the videos beside them last 226 to 289 ms; the stroke and
wing pitch conventions are undocumented, and with the code's the wing pitch maximum falls on the
sweep opposite to the one the paper names; the optogenetic series is a constant; the b3 activation and the b1
and b2 data are not deposited, and several group counts differ from the paper's.

Checks made: sampling rate and units against the Methods; one time base for all series of a file;
LED onset at t = 0 (i1 activation and control differ in stroke amplitude only from 5 to 10 ms after
onset); magnetic pulse near 15 ms (roll rate of perturbation movies separates from free flight from
15 to 20 ms); roll sign (quasi-steady roll torque against measured roll acceleration); duplicate
recordings; group counts against the paper's legends; frame counts of the videos from their
headers.

Two outcomes rest on one reading each: Figure 3 supplement 2 on the absolute 5e-10 N m threshold
applied to a quasi-steady model that carries half the fly's weight, and Figure 4K-P on roll torque
at one contrast reading of the average wingbeats.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/ludlow-2026-01.yaml`](../../attempts/ludlow-2026-01.yaml).

- `reproduce_ludlow_2026.ipynb`: the analysis. It takes 15 to 33 minutes, most of it
  streaming the files.
- `roll.py`: loading, wingbeat segmentation and measures, the roll controller fit and the
  quasi-steady model of the paper's code. Other notebooks on this dandiset can import it.
