# cavanagh-2021, Cavanagh et al. 2021

Thirty-three claims reproduced on the dataset, one partially and four not
reproduced, and three are blocked, two as `other` and one for missing data.
Thirteen outcomes rest on an assumption: twelve on human EEG, that the blink
components to remove are those matching the vertical eye channel, as the
authors' lists are not deposited, and `cpt-mouse-behavior-difficulty`, on type
III sums of squares. The first verification round agreed with 39 of the 41
outcomes and gave `cpt-mouse-theta-no-difficulty` and
`cpt-theta-no-sex-effect`, which the record had as blocked, as reproduced; the
author took both, the second for humans only. The second round agreed with all
41, with `prbt-human-regression-breakpoint-not-time` only by the letter of its
criterion; the author then proposed changing that claim to partially
reproduced, and a third round reviewed it and did not agree, so it stays
reproduced, marked seed sensitive, with the proposal kept as a record of the
disagreement. It pins version 1.0.0, the only snapshot. The paper, Cavanagh et
al. (Translational Psychiatry, doi:10.1038/s41398-021-01562-w), records EEG in
healthy adults and dura leads in mice on the same three tasks, a progressive
ratio breakpoint task (PRBT), a probabilistic learning task (PLT) and a
five-choice continuous performance task (5C-CPT), and reports that posterior
alpha power is higher late than early in the PRBT and frontal delta power
higher after low than high probability rewards in both species, and that
frontal theta power before the response rises with difficulty in humans only.
The claims were written from the version of record and the supplement, without
the main figure images and without the Matlab code, which is deposited with the
data and which the author then used to settle open details. The mouse
pre-training claim is blocked because its data are absent, the mouse target
against nontarget theta claim because only 2 of 18 mice have the 30 epochs per
condition the paper requires, and the comparison of mice with breakpoints of
four and seven because no mouse has a breakpoint of four by the Methods. Late
alpha exceeds early by 1.66 dB in humans (t(51) = 6.03) and 4.60 dB in mice (p
= 0.030). The delta effect is 0.49 dB in humans (p = 0.031), in the paper's
sample of 18, but holds at the minimum of 20 epochs and at none of the seven
others tried; in mice it is 0.53 dB (p = 0.027) with each condition's own
baseline and -0.04 dB (p = 0.89) with one baseline for both. Human theta before
hits is 0.56 dB higher for hard targets (t(54) = 6.25), and hard and easy hits
do not differ significantly in 9 mice (p = 0.24). The human alpha change does
not correlate with the breakpoint (rho = -0.088 against -0.28), and time on the
task does (rho = 0.645 against -0.15). The mouse breakpoint is 23.77 by the
Methods against about 4, and the second mouse cohort chose the better option on
67.1% of trials against around 80%. The partial claim is
`cpt-human-fa-bias-unchanged`, as false alarms rise from 1.5% to 7.0% with
difficulty while the bias does not change. In the regression, adding the
breakpoint gives p = 0.0499 and 0.0480 in the run the verifier read and 0.0518
and 0.0515 in the author's, because the component analysis reaches different
solutions on different machines; over both runs 6 of 12 solutions reproduce the
claim and 6 are partial, so a run of the notebook can print either outcome.
Round 1 found that the evidence for the baselines was not shown, that the human
delta sample of 20 was unexplained and that the epoch rejection in the second
mouse cohort had no source; in reply the code lines were printed, the code's
own trial rule gave the paper's 18 people, and a wrong account of the mouse
theta baseline was corrected. Round 2 found sentences the outputs did not
support, and the author corrected them along with a round-1 statement that the
component analysis tolerance was fixed before the new values were seen. The
author asked a reader no questions. The notebook took about 32 minutes at
first, and the clean run of the two final notebooks 35 and 37 minutes; in the
round-2 revision the clean run of the whole entry hit the 2-hour limit without
output, probably from a deadlock in Python's process pool, which was replaced.

In the authors' table `code/UH2DATA.xlsx`, sheet ForCorrelation, the alpha and
seconds columns are in the order of file names and the breakpoints in the order
of the IDs, so each row joins the measures of two people (critical): as
deposited it gives the paper's two correlations with the breakpoint and its
regression, and realigned the correlations are 0.002 and 0.539. Two mouse
sessions are deposited twice, one under another day number and one under
another date (critical). In 13 other mouse files single epochs are deposited
several times under events that exclude each other, up to 30 times in
LEC4_3.0_PSD_D5_05252018.mat (critical); leaving the repeats out changes the
mouse delta effect from 0.64 to 0.53 dB. In several mice a lead reaches the
largest value of the files in nearly every epoch, among them the frontal lead
of all the LEC2 females, and without these leads the sex difference in
punishment theta is not significant (major). The human false alarm rates in the
same workbook amount to about 11 false alarms where the triggers hold 81, and
the paper's finding of no change in false alarms comes from them (major; the
round-2 verifier would have rated it critical, and the author kept it because a
second sheet of the workbook shows the rates are in doubt). The PLT has four
blocks of 50 trials, one of them at 50%, where the paper describes three of 80
(major). Two mice lack the false alarm events in 12 of the 116 5C-CPT files,
sub-001, sub-002 and sub-003 have almost no 1 s markers and no level displays
in the PRBT, the mouse data are not described, with the sexes of the first
cohort only in comments of the code, and the pre-training data are missing
although the paper says all data are available (all major). The timing of the
human 5C-CPT differs from the paper, group LEC2 had response windows of 2 and 4
s where the paper gives 1.5 and 3 s, and many event codes have no name (all
minor). In the paper's code, the mouse breakpoint of about 4 comes from
matching the number of stimuli to the cumulative number of touches, the 80%
accuracy from leaving out the unrewarded choices of the 50% option, and the
baseline is shared by all trials in humans but taken per condition in the mouse
PLT, which the paper does not say. The mouse 5C-CPT code does not apply the
30-epoch rule, which only one of the paper's 11 mice meets, and the second
cohort's delta difference is 0.63 dB with an epoch rejection the paper does not
mention and -1.32 dB without it. Some effect sizes in Table 2 do not fit its
degrees of freedom. The questions put to the paper's authors are which
components were removed from each recording, what the column Seconds counts,
whether the Methods or the code define the mouse breakpoint, whether the
baselines were intended, and why certain mice and the person with ID 38 were
left out.

The author's points on the protocol: it does not say whether code deposited
with the data counts as the paper's code, and it was treated as such; it is
unclear whether details only the code settles need `assumed: true`, and only
choices that neither the paper nor the code fixes were marked; it does not
cover criterion readings that disagree while the code uses a third, as for the
human bias, where the code's was used and all three reported; the rule that
blocks a claim depending on a blocked one conflicts with a criterion that
allows an outcome for one species; the only block reason that fits too few
units under the paper's own rule is `other`; it does not say whether duplicated
data should be removed for the main result, and they were removed with the
result with them kept shown; there is no finding kind for wrong or duplicated
signals, and `other` was used; the texts of findings can reveal outcomes to the
first verifier, as `handover` strips only the result cells and the summary; the
five-seed rule does not cover a solver that stops at a tolerance and so differs
slightly between environments; and any edit to the notebook forces a full
rerun, 32 minutes each time.
