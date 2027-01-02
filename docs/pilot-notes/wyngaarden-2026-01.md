# wyngaarden-2026, Wyngaarden et al. 2026

Nine claims reproduced on the dataset, one partially and two not reproduced; the
fourteen claims that also use outside brain maps (`with_inputs`), a ventral
striatum mask and for connectivity the network maps of Smith et al. (2009), are
counted apart, with five reproduced, one partially and eight not reproduced.
None is blocked. Six outcomes rest on an assumption about the sample, the runs,
the reaction time floor, the scoring of a questionnaire or the mask. Both
verification rounds agreed with all 26 outcomes and nothing was proposed after
the second, so there was no third round. It pins version 1.1.3. The paper,
Wyngaarden, Nambiar, Dennison, Alloy, Fareri, Jarcho and Smith, "Trait reward
sensitivity and behavioral motivation are associated with connectivity between
the default mode network and the striatum during reward anticipation"
(doi:10.3758/s13415-025-01396-9), has young adults perform a Monetary Incentive
Delay task in the scanner, and reports as its primary finding that reward
sensitivity and behavioral motivation, measured from reaction times, interact in
predicting the connectivity of the default mode network (DMN) with the ventral
striatum. The claims were written from the full text, the supplement and the
authors' code, without images of the main figures. Every claim could be tested,
but the dataset has no processed images, and fMRIPrep and FSL cannot be locked
as Python packages, so the images went through a substitute pipeline in Python
(ANTs, scipy and numpy). The reaction time results match the paper's, with F(4,
180) = 5.022 and the same pairwise p values, in the 46 participants of the
authors' group table; Large Gain against Small Loss (p = 0.0484) is no longer
significant when the floor is 0.01 s or the low-quality runs are left out. The
interaction of reward sensitivity with anticipatory pleasure on motivation
reproduces (t = 2.831 against 2.799), as do its simple slopes. Ventral striatum
activation differs between conditions (F = 24.56 against 30.84) and is lowest
for Neutral, but Large Gain is not significantly above Large Loss (p = 0.248),
so `fig3-vs-large-gain-highest` is partial. None of the three connectivity
interactions reproduces (t = -0.189 for high against low stakes, HS>LS, 0.189
for Large Gain against Neutral, LG>N, and -0.402 for Large Loss against Neutral,
LL>N, where the paper has -2.570, -2.825 and 2.767), nor do their slopes. These
tests have limited sensitivity: a true coefficient of the printed size would
pass the corrected threshold in about 45%, 31% and 9% of samples in the same
order, and the interval for LL>N includes the printed value. The likely reason
for the difference is the order of the rows in the authors' group table,
described below, which also accounts for the correlation of LG>N with reward
sensitivity (r = 0.017, against -0.37 in the code's heatmap).
`teps-subscales-correlated` is partial (r = 0.472 against .55) and
`consummatory-pleasure-main-effect` is not reproduced (p = 0.066 against 0.042),
both because the scale's eight consummatory items were used where the authors'
table sums nine. The effect of very low or very high reward sensitivity on
activation has the printed sign but p = 0.138 (0.092 with the quality measures
of the first run), against 0.023, and that test alone cannot exclude the printed
effect. Round 1 found that registration did not repeat under a fixed seed; the
author then found that the seed had never taken effect, because
`ants.registration` ignores an unknown argument, set it properly and ran the
full sample under five seeds, with the same outcome for every imaging claim.
Round 1 also asked for the intervals of the connectivity coefficients, which
were added. Round 2 found imaging numbers in the text that differed from the
outputs in the third digit; the cause was OpenBLAS, which picks its routines by
processor, and these are now fixed to one type. The author asked a reader no
questions. The first clean run took 39 minutes, a shell command that hung cost
an hour and left time for only that one full run, and the three notebooks took
113 minutes together in the last revision.

The item labels of the BIS/BAS table do not fit its columns, in all five
versions (critical): the sidecar labels columns 1 to 7 as BIS and 8 to 20 as
BAS, while the values follow the order of the published scale without its four
filler items. Summed in that order the BAS items equal the lab's own total for
59 of 59 participants, and by the labels for 11; the alpha of BIS is 0.69
against -0.61. Scores computed from the sidecar are wrong, and neither the
README nor the change log mentions it. The reaction times of the MID task are
not in the events files but in MATLAB logs under `sourcedata` whose fields are
not described, and the condition codes 1 to 5 have no names (major). Two logs
have many implausible reaction times, above 0 and up to 10 ms, in 36 of 50
trials of 1245 run 2 and 33 of 75 trials of 3210 run 1, and 67 of these 69 are
scored as hits, which the README does not mention (major). Five MID runs with
images have an events file without rows (1253, 1282, 3101 and 3122 run 1, and
1286 run 2); the README lists them, and logs hold the trials of the first four
(major). The other findings on the data are minor. The MID runs have 265 volumes
with 50 trials or 398 volumes with 75 trials, where the paper describes runs of
292 volumes, and the dataset does not describe the two versions. The log of 3223
is stored a second time in a nested folder of the same name. In the paper's
code, the columns of a row of the group table (`total_df_n46.xlsx`) do not all
belong to one participant: reward sensitivity is that of the participant named
in the row in 46 of 46 rows, while the condition medians and the newer reaction
time measures are those of a different participant in 46 of 46. For the
z-statistics the evidence is statistical, as they correlate with the values
found here at 0.64 to 0.83, two sets of columns aside, when matched to the
participant of the row's reaction times and at -0.29 to 0.02 when matched to the
row's own. The table as it is gives the printed connectivity interactions
exactly, and with the scores matched they become t = -0.585 (HS>LS), -0.053
(LG>N) and -0.447 (LL>N). The verifier of round 1 found from the table alone
that 29 of the 46 rows hold the reaction time measure of another row. The
table's consummatory score counts item 6, an anticipatory item, as a ninth, and
its connectivity column named LargeLoss appears to hold Small Gain (r = 0.83,
against 0.33 with Large Loss). The questions put to the paper's authors are
whether the order of the rows is as intended, whether item 6 was meant to count
in both subscales, which mask file and threshold were used, why the Methods give
48 participants where the analyses have 46, and which reaction time floor and
runs were intended.

The author's points on the protocol: five full seeds of a 39-minute pipeline do
not fit the time limit, and they were first run for two participants only; it
assumes that a seed makes a run repeatable, which image registration did not do
in the first version; any edit of the text after a run forces a full re-run, so
16 text cells were corrected afterwards and copied into the executed notebook,
whose run stamp then no longer matched; it has no rule for software that cannot
be locked, such as fMRIPrep and FSL, and a Python substitute was used and the
claims were not blocked; it does not settle what to do when the code gives the
printed value but contradicts the scale the Methods name, and the Methods were
followed with the code's version as a variant; listing the id of every file in
the header is impractical for hundreds of files, and they are printed in a
notebook cell, shortened for the per-participant files; and it does not say
whether findings about the paper need a notebook cell, and one was given to the
three that code can show.
