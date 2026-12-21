# wickramasuriya-2019

Tests Wickramasuriya, Amin and Faghih (2019), doi:10.3389/fnins.2019.00780, on PhysioNet noneeg
1.0.0 (doi:10.13026/c26q2z), the only published version. The notebook streams the WFDB records
with `wfdb` and checks every file it reads against the version's SHA256SUMS.txt. `scr.py` holds
the loading, cvxEDA, the FOCUSS+ and GCV-FOCUSS+ deconvolution with the interior-point fit of
the rise and decay times, and the arousal state-space model with the High Arousal Index; its
docstring says where each parameter comes from.

Outcomes: table1-participants reproduced; table2-time-constants not reproduced;
table2-impulse-counts partially reproduced; table2-goodness-of-fit reproduced; the Table 3
simulation and the eight Figure 4 claims blocked (`other`), not yet tested. The Table 2 outcomes
are from the first run, which adopted p = 1 for the lp penalty, and rest on choices the paper
does not give (p, the sparse recovery settings, the number of starts).

After the first verification round the notebook was revised: it adopts p = 0.5, with p = 1 as a
reading, adds a check of the deconvolution on synthetic data with known truth, the four further
seeds, the z-scored cvxEDA input as a reading, the Table 3 simulation and the Figure 4 analysis.
The revision has not yet been executed, because PhysioNet did not accept connections from the
runner between 15:00 and 19:00 UTC on 2026-12-21.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: 20 subjects with an 8 Hz EDA channel each; the eight annotations in
the order the project page describes in every record; the period durations; the subject
information in the headers agreeing with subjectinfo.csv; no duplicate recordings (pairwise
correlation of the EDA and of its first differences); the annotations on the signals' clock,
shown by the accelerometer moving more in the annotated physical stress than in the relaxations
(median ratio 5.98 with true labels, at most 1.57 with labels shifted by 2 or 4 min). Findings:
the EDA unit is "NU" in the headers; the instruction period shares the "EmotionalStress" label
and the counting and Stroop tasks share one annotation; two subjects have emotional periods of
about 10 min.
