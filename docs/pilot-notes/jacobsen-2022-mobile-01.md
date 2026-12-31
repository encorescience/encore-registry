# jacobsen-2022-mobile, Jacobsen et al. 2022

Fifteen claims reproduced on the dataset, seven partially and three not
reproduced, and one is blocked for missing data; the three source claims, which
also use the authors' inversion kernel and a Brainstorm atlas (`with_inputs`),
are counted apart, with one reproduced and two partially, and so is
`terrain-difficulty-rating`, tested on the ratings in the authors' code
repository (`data: elsewhere`) and reproduced. Five outcomes rest on an
assumption, a rule for a term the paper leaves undefined, and four are marked
seed sensitive. The first verification round agreed with 29 of the 30 outcomes
and would have rated `gpm-terrain-cluster` partially reproduced, as d left the
tolerance under three of five seeds; the author kept reproduced, the outcome
under the first seed, and the second round accepted it and agreed with all 30.
The author then proposed changing `supp-dipolar-clustering-similar` from
partially reproduced to reproduced, and a third round reviewed that one claim
and agreed, narrowly. It pins version 1.0.2, the version the paper cites. The
paper, Jacobsen, Blum, Scanlon, Witt and Debener, "Mobile
electroencephalography captures differences of walking over even and uneven
terrain but not of single and dual-task gait" (Frontiers in Sports and Active
Living, doi:10.3389/fspor.2022.945341), records mobile EEG outdoors in 19
participants walking on a paved path and a lawn, with and without button
presses, and reports longer strides on the lawn and in the dual task, a stronger
beta power decrease after the right heel strike on the lawn, no effect of the
task on gait-phase related power modulations (GPMs) at Cz, and a smaller gait
artifact after spectral PCA. The claims were written from the version of record,
the supplement and the authors' code, without the main figures. All could be
tested but the 2 ms accuracy of the gait detection, as no motion capture is
shared. The main sample is the distinct recordings, 16 for behaviour and 15 for
EEG, with 19 different people (the lost recordings taken from snapshot 1.0.0)
and the paper's 19 folders as variants. Strides are longer on uneven terrain
(partial eta squared 0.830, d = -2.140) and in the dual task (p = 0.00089),
where the effect is smaller than printed (d = -1.033 against -1.19) and the
paper's size returns only with its repeated recordings. The terrain effect on
GPMs is significant (p = 0.011, 20 to 28 Hz, 4 to 16% of the cycle, d = 1.328
against 1.22), but fragile: with the gait clocks of two recordings corrected the
test on participant means finds no significant cluster (smallest p 0.088), while
the released code's test with 38 pairs still finds the beta cluster (p = 0.013).
The absence of a task effect (p = 0.115) is not firm either, as a cluster is
significant in five of twelve variants, among them the released code's settings
on the paper's folders (p = 0.008), and the interaction test as written is
significant with either sample of 19 under the settings of the Methods. The
largest terrain difference is at I1 over the neck, not at the vertex, unless the
sign of the effect is taken into account, when it is at Cz. Power at Cz falls
below standing in only two of six values, and two faults of the released code
are a likely source of the decreases in the paper. All five footprint features
fall, but the median distance is 2.117 against 2.94. Of the supplement's five
pipelines, D (clustering of dipolar components) and not E (spectral PCA) changes
the footprint most, and E comes first, as in the paper, when the script for C
and D is run as released. `supp-dipolar-clustering-similar` is weak, with +0.009 and +0.030 dB
under its own seed and no other of ten seeds meeting the criterion. Round 1
raised the misaligned clocks' effect on the terrain result, the excess of
rejected channels, the one-tailed threshold of the authors' cluster test and the
fault in the script for pipelines C and D; in reply the author found that a 40%
limit had been used where the authors' call passes 50%, which lowered the
channels removed from 4.3 to 3.3 (paper 2), recomputed every EEG number and
moved `supp-pipeline-comparison` from partially to not reproduced and
`supp-dipolar-clustering-similar` from reproduced to partially reproduced. The
rest of the excess is unexplained and feeds every EEG result. Round 2 found
sentences the outputs did not support, which were corrected, and in that
revision the author found that the EEG results differed between processors and
fixed the linear-algebra routines. The dipole, IClabel and clustering steps were
not tested separately. The author put two questions on the claims file to a
reader in `questions/jacobsen-2022-mobile.yaml`, on the level of the cluster
test and on signed or absolute topography. The notebook ran in 53 and 52 minutes
at first, close to the 60-minute limit, and in 31 minutes at the end. No run
failed, though the attempt record failed its check twice while it was written.

Three recordings are deposited twice under different subjects (critical): the
EEG files of sub-005 and sub-007, of sub-006 and sub-008, and of sub-009 and
sub-013 are identical, with different entries in `participants.tsv`, so 1.0.2
holds 16 people, not 19; the three that were replaced seem to be sub-07, sub-08
and sub-13 of 1.0.0. The gait events of sub-011 and sub-017 are not on the clock
of the EEG (critical): they are late by 0.60 s at the first stride and 0.92 s at
the last in sub-011, and by 4.73 s and 1.13 s in sub-017. The EEG file of
sub-019 is cut short at 810 s of 3554.7 s, before the first walk, and is whole
in 1.0.0 as sub-26 (major). The EEG file of sub-018 has 73 channels where its
description gives 67, so that the samples are scrambled when read as described,
and its gait events have names `events.json` does not describe (major). Those
events do not give the stride time variability in the authors' statistics file,
3.16 and 2.83% on uneven terrain against 4.61 and 3.89% (major); without this
recording `stride-variability-terrain`, which is partial, would be within
tolerance. Many strides of the recording stored as sub-006 and sub-008 lack a
gait event or have them out of order, with as few as 2% of strides in order in
one condition (major). The difficulty ratings and the shoe accelerometer signals
are not in the dataset, and the `trial_type` column is empty in all recordings
(both minor). The paper's 19 participants include the three repeats, as the
stride times in the authors' file are identical for two of the pairs and nearly
so for the third, though its ranges of detected gait cycles fit 19 different
people. The printed F values for terrain (102.15.21 and 4.68) are misprints or
disagree with the authors' output (102.145 and 16.205). The released code
averages rejected strides as zeros, which lowers power relative to standing,
does not use the output of its line noise step, and uses other amplitude limits
than the Methods; its cluster tests enter 38 pairs where the Methods average to
19, compare the p of one tail with 0.05, and test an interaction that reduces to
dual-task even against single-task uneven; and the script for pipelines C and D
removes the first components in place of keeping the best cluster. The questions
put to the paper's authors include which gait clocks were used for sub-011 and
sub-017, whether the printed cluster came from 19 means or 38 pairs, whether the
published spectra include the rows of zeros, whether the released code finds the
task cluster on the published snapshot, which channels were removed, which
events were used for sub-018, how the footprint features combine, and what
measures lie behind terms such as "negligible".

The author's points on the protocol: it does not say which sample is the main
one when the paper itself counted duplicates, and distinct recordings were used
with the paper's 19 folders as a variant; restoring recordings from an earlier
snapshot is not covered, and 1.0.0 was used for variants only and listed under
`inputs`; the check fails if `related` in `entry.yaml` also lists 1.0.0, so it
was left out; it does not say who sets a claim's `data` field, and the author
set four; it does not say whether GitHub counts as another public archive, and
the tagged repository was treated as one; it does not cover a criterion tied to
stored events that are on the wrong clock, and the stored events were kept as
the main result with the correction as a variant; it gives no seed rule for a
step many claims share, and channel rejection took the seed of
`gpm-cz-pattern-all-conditions` for all EEG claims; and the handover strips
conclusions but not the header, whose first version listed outcomes and was
changed to tested or blocked before a second run.
