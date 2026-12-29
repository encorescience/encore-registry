# kotrschal-2019, Kotrschal et al. 2019

Seven claims reproduced on the dataset and one partially; none is blocked and
no outcome is marked as resting on an assumption. Both verification rounds
agreed with all eight outcomes, and nothing was proposed after the second, so
there was no third round. It pins version 1, the only version. The paper,
Kotrschal, Corral-Lopez and Kolm, "Large brains, short life: selection on brain
size impacts intrinsic lifespan" (Biology Letters,
doi:10.1098/rsbl.2019.0137), follows guppies from three replicate pairs of
lines selected for large or small relative brain size until they die, and
reports that large-brained fish die earlier, with a hazard of death 1.723 times
as high in a mixed-effects Cox regression, that small-brained fish live 22%
longer, that this is seen in all three replicates and is similar in both sexes,
and that males and females do not differ in lifespan. All of its claims could
be tested. The claims were written from the full text without Figure 1, of
which only the legend was supplied; the paper links no code and names the R
package coxme without a version. The supplied text ends with the supplement's
data sheet, so both readers of the claims saw the individual lifespans, which
the claims file discloses; nothing was computed from them.
`large-brained-higher-death-hazard` is partial: the coefficient is 0.841 (s.e.
0.292, hazard ratio 2.32, p = 0.0040) against 0.544 (s.e. 0.196), and under all
six readings of the random effects and the survival variable it is positive with
p < 0.05 but outside 0.348 to 0.740. A likely explanation is the coding of the
covariates in Table 1: with R's contrast for an ordered factor (-0.707 and
0.707) the main model prints 0.595 (s.e. 0.206), and the paper's hazard ratio of
large to small would be 2.16. This is an inference and does not decide the
outcome. Small-brained fish live 21.99% longer, the only one of four readings
within tolerance, with means of 1044.3 days (s.e. 68.1, n = 31) and 1273.9 days
(s.e. 94.6, n = 27). The large-brained line has the lower mean and median in all
three replicates, though no replicate shows the difference on its own
(Mann-Whitney p = 0.079, 0.350 and 0.167). Sex gives p = 0.785 and its
interaction with selection p = 0.552 (paper 0.56), with standard errors large
enough that a moderate sex difference or a sizeable interaction is not excluded.
The overall mean is 1151.2 days, and the last survivor is a small-brained male
at 1952 days. Round 1 found that the coding behind Table 1 should be presented
as an inference, that the comparison of the Python Cox fits with coxme was
asserted without output, that the individual variance was weakly identified and
that proportional hazards were not checked; in reply coxme 2.2.22 was run in the
notebook from a pinned R environment and gives the same outcome in all 16 fits,
and a profile over the individual variance and a test on scaled Schoenfeld
residuals (p from 0.477 to 0.880 for selection) were added. Round 2 found four
sentences that went further than the outputs, which were corrected or, for the
crash of cox.zph on the coxme fits, backed by a new output that shows a
segmentation fault on all three, so proportional hazards are tested only in
models without random effects. The author asked a reader no questions. The
notebook ran in 18 seconds at first, and the entry in 49 s at the end. No run or
check of the author's session failed.

The key beside the data gives sex as 1 male and 2 female, but the column holds 1
(30 fish) and 0 (28 fish), and code 0 is not defined; it was read as female, and
if the two labels were swapped `last-survivor-small-brained-male` would be
partially reproduced (minor). The IDs run from 2 to 65 with seven numbers between
1 and 65 absent (1, 5, 22, 23, 33, 39, 61); the 58 fish are likely the paper's 60
less the two that jumped out of their tanks, but the file does not say which IDs
were excluded or whether the other five were ever used (minor). In the paper,
Table 1's standard errors (0.196 for selection regime, 0.195 for sex) are smaller
than the 58 deposited fish can give for covariates coded 0 and 1, at least
2 / sqrt(58) = 0.263. A likely reason is that the covariates were coded further
apart, in which case 1.723 is not the hazard ratio of large-brained to
small-brained fish; another is that the model was not fitted to one death per
fish. The Cox model cannot be repeated
exactly from the text: the Methods name replicate nested in brain size as the
random effects while Table 1 also lists replicate and individual, and the coding
of the factors, the use of the census and the version of coxme are not given.
The Abstract says large-brained animals live 22% shorter and the Results that
small-brained animals live 22% longer; the deposited lifespans give 22.0% longer,
which is 18.0% shorter. Three questions are put to the paper's authors: how
regime and sex were coded, how many rows and deaths the model of Table 1 had, and
how the individual random effect was defined.

The author's points on the protocol: the entry tool locks only Python packages,
and the protocol does not say what to do when the paper's method is an R package,
so coxme's method was implemented in Python and recorded as a deviation; it does
not say how to record a check against reference software run outside the
notebook; the paper's text and supplement contain the full data, so the reader
saw the lifespans despite the rule that readers never do; it does not cover an
expected value that may be on a different scale from the criterion's, and the
criterion was applied as written with the other codings as variants; and the
opening of its Author section refers to step 6 for method details where it means
step 1.6.
