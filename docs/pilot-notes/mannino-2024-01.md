# mannino-2024, Mannino et al. 2024

Eight claims reproduced on the dataset, six partially, nine not reproduced and
two blocked for missing data; the seven claims that also use numbers printed in
the paper or its supplement (`with_inputs`: the power analysis, the five
simulation claims and the comparison with published EEG values) are counted
apart, with three reproduced and four partially reproduced. Eleven outcomes
rest on an assumption, most on the form of the spline, the negative-binomial
form and the family of Tukey's adjustment, which the paper does not state, and
six, the power analysis and the simulation claims, change with the random seed.
The first verification round agreed with 30 of the 32 outcomes and gave
`fig5-bout-effect-sizes` as not reproduced and `fig7b-equal-mixed-sex-model` as
partially reproduced where the record had partially reproduced and reproduced;
the author took the first and kept the second, as its criterion has no partial
class. The second round agreed with 31 outright and accepted `fig7b` as what
the criterion gives, with its reservation about the evidence recorded, and
nothing was proposed after it, so there was no third round. It pins version
349471; version 314006 holds the same files. The paper, Mannino et al., "The
importance of including both sexes in preclinical sleep studies and analyses"
(Scientific Reports, doi:10.1038/s41598-024-70996-1), records 140 male and 127
female C57BL/6J mice in 17 single-sex cohorts for 48 h in piezoelectric cages,
and reports with mixed models that females have less total sleep and NREM and
more REM-like sleep and WAKE than males, with sex differences in bout length,
little variation between cohorts and no difference between days, and in a
simulation that a mixed sex analysis misses a treatment effect limited to
females. The claims were written from the version of record and its supplement
without main Figures 1 to 8, and the only code the paper gives is the R script
of the power analysis. The daily differences in total sleep (p = 0.0003 and
0.0028), NREM (p = 3e-8 and 1e-8) and WAKE (p = 0.0022 and 0.0019) reproduce on
both days under every reading, as do the light and dark means of Table S2.1 and
the absence of a sex by day interaction in Table 1, though that test does not
show that days are alike within a sex: the direct contrast of daily minutes is
significant in 5 of 8 cases. Daily REM-like sleep is higher in females (ratio
1.13 and 1.17) but not significantly (p = 0.53 and 0.41), and none of the 24
light-period tests of its hourly percentage is significant. The hourly patterns
of total sleep (14 of 28 tests, exactly the half the rule asks for) and NREM
(34 of 48) are partial, that of WAKE (13 of 30) is not reproduced, and 1 to 12
cohorts per state have an intercept that differs from zero where the paper has
one or none. The Methods describe random intercepts for animals nested in
cohorts, and the claims are judged on that model, but the paper's twelve Table
1 p-values are matched within 0.01 by a model with intercepts for animals only
and with bout lengths of 0 kept, which also gives the printed effect sizes of
1.72 to 2.23 for daily REM-like sleep. Under it, with Tukey's adjustment over
the two sexes only, the hourly NREM, total sleep bout, NREM bout and REM-like
bout patterns would reproduce, so those failures mainly reflect the cohort term
and the zero-length bouts; a nesting written the wrong way round gives the same
p-values and may be the explanation. WAKE bout length fails for another reason,
as females have the shorter bouts in 10 of the 20 tests where the paper has
them longer, under every fit. `fig3-daily-effect-sizes` reproduces under one
reading only, and its contrast between REM-like sleep and the other states
comes from dividing by a dispersion parameter: Cohen's d of the observed
minutes is 0.22 and 0.28 for REM-like sleep and 0.74 to 1.11 for the others.
The power analysis reproduces with the script's own seed and under none of the
claim's five, and the mixed sex model with equal groups misses the effect in
48.9% of 5000 simulated datasets. The validation of the piezo scoring against
EEG/EMG is blocked. Round 1 found that the criterion model is probably not the
one the paper ran, that the REM-like bout fits are degenerate without the
zeros, and that the days in cohorts 1 to 3 are not simply swapped; in reply the
reversed nesting, an AICc knot selection and fits with those days put right
were added, and three questions went to a reader in
`questions/mannino-2024.yaml` (whether zero-length bouts are kept, whether "d
≤" values are upper bounds, and whether Table 1 should test days within each
sex). Round 2 found sentences the outputs did not support, among them that the
WAKE bout failure does not come from different data, which were corrected. The
author's session ran from 16:10 to 16:53 UTC, and the notebook ran in 12
minutes at first and 26 at the end. The first entry check failed on the `.R`
helpers, which was fixed.

In cohorts 1, 2 and 3 (47 of the 140 males) the total sleep columns and the
NREM, REM and WAKE columns of the same row are from different days (critical):
total sleep under Timepoint B equals 100 - WAKE under Timepoint A at every hour
in cohort 1 and from ZT 6 on in cohorts 2 and 3, the two sets agree in the same
row in 3% of hours against 96 to 100% in the other cohorts, and in cohorts 10
and 11 the ZT 0 hours of the two days are exchanged. Nothing in the files says
so, and the data do not show which set has the wrong day. With the days put
right the day effect on males' total sleep goes from p = 0.48 to 0.011, while
the outcomes on sex differences do not change under the adopted reading. The
total sleep bout lengths of cohort 4 (16 males) average 624 s against 106 to
141 s in the other 16 cohorts, with ordinary percentages (major); the paper
reports this as a strong positive effect of the cohort, and the similarity of
the sexes at ZT 12 to 16 depends on it. REM-like sleep differs by a factor of
2.6 to 2.9 between cohorts of the same sex: cohorts 1, 2, 3, 10, 11 and 12 have
119 to 170 minutes a day and the other eleven 51 to 69, with nothing in the
files to say whether they were scored in another way (major). The cohort labels
are 1 to 7 and 10 to 19, so the cohort 8 the paper names is absent, and may be
cohort 10; LD Cycle says L in three rows at ZT 12, which is dark; the decimal
columns store percentages of 0 and 0.06 as 0.001 and 100 as 0.9999, and hours
without a bout are stored as a bout length of 0 (260 rows for total sleep, 481
for NREM, 492 for REM), neither of which the README mentions; and the EEG/EMG
validation recordings are not deposited (all minor). In the paper, the power
analysis uses as totals sample sizes that `betapower()` draws for each group,
so for the 270 animals targeted the script's power is about 0.6 for NREM and
0.5 for WAKE, not 0.90 and 0.83; the unequal simulation has 200 animals in the
Methods and 150 in the legends, and with either size the result of Figure 8A
occurs in fewer than 1% of datasets, about 2 to 4% with Tukey's adjustment; the
bias printed as 25.00% and 12.50% equals the bias in minutes; and repeating the
AICc selection on the deposited data gives six interior knots for all four
percentages and two to seven for the bout lengths, not the three and five the
paper states. The questions put to the paper's authors are which random effects
and rows the models had, which spline, negative-binomial form, Tukey family and
handling of zeros were used, what d was divided by, how the knots were
selected, and which seed, number of datasets, group sizes and variances the
simulation used.

The author's points on the protocol: it has no way to lock software that is not
Python, and R was pinned through conda-forge and built at run time;
`entry.yaml` and the handover take only `.py` helpers, so the R scripts are
printed in the notebook and were copied by hand; the check rejects local paths
though the Dryad files are staged under `/tmp`; it does not say whether
agreement with the paper's printed results may decide a reading, as Table 1 did
here; it does not cover printed results that imply a model contradicting the
Methods, and the Methods were followed with the other model as a variant; the
claims file drops zero-length bouts as standard though that changes outcomes;
the order of sources does not rank legends against the Methods, and the Methods
were put first; `measured` cannot hold an undefined value; and where a script's
own seed and the claim's seeds differ, the script's decided for the power
analysis, as the criterion says.
