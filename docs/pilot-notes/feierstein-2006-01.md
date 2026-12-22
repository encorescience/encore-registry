# feierstein-2006, Feierstein et al. 2006

Twenty-four claims reproduced on the dataset, eight partially reproduced, three
not reproduced and four blocked, all four for missing data. Fifteen outcomes
rest on an assumption, most of them on one reading of a detail the paper leaves
open where another reading fails, and three (`epoch-modulation`,
`modulation-across-epochs` and `choice-probability-few`) change with the random
seed. The first verification round agreed with 37 of the 39 outcomes and gave
`modulation-across-epochs` as partially reproduced where the record had
reproduced, and `fig3b-stimulus-selective` as not reproduced where it had
partially reproduced; the author kept both. The second round agreed with all 39,
those two included, and nothing was proposed after it, so there was no third
round. CRCNS gives the dataset no version, and it is recorded as `unversioned`.
The paper, Feierstein, Quirk, Uchida, Sosulski and Mainen (Neuron 51:495-507),
records single units with tetrodes in the left orbitofrontal cortex of five rats
that sample an odor at a central port and go to a left or right goal port for
water, and reports that few units are selective for the odor, that 41% are
selective for the direction of movement, more than for the odor or the outcome,
and 35% for the goal port, that this selectivity follows the choice and not the
odor, and that units combine the goal with the outcome of the trial. The claims
were written from the version of record and its supplement; the paper links no
code. The direction claims reproduce: 41.7% of units are selective for
direction, with every reading and seed inside the tolerance, evenly for left and
right (51.2% left), 54.0% are tuned in the response or the outcome epoch, and 48
of 49 units significant on both correct and error trials reverse their odor
preference between them. Speed tuning (31.6% against 34.4%), the lack of a
relation to choice bias and the selectivity on the return movement (17.9%
against 19%, only in the 250 ms before the poke) reproduce too, and location
selectivity does at 31.5% against 35%, inside the tolerance by less than one
unit. That past choices add nothing (2.83% of units against 3.6%) holds only
with an intercept, which the printed equations lack, and an SEM over ten.
Stimulus selectivity is present but weaker, 11.5% against 14.5%. In
multiple-odor sessions 22.7% of units separate odors of one side where the paper
has 3.5%; nearly all come from P9 (25 of 75), while T5 gives 2 of 44, and the
files hold 119 such units where the paper has 57. Outcome selectivity reproduces
at 30.3% against 29%, and more units prefer omission than water (94 against 55),
but the mean preference is -0.083 against -0.21. Location and outcome are
combined more often than reported: 40.0% of location-selective units are
selective for the outcome against 30%, and 46.2% of outcome-selective units for
location against 34%. The first depends on where the outcome epoch of error
trials starts: with the 0.5 s the claims file fixes it fails, with the files'
own delay it is 30.4%, though in the sessions where 0.5 s fits it is still
35.5%; the second fails with the files' delay as well. Four of the seven example
panels were found. The unit counts and narrow-spiking share, the recording
sites, the depth claim and the water calibration are blocked, as the files hold
no spike widths, histology, depths or calibration weights. Round 1 found that
the error-trial window and a selection of trials that follow a goal port entry
had not been run on every claim they bear on, that the mean choice probability
had no chance level and that the accuracy claim rests on a mixed reading; in
reply these variants were run, the chance level came out at 0.543 against the
observed 0.562, and the test of odor modulation within a side was corrected from
3 of 15 to 4 of 15 units. Round 2 found sentences the outputs did not support,
among them that five example panels were found and that the short water delays
explain the weaker omission preference, which were corrected, and three missing
assumption flags, which were added with two more. No outcome changed in either
round, and no question went to a reader. The author's run took from 12:37 to
13:14 UTC, and the notebook ran in 78 s at first and 161 s at the end. One draft
cell failed because P5/08_23_04b was misclassified, which was fixed, and an
early `pip install` failed on a read-only path, so a separate environment was
used.

Two pairs of units recorded in the same session share most of their spikes, and
nothing in the files says so (critical): in T5/07_16_03b, 94% of the 40138
spikes of Sc2_2 lie within 0.5 ms of a spike of Sc2_1, and in N1/040706, 87% of
the 36383 spikes of Sc4_1 lie within 0.5 ms of a spike of Sc5_1, on another
tetrode. The smaller unit of each pair was left out, which leaves 520. The files
hold 522 units where the paper recorded 598 and analysed 544, with no spike
width, waveform, isolation distance or electrode depth, so the missing units
cannot be named and the narrow-spiking ones cannot be left out (major). In 24 of
66 sessions the odor and the water came about 0.1 s after port entry, where the
paper gives a random delay of 0.2 to 0.5 s, and MaxWaterDelay is 0; neither the
description nor the paper mentions it, and it decides where the outcome epoch of
an error trial starts (major). P5/08_23_04b (6 units, 52 trials) has no port
events and no choices (major). The 119 analysed units from sessions with four or
six odors compare with 57 in the paper, and the six-odor sessions of T5 present
all six odors from the start, where the paper describes an opening block of two
(major). The description says that P5 had a second pair of odors later in each
session, but no variable marks those trials, and they may have been removed
already (major). Five mixture sessions of W1 use 80/20 mixtures and N1/040701c a
50/50 mixture, neither of which the paper lists; N1/040701c has no error trial,
all 149 choices with a right side being correct, where the other 21 sessions of
N1 have 6.4 to 16.1% errors; TrialStart is out of order for 11 trials in nine
sessions; and the units and reference of the times are not described (all
minor). In the paper, the trial counts printed in Figures 3A and 9A match a
session exactly only when trials that do not follow a trial with a goal port
entry are left out, a selection it does not describe. It also disagrees with
itself in four places: 8 of 221 units with past choices in the best model
against about 18 in Figure 7B, 40 against 36 units selective for both location
and outcome, 598 units less 8% giving about 550 and not 544, and 62 to 452
trials per session in the Results against 250 to 400 in the Experimental
Procedures. The questions put to the paper's authors are whether that selection
of trials was used in every analysis, which maximum delay was used for error
trials in the sessions with short delays, how accuracy was scored in six-odor
sessions, whether the regression had an intercept and how its SEM was computed,
which units make up the 57, 39, 36 and 463 and which window measures the return
movement, and which denominators, trials, blocks and sides were used for five
more outcomes.

The author's points on the protocol: it does not say when a value outside the
tolerance is partially and when not reproduced if the criterion is silent; a
named reading can have no meaning in some sessions, as the two-odor block has
none in sessions without one, and the choice was treated as an assumption; no
rule covers a criterion that the files contradict, as with the 0.5 s delay in 24
sessions, and the criterion was kept with the files' value as a variant; when
any reading may match, different readings can match under different seeds, and
each seed was judged over all readings; `measured` is not defined when no
reading matches, and the first one listed was recorded; several claims share a
selection, and the seed of the claim that defines it was used; an unversioned
dataset has no most recent published version, and `unversioned`, the DOI and the
MD5 were recorded; the rule on duplicated recordings does not cover two units
that share spikes within a session, and it was applied to them; and it does not
say whether findings about the paper need a cell.
