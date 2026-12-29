# wickramasuriya-2019

Tests Wickramasuriya, Amin and Faghih (2019), doi:10.3389/fnins.2019.00780, on PhysioNet noneeg
1.0.0 (doi:10.13026/c26q2z), the only published version. The notebooks stream the WFDB records
with `wfdb` and check every file they read against the version's SHA256SUMS.txt. `scr.py` holds
the loading, cvxEDA, the FOCUSS+ and GCV-FOCUSS+ deconvolution with the interior-point fit of
the rise and decay times, and the arousal state-space model with the High Arousal Index; its
docstring says where each parameter comes from.

Outcomes, from `reproduce_wickramasuriya_2019.ipynb`: reproduced are table1-participants,
table2-goodness-of-fit, fig4-participant1, 3, 4, 5 and 6, fig4-cognitive-above-emotional and
fig4-state-follows-hai; partially reproduced are table2-time-constants and
table3-simulated-recovery (both change with the random seed) and fig4-participant2;
table2-impulse-counts is not reproduced (38 to 54 impulses against the paper's 8 to 35).

All but the first rest on two things. The paper does not give p of its lp penalty or FOCUSS+'s
lambda_max; p = 0.5 and an amplitude-dependent lambda_max are assumed, chosen on simulated data
with known impulses by the check the paper reports in its Table 3. The paper does give the order
of the steps, FOCUSS+ once per start and then GCV-FOCUSS+ (Methods 1.2.2), and the main notebook
departs from it by using FOCUSS+ in every round, because in the paper's order this implementation
passes at most 4 of 12 simulated cases.

`paper_order.ipynb` runs Tables 2 and 3 and Figure 4 in the paper's order, at p = 0.5 and p = 1. Three
outcomes differ there, and the record proposes them for a third verification round:
table2-time-constants not reproduced (0 to 5 of 12 values within 10% in every run),
table3-simulated-recovery not reproduced (every draw), and table2-impulse-counts partially
reproduced (the paper's ranking holds under the claim's seed, not under every seed). The Figure 4
outcomes are the same at p = 0.5; at p = 1 those of participants 5 and 6 are partial.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: 20 subjects with an 8 Hz EDA channel each; the eight annotations in
the order the project page describes in every record; the period durations; the subject
information in the headers agreeing with subjectinfo.csv; no duplicate recordings (pairwise
correlation of the EDA and of its first differences); the annotations on the signals' clock,
shown by the accelerometer moving more in the annotated physical stress than in the relaxations
(median ratio 5.98 with true labels, at most 1.57 with labels shifted by 2 or 4 min). By that ratio
subjects 5 (participant 2) and 20 show no contrast (0.96 and 0.98); the median SD of 5 s pieces, which
measures sustained movement, is largest with the true labels in all 20 subjects. The annotation files
of subjects 9 (participant 4) and 13 are byte-identical, which is unremarkable because onsets differ
between subjects only by whole seconds. Findings:
the EDA unit is "NU" in the headers; the instruction period shares the "EmotionalStress" label
and the counting and Stroop tasks share one annotation; two subjects have emotional periods of
about 10 min.
