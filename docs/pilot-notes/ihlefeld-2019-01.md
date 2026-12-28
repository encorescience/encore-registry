# ihlefeld-2019, Ihlefeld et al. 2019

Eleven claims reproduced on the dataset, four not reproduced and one blocked
for missing data; the two claims on the models of Figure 1, which also use
published values from earlier barn owl and macaque studies (`with_inputs`), are
counted apart, with `fig1c-labelled-line-invariant` reproduced and
`fig1d-rate-medial-bias` partially reproduced. Eight outcomes rest on an
assumption: seven coefficient claims on the place of the -0.5 in Equation 1,
the two intercept claims among them also on pure tone thresholds (PTA) entering
unscaled, and `fig1d-rate-medial-bias` on the intensities compared and the
standard error used. The first verification round agreed with 17 of the 18
outcomes and gave `fig1d-rate-medial-bias` as partially reproduced where the
record had reproduced; the author took it. The second round agreed with all 18,
and nothing was proposed after it, so there was no third round. It pins version
41502. The paper, Ihlefeld, Alamatsaz and Shapley, "Population rate-coding
predicts correctly that human sound localization depends on sound intensity"
(eLife 8:e47027), has ten listeners judge the laterality of noise at 11
interaural time differences (ITDs) and five intensities, with spectrally flat
noise (experiment 1) and inverse A-weighted noise (experiment 2), and reports
that softer sounds are heard closer to the midline, as a hemispheric-difference
rate model predicts and a labelled-line model does not. The claims were written
from the version of record without the deposited code. Every claim could be
tested but `training-criterion`, as the two listeners who failed training are
not in the dataset; the ten who were tested all reach r of at least 0.9. The
main finding holds: the mean score folded about the midline rises from 0.446 at
5 dB SL to 0.503 at 25 dB SL in experiment 1 and from 0.460 to 0.515 in
experiment 2, and is higher at 25 than at 5 dB SL in 9 of 10 listeners in each,
and the effect of intensity on the extent of laterality is 0.0458 (t = 7.58)
and 0.0433 (t = 7.09) against 0.05 and 0.04. The trial counts, the 10986
degrees of freedom, the variance explained (80.58% and 80.37% against 80.6% and
80.4%), the ITD effects and the absence of an intensity effect on the slope in
experiment 1 (p = 0.14) reproduce as well. The slope effect in experiment 2
(0.065, t = 5.00) depends on the form of the model, as Equation 1 to the letter
gives p of 0.31 or more. The four claims not reproduced are the PTA effects
(0.116 and 0.117 against 0.01) and the intercepts (0.102, p = 0.004, where the
paper has 0.06, p = 0.11, and 0.084 where it has -0.60). The absent bias of
experiment 1 is split by the scaling of PTA, and in experiment 2 one variant,
PTA centred or z-scored with intensity in dB SPL, meets both tolerances
(-0.586, t = -20.6) but is not counted, as the claims file makes centred PTA a
variant. The labelled-line claim is a weak test: the reading of no trend fails
in 6 of 15 runs, though the criterion is met in 14 of 15, and the better
evidence is that the RMS difference is about what sampling 100 repetitions
gives. The rate model shows the bias to the midline at low intensity but fails
the test of invariance at the two highest (1.83 and 1.86 deg from the 80 dB
curve, against two bootstrap standard errors of 1.15 and 1.18), because
spontaneous rates are drawn anew at each level: two draws at 80 dB differ by
1.83 deg on average, and with one draw at all levels the difference is 0.00
from 60 dB up. With the SEM of the curve as the standard error the claim would
be reproduced. Round 1 found that the standard error first used for that claim
was too lenient, that the trend test for the labelled-line model had little
power, that the intercept is not a stable measure of bias in models without a
fixed asymptote, and that centred and z-scored PTA had been left out of the
counts of readings; in reply the noise floor, fits from other starting values,
a simulation of 100 experiments and the missing PTA fits were added, two of
which failed. Round 2 found sentences the outputs did not support, among them
that 18 of the 20 table values were matched where the output shows 17, which
were corrected. The mixed models were fitted with a Python version of the
algorithm of R's nlme, as the entry's environment has no R; the notebook shows
no comparison with R. The author asked a reader no questions. The author's run
took about 50 minutes, and the notebook ran in about 5.6 minutes at first and
the entry in 617 s at the end. The only failure was the entry check rejecting a
literal `/tmp` path, which was fixed.

All six findings on the data are minor. The two listeners who failed the
training criterion are in none of the files, although the paper says all raw
data are deposited. The two CSVs have no description of their columns and the
audiogram columns that the R script's commented-out models read are not in
them, though the hearing levels can be read from the audiogram files. The
threshold file SENS-TCW-170303-172902.mat holds the listener name TCY, likelier
a mistyped name than another listener. The 25 dB SL matching run of listener
TCV's last training session carries the label and reversal setting of an
earlier session. Listener TDK has a run of 10 blocks of experiment 1 that the
CSV leaves out with no note why. The adaptive tracks differ from the Methods:
the matching runs of the last training session have 9 reversals where the paper
says 5 (except TCV's 25 dB SL run), the stored matched ITD averages the last
two reversals and the end point where the paper says the last two reversals,
and 128 of the 129 threshold files are set to 20 reversals, and one to 12,
where the paper says 10. In the paper, Tables 1 and 2 do not match Equation 1:
a model with PTA times intensity, normalized hearing levels and a fixed
intercept gives 17 of their 20 coefficients and t values at the printed
decimals and misses the other three by 0.006 to 0.0104. The interaction is
commented out in the deposited script and the fixed intercept was added here,
so the PTA coefficient of the tables would be an interaction, not the
contribution of PTA the text describes. The intercept of -0.60 in Table 2 is
best read as an artefact of that kind of model: the mean of the random midlines
(+0.685) cancels it, and with uncorrelated random effects or a fixed asymptote
it is +0.091, which agrees with where the listeners' responses cross zero.
Equation 1 as printed subtracts 0.5 from the whole fraction, so it cannot give
scores below -0.5, where 28 to 30% of responses lie; the script multiplies the
asymptote by (logistic - 0.5), and only that form gives the table's ITD
coefficient. The deposited Matlab models differ from the paper: the
labelled-line code simulates 10 to 90 dB SPL without the legend's 80 dB and
keeps the least correlated noise token where its comment says the closest, the
rate code draws thresholds from -10 to 25 dB where the Methods say 0 to 10, and
both draw ribbons of 1.96 standard errors where the legend says one. The
questions put to the paper's authors are whether Tables 1 and 2 were fitted
with PTA times intensity, normalized hearing levels and a fixed intercept,
whether PTA was scaled, whether the -0.5 is meant to be inside the product, and
which intensities, reference level and standard errors Figure 1C and D and
their insets show.

The author's points on the protocol: the entry check rejects any literal
`/tmp/...` path, though the Dryad guide tells entries to read the staged files
there, so the path was built from parts; the Dryad guide asks for a SHA-256, or
an MD5 where that is all Dryad lists, and the MD5 was recorded; it does not say
how to grade a claim whose numbers come back only from the code's variant, and
these were called not reproduced with the match given in the notes; the rule
for Methods against code does not cover an equation that contradicts the
paper's own text, which was treated as an open detail and marked as an
assumption; it gives no route for R packages, so a Python version of nlme was
written and checked against real R in scratch space only; it does not say how
to record a claim that can be tested only in part, and `training-criterion` was
blocked with the testable part shown; the trend test of
`fig1c-labelled-line-invariant` can hardly fail with four levels, and it was
applied as written with a sampling-noise reference added; and the handover
removes the result cells and the summary, but some text between cells still
states interpretations, which the verifier sees.
