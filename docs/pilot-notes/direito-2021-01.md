# direito-2021, Direito et al. 2021

Ten claims reproduced on the dataset, five partially and two not reproduced, and
two blocked for missing data; `text-worse-than-previous-study`, which also needs
the t-values of Sousa et al. 2016 (`with_inputs`), is counted apart and is
blocked for missing data as well. Nine outcomes rest on an assumption, most
often a correction for serial correlation (AR(2)), a rule for motion spikes or a
rule for matching clusters that the paper does not give, and two are marked seed
sensitive. The first verification round agreed with 19 of the 20 outcomes and
gave `table1-condition-clusters` as reproduced where the record had partially
reproduced; the author kept it. The second round agreed with all 20 and the
author proposed no change after it, so there was no third round. It pins version
1.0.1. The paper, "Directly Exploring the Neural Correlates of Feedback-Related
Reward Saliency and Valence During Real-Time fMRI-Based Neurofeedback"
(Frontiers in Human Neuroscience, doi:10.3389/fnhum.2020.578119), trains ten
volunteers to raise activity in the motion area hMT+/V5 by imagining motion in
two or four directions, with vocalizations as feedback, and reports that four of
them succeeded, that the task engages parts of the reward and salience networks,
and that striatum and insula respond more to positive than to negative feedback.
The claims were written from the full text and the figure images; the paper
links no code. The volume of the authors' target masks, the comparison with the
earlier study and the debriefing reports could not be tested; the other 17
claims were, with the BrainVoyager pipeline rebuilt in Python and the target
region rebuilt around the localizer peak. The localizer finds hMT+/V5 on both
sides in 10 of 10 participants, though with as few as 1 voxel inside the atlas
outline, and four participants (01, 07, 09, 10) modulate it when the two
feedback runs enter one model. The target region does not differ between
conditions (F(2,18) = 0.462, p = 0.637, against 0.527 and 0.599). The feedback
threshold is not reproduced: its mean of 0.41 is in range, but it runs from 0.15
to 0.64 where the paper has 0.34 to 0.74%, and none of 16 readings matches all
three values. `fig6-threshold-unrelated-to-success` fails on r = -0.633 (p =
0.049) in the second feedback run, which is fragile and no evidence of a
relation, as only 5 of 128 combinations of readings are significant and three of
five seeds reproduce the claim. Of the 15 clusters of Table 1, 11 are found
where 12 are needed, a count two of five seeds reach, and about 7 are expected
by chance. The five reward and salience clusters are all found, but by the
Harvard-Oxford atlas only 13 and 14% of the left and right putamen clusters lie
in the putamen, and none of the ventral striatum cluster is in the caudate or
accumbens. Putamen activity is greater for four directions than for two in all 8
readings; the insula shows the same, but not less than the putamen as the paper
says, so that claim is partial. The decline over the session is partial because
the group mean t rises from -0.18 to 0.14 in the last run, and a question on
whether a fall at every step is required went to a reader in
`questions/direito-2021.yaml`. In the four successful participants the peak is
higher for four directions by a near tie (0.135 against 0.130%), and the
response shape holds for four directions only. Positive cues give the stronger
response in 4 of 4 regions, but the curves differ already before the cue, as
valence was chosen from the preceding signal, and with that level taken away
positive exceeds negative in all four regions in none of 16 readings, so this is
not evidence of a response to valence. The betas are higher for positive cues in
6 of 6 regions and significant in 3, and the ventral striatum result (p = 0.045,
n = 9) depends on nearly every participant. Round 1 found that several primary
readings were not declared, that the valence differences precede the cue and
that no test left out sub-04, who moves most; in reply the readings were
declared and these checks added. The run it read had given 12 clusters under the
same seed and code on another machine, most likely because that processor rounds
differently, and the numerical kernels are now fixed. Round 2 found sentences
the outputs did not support, which were corrected, and asked whether the logs of
sub-02's two feedback runs could be swapped; a check of every scan with both
logs found no swap. Early alignments of sub-02 and sub-06 fitted the skull,
which masking fixed. The clean run took 21 minutes at first, 23 after round 1
and 18 after round 2.

All five functional files of sub-06 are cut off (major): they hold 192.9 of 200
volumes in the localizer and 190.7, 191.2, 193.1 and 191.8 of 275 in the imagery
runs, about 30% of each imagery run is missing, and readers that need the whole
file fail. The checksums match the archive's, so the files were deposited this
way; the participant was analysed on the complete volumes and has no positive
cue in a motion-imagery block within them. No file describes the event labels,
and `two_directions` stands for the condition the paper calls four directions
(two axes of motion) and `vertical` for its two directions, so read literally
the labels swap the paper's conditions; the feedback runs use other names for
the same conditions, CrossMoving and VerticalMoving (major). The target regions
drawn by hand, the individual feedback thresholds and any derived data are not
in the dataset, so the analysis of the target region cannot be repeated exactly
and its volume cannot be tested (major). The other findings on the data are
minor. The event files of the two feedback runs list only the one-second cues
and not the 22 s blocks, which must be rebuilt from the names and times of the
cues. The sidecars of sub-01's two feedback runs name the protocols MTRun1 and
MTRun2 where all other participants have MTRun2 and MTRun3; the auditory
response to the cue times shows that both are feedback runs. All five findings
hold for versions 1.0.0 and 1.0.1. In the paper, the ANOVA of the target region
is described as comparing two conditions, but F(2, 18) needs three; the Methods
give the imagery contrast with conditions the imagery runs do not have, and the
legend of Figure 6 has "<" where the text has ">"; and Table 1 calls z-score a
column whose values fit the F scale of Figure 3. The questions put to the
paper's authors are what the size and rule of the target box were, whether the
region's data were smoothed and which baseline and volumes set the threshold;
how the two feedback runs made one verdict per participant, whether the test was
one-sided, which rule defined the spike predictors and whether serial
correlation was corrected; what the asterisks of Figure 9 mark and by which
test, whether cues in static-imagery blocks enter, and which analysis supports
the statement on the left ventral striatum; and how the block response was
measured when the insular pattern was called less evident.

The author's points on the protocol: the seed rule is per claim, but one
alignment serves all claims, and the first claim's seed was used for all of
them; the CRC32 seed can exceed the 31 bits that ANTs takes, and it was reduced
modulo 2^31; it does not warn that a library can ignore its seed argument, as
ANTs did until `ANTS_RANDOM_SEED` was set; five seeds on a slow step conflict
with "under ten minutes", and all five were kept; the handover tool removes only
the result cells and the summary, so other cells that showed outcomes were
removed by hand, and three still print the criterion's verdict for each reading;
it is unclear whether an outcome counts as assumed when only a minor reading
differs, and every such case was marked; the severity of labels that look
swapped could be critical or major, and major was chosen because the label is
ambiguous and not false; and there is no rule for replacing a closed program
that cannot be installed, whose steps were rebuilt and recorded as a deviation
in place of blocking with `not_runnable`.
