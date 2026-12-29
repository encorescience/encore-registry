# wickramasuriya-2019

Tests Wickramasuriya, Amin and Faghih (2019), doi:10.3389/fnins.2019.00780, on PhysioNet noneeg
1.0.0 (doi:10.13026/c26q2z), the only published version. The notebook streams the WFDB records
with `wfdb` and checks every file it reads against the version's SHA256SUMS.txt. `scr.py` holds
the loading, cvxEDA, the FOCUSS+ and GCV-FOCUSS+ deconvolution with the interior-point fit of
the rise and decay times, and the arousal state-space model with the High Arousal Index; its
docstring says where each parameter comes from.

Outcomes: reproduced are table1-participants, table2-goodness-of-fit, fig4-participant1, 3, 4, 5 and
6, fig4-cognitive-above-emotional and fig4-state-follows-hai; partially reproduced are
table2-time-constants and table3-simulated-recovery (both change with the random seed) and
fig4-participant2; table2-impulse-counts is not reproduced (38 to 54 impulses against the paper's 8
to 35). All but the first rest on settings of the sparse recovery the paper does not give (p of the
lp penalty, how FOCUSS+ is used, its lambda_max). They were chosen on simulated data with known
impulses, by the check the paper reports in its Table 3; the notebook shows the other settings.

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
