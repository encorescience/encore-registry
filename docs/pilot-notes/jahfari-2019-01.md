# jahfari-2019, Jahfari et al. 2019

Twenty-one claims reproduced on the dataset, five partially and nine not
reproduced; none is blocked. Twenty-six outcomes rest on an assumption, among
them the single-trial method behind every Random Forest claim, and six are
marked seed sensitive. The first verification round agreed with 34 of the 35
outcomes and gave `fig6d-random-region-last` as partially reproduced where the
record had reproduced; the author took it. The second round agreed with 32 and
would have changed three that sit near the threshold: the author kept
`fig5a-accumbens-unsigned-rpe` as reproduced and `fig5b-ffa-unsigned-rpe` as not
reproduced, with the disagreement recorded, and proposed `fig4b-visual-ab-value`
as reproduced, which a third round reviewed and agreed with. It pins version
1.0.1. The paper, Jahfari, Theeuwes and Knapen, "Learning in Visual Regions as
Support for the Bias in Future Value-Driven Choice" (Cerebral Cortex,
doi:10.1093/cercor/bhz218), analyses 3T fMRI of 43 young adults who learn which
face of three pairs (AB, CD, EF) is rewarded more often and then choose between new
pairings, and reports that BOLD in the dorsal striatum, the fusiform face area
(FFA) and occipital cortex (OC) follows the value of the chosen face for the
most reliable pair, that reward prediction errors (RPEs) modulate striatal and
visual regions, and that a Random Forest on single-trial BOLD predicts the later
choices, with the FFA ranked high in good learners. The claims were written from
the version of record, the supplement and the authors' code, with the main
figures read in the authors' revised manuscript. Every claim could be tested,
but the forests use 42 of the 43 participants and the FFA and OC courses 41.
Learning and the model's value differences reproduce (F = 13.49 against 13.74,
and 39.78 against 39.70), while the simulated choices differ from the observed
ones in at least one of 18 bins under every seed. For AB the putamen (t = 3.12),
FFA (t = 3.74) and OC (t = 2.74, p = 0.0092) pass the threshold of 0.0125 and the
caudate just misses it (p = 0.0127); the accumbens, where the paper finds no
effect, is significant under every reading (t = 3.59). Signed RPEs modulate all
five regions, but the unsigned RPE in the FFA does not pass (p = 0.015) and the
putamen shows one that the paper excludes (t = -3.38). The forest reaches 68.9%
(AUC 0.742) in all participants and 71.3% (0.749) in good learners, inside
tolerance, but this does not show decoding from BOLD: always answering optimal
scores 70.7% and 76.9%, and a forest with only the participant and the trial type
has a higher AUC (0.756). None of the four rankings of regions reproduces, and
they change with the split of the trials; over 20 other splits the caudate and
putamen lead on average in good learners, but the FFA is never above rank 4. The
count of good learners is 31 or 32 on the mean of the three pairs and 19 in each
pair, against 34. A reader's answer that the text allows the mean changed four
outcomes before the first round, and three of them
(`rf-shuffled-labels`, `figs4-no-delta-value-correlation` and
`fig6d-random-region-last`) are not reproduced with the 19. The agreement of the
single-trial correlations is partly circular, as the method was chosen for its
match with the authors' published matrix (r = 0.89). Round 1 found that the
decoding claims needed the comparison without BOLD, that the second reading of
`figs5b-isolated-sets-lower` was not recorded and that the rankings vary with the
split; in reply these were added, with 20 other splits. Round 2 found that the
conclusions did not match the outputs of the notebook, which had been run again
and gave other numbers. The author gave as the likely cause the linear algebra library,
which picks its code by processor and whose rounding the registration amplifies,
and fixed the image step to one version; the registration of sub-031 had also
failed and was corrected, after the verifier's report and on the match of the
images. Both outcomes still in dispute change when that participant is left out.
Round 3 found that the Methods, read literally, weight OC and FFA voxels by all
localizer t values, which gives a partial result for `fig4b-visual-ab-value`,
where the threshold of 2.0 comes only from the authors' code; whether the claims
file should quote that sentence was put to a reader. The author's clean run took
34 minutes, and the notebook ran in 42 minutes at the end. During development one
command hung for an hour waiting for input and one deconvolution run hit its
10-minute limit.

BOLD files are missing for two participants whose events are there (major):
sub-031 lacks transfer runs 1 and 2, and sub-032 lacks learning run 2, all three
transfer runs and the localizer, though the authors' published single-trial
matrix holds 345 and 360 transfer trials for them, so the scans existed. sub-012,
sub-017, sub-018 and sub-046 have BOLD for all learning and transfer runs but no
events files (major); they are among the six participants the authors' code leaves
out, which the dataset does not say. 48 of 86 learning runs of the 43 analysed
participants list fewer than the 150 trials of the Methods, and 32 participants
have fewer than 300 trials, with no reason given (major). The other findings on
the data are minor. Only 20 of 124 transfer runs have the stated 290 volumes and
73 of 85 learning runs the stated 340, though the last trial still starts inside
every scan. The event columns have no description, so that they hold the paper's
fitted model values, with Q starting at 0.5, can be shown only by recomputing
them, and the README counts three learning runs where there are two. In the
paper, the 34 good learners do not follow from the deposited behaviour, the
authors' matrix labels 32, and a comment in their code gives the threshold as
0.65 where the paper prints 60%; the paper reports neither the score of always
answering optimal nor that of a forest without BOLD. The FIRDeconvolution package
named in the Methods spreads the duration of an event towards earlier samples,
and spreading it to later ones changes what five claims give here. The questions
put to the paper's authors are how the single-trial estimates were made; which
voxel weights and group model were used for Figures 4 and 5; which atlases and
thresholds gave the accumbens, vmPFC and M1 templates, which are not in the
repositories, and whether the accumbens coordinate of 19 is a misprint; whether
participant and trial type stayed in the forests on isolated regions; how the 34
good learners were chosen; whether the ranking with the random variable rests on
one forest; and whether a choice is optimal by the feedback scheme or by each
participant's own learned values.

The author's points on the protocol: one rule says that a match under any reading
counts and others say to adopt one reading, and one was adopted and marked as an
assumption; claims of absence are judged on the paper's test alone, with no rule
for a test that is itself open, and the authors' code was used with the other
readings shown; it does not say which seed applies when claims share a forest,
and the seed of the claim they depend on was used; it does not mention hidden
randomness in libraries, such as SimpleITK's registration sampling, which is
seeded by the clock and was replaced by using every voxel; it is unclear whether
the authors' reference data may be used to choose a reading, and they were, listed
as inputs and never used as test data; `assumed` is defined for methods and not
for rebuilt templates, and it was set for those too; and the aim of under 10
minutes does not fit raw fMRI of 43 people, which takes about 10 minutes to
process alone, so the run was kept under the 60-minute limit.
