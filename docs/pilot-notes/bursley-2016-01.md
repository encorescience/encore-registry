# bursley-2016, Bursley et al. 2016

Five claims reproduced on the dataset, one partially and six not reproduced;
one is blocked for missing data. Four outcomes rest on an assumption:
`fig3-encoding-clusters`, that the instruction, bonus and trivia screens are
modelled and that any local maximum counts as a cluster's peak,
`hippocampus-no-discrimination`, on the Harvard-Oxford atlas masks, and the two
claims on classified encoding activity, on the training blocks, the volumes
dropped and the mean removed. Both verification rounds agreed with all 13
outcomes and no change was proposed after the second, so there was no third
round. It pins version 1.0.0. The paper, Bursley, Nestor, Tarr and Creswell,
"Awake, Offline Processing during Associative Learning" (PLOS ONE
11(4):e0127522), scans 35 people who learn names of fictitious animals, and
reports that recall is better after a two-minute vocabulary task than
immediately, that patterns in left DLPFC and precuneus (PrC) tell that task
from an independent vocabulary task, and that encoding activity in left DLPFC
is classified more often as the former, which it takes as reactivation during
offline processing. The claims were written from the version of record; the
paper links no code. All could be tested but the one on vocabulary reaction
times, the image claims on 34 recordings and one functional run. The recall
benefit reproduces (8.73 against 7.94, t(34) = 2.142, p = 0.039), though a
signed-rank test gives p = 0.056; the equal vocabulary accuracy reproduces too. Of
the four encoding clusters left DLPFC and PrC are found; the PrC match is a
local maximum in a cluster of 4,933 voxels and is lost with the affine part of
the normalization alone, and by highest peaks only the claim would not be
reproduced. One of eight Table 1 values is within tolerance. No reading
separates the two vocabulary tasks in left DLPFC (p = 0.325 against 0.023) or
PrC (p = 0.081 against 0.006), but the test has little power, and in PrC two
variants outside the criterion pass, a sphere at the peak found here (p = 0.031)
and removal of a straight line over the run (p = 0.018). The absence claims in
right precentral gyrus and hippocampus therefore reproduce with weak support.
The left DLPFC encoding outcome is unstable: 51.44% with p = 0.242 as adopted,
52.21% with p = 0.037 when all 48 encoding volumes are kept, which would
reproduce it, and 64 to 77% with the training data's means removed, which would
be partial. The PrC encoding claim reproduces but would not with the training
data's means removed. The percentage in left DLPFC rises over the encoding
period (r = 0.80), where the paper has r(33) = -0.31. Round 1 found that the
encoding reading was justified by a comparison with the paper's Figure 4, which
is a result, and that a joint mean over both encoding blocks had not been run;
the author withdrew the argument and adopted the joint mean, by the author's
account before its result was computed, which the files cannot confirm. It moved
left DLPFC from 52.84% (p = 0.054) to 51.44% and changed no outcome. Round 2
found sentences that no output supported, which were removed, reworded or backed
by a printed output. The author asked a reader no questions. SPM8 needs MATLAB
and was not run: most steps were re-implemented from its source, with ANTs for
coregistration and normalization. The notebook ran in 15.4 minutes at first, and
the last two runs took 14 and 19. One development command hung for an hour on a
classifier that could not converge and hit its time limit, and a wrong ANTs
setting gave bad registrations until it was fixed before the final runs.

sub-07 and sub-11 have the same T1 image and the same BOLD run, byte for byte,
in versions 00001 and 1.0.0, while their sex, task order and scores differ
(critical). The recording follows sub-07's task order and not sub-11's (variance
explained by the task blocks 0.078 against 0.050), so sub-11's own images are
missing, though fifteen subjects share sub-07's order and it does not by itself
identify the person; an analysis of the files as given counts one person twice
and models sub-11 with the wrong blocks. There are no reaction times and no
single-trial responses, only whole blocks and totals per task (major). The BOLD
runs appear to have been realigned before deposit, which neither the README nor
the JSON files mention (major): the largest shift from the first volume is 0.085
mm over 22 minutes, and the original motion estimates are not given, so motion
cannot be modelled or used to exclude subjects as in the paper. The other
findings on the data are minor. The second 528-volume run the paper describes, a
"fast mapping" task whose results it does not report, is left out without
notice. sub-42 has 0 correct on all four vocabulary tasks, for which guessing
has a probability of 3e-8, and the paper's means include these scores. The filename
column of every `scans.tsv` names a file that does not exist. The events files
call the distractor-condition and independent vocabulary blocks alike, so the
condition has to be read from the order of blocks, and give the trivia block 70
s where the paper says 60 s. In the paper, the Methods name a signed-rank test
for the pattern analyses and the Results a rank-sum test, the correlation over
the encoding period has 33 degrees of freedom where the period has 48 volumes,
and the standard deviations printed with the vocabulary means are over 70 task
occurrences, while the test beside them has 34 degrees of freedom. The questions
put to the paper's authors are over which volumes patterns were centered, which
blocks trained the classifier in each fold and in the encoding analysis, whether
the first encoding volumes were dropped and which mean was removed from them,
whether slow signal changes were removed, which SVM software and cost were used,
how the hippocampal ROIs were defined, which 35 points the correlation rests on,
and whether Table 1, which lists no cluster in visual cortex, is encoding
against fixation, with which screens modelled and whether over the second run
too.

The author's points on the protocol: it does not say when to substitute software
that cannot be installed, here SPM8, and when to block as `not_runnable`; ANTs
samples at random and five full seed runs would have come close to the notebook
limit, so it was made to sample every voxel; "a peak within 15 mm" in the claims
file does not say whether side peaks count, and it was taken literally with both
counts shown; one named reading, centering each block, leaves a linear
classifier no information and was counted as no discrimination; absence claims
are to be judged on the paper's test alone, but that test is itself open here,
and the adopted reading was used and marked assumed; templates and atlases do
not clearly fit `with_inputs` or `with_labels` and were listed under `inputs`;
`measured` cannot hold a missing value for a cluster that was not found, so it
was left out for `table1-encoding-peaks`; and duplicate recordings with
different behavioural scores are not covered, and all 35 subjects were kept for
behaviour and 34 for images.
