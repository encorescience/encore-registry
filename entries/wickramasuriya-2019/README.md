# wickramasuriya-2019

Tests Wickramasuriya, Amin and Faghih (2019), doi:10.3389/fnins.2019.00780, on PhysioNet noneeg
1.0.0 (doi:10.13026/c26q2z), the only published version. The notebooks stream the WFDB records
with `wfdb` and check every file they read against the version's SHA256SUMS.txt. `scr.py` holds
the loading, cvxEDA, the FOCUSS+ and GCV-FOCUSS+ deconvolution with the interior-point fit of
the rise and decay times, and the arousal state-space model with the High Arousal Index; its
docstring says where each parameter comes from.

Of the 13 claims, 9 are reproduced, 2 partially reproduced and 2 not reproduced.

- Reproduced: table1-participants, table2-goodness-of-fit, fig4-participant1, 3, 4, 5 and 6,
  fig4-cognitive-above-emotional and fig4-state-follows-hai (`reproduce_wickramasuriya_2019.ipynb`).
- Partially reproduced: fig4-participant2 (same notebook), and table2-impulse-counts
  (`paper_order.ipynb`). The latter agrees with the paper on which participants have the fewest and
  the most impulses, not on the counts, which are 1.6 to 10.1 times the paper's, and the ranking does
  not hold under every random seed.
- Not reproduced (`paper_order.ipynb`): table2-time-constants (0 to 5 of 12 values within 10% in
  every run) and table3-simulated-recovery (one of three parts holds, in every draw).

All but the first rest on assumed settings. The paper does not give p of its lp penalty or FOCUSS+'s
lambda_max; p = 0.5 and an amplitude-dependent lambda_max are assumed, chosen on simulated data
with known impulses by the check the paper reports in its Table 3. p = 1 is run too.

The two notebooks differ in the order of the steps. The paper uses FOCUSS+ once per start and then
GCV-FOCUSS+ (Methods 1.2.2, last paragraph). `paper_order.ipynb` follows this and decides the three
Table 2 and 3 claims named above, as the third verification round agreed. The main notebook departs
from it by using FOCUSS+ in every round, because in the paper's order this implementation passes at
most 4 of 12 simulated cases; both outcomes of not reproduced may therefore belong to the
implementation. With FOCUSS+ in every round the three claims would be partially reproduced (time
constants, simulated recovery) and not reproduced (impulse counts). The Figure 4 outcomes, from the main notebook,
are the same in the paper's order at p = 0.5; at p = 1 those of participants 5 and 6 are partial.

Two choices were not tested: GCV-FOCUSS+ stops after at most 30 steps in the later rounds of the
paper's order (the paper says "until convergence"), and impulses below 0.01 are removed in every
round (the paper says "finally"). The z-scored cvxEDA input and a later counting segment were run
only with FOCUSS+ in every round.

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
