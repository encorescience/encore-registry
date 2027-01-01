# poppenk-2017, Poppenk et al. 2017

Thirteen claims reproduced on the dataset, five partially and two not
reproduced, and 11 are blocked for missing data. One outcome,
`fig2b-phase5-one-target-more-accurate`, rests on an assumption, that accuracy
with 5 targets is the mean of the cue and familiar lure conditions, which was
adopted after the pooled result had been seen, and `fig3b-classifier-load` is
marked seed sensitive. Both verification rounds agreed with all 31 outcomes, no
outcome changed in either, and nothing was proposed after the second, so there
was no third round. It pins version 1.1.0. The paper, Poppenk and Norman,
"Multiple-object Tracking as a Tool for Parametrically Modulating Memory
Reactivation" (Journal of Cognitive Neuroscience, doi:10.1162/jocn_a_01132),
has 23 participants track 1 or 5 moving dots in the scanner while a word cues a
learned scene, and reports that tracking 5 dots lowers both the rated
visualization of the scene and a classifier's evidence for recall, and that
reactivated scenes are later recalled more slowly, with weaker classifier
evidence after 5 targets. The claims were written from the full text in PubMed
Central without the figure images; the paper links only a general toolbox, and
the 2014 paper it cites for the classifier was not read. The dot-tracking,
classifier and final memory test claims could be tested; the nine on
visualization ratings and the two on dot speed calibration and learning could
not. Dot tracking is close to the paper: the bootstrap ratio (BSR, significant
above 1.96 in size) for 1 against 5 targets is 3.25 in the localizer (paper
3.31) and 6.35 in the reactivation phase (6.28; 7.05 with trials pooled).
`phase5-one-target-faster` is partial at -1.98 against -2.41; medians taken
within each run give -2.41, but the criterion takes them over the three runs,
and a reader is asked in `questions/poppenk-2017.yaml` whether it should list
that reading. The classifier is above chance but more accurate than in the paper
(0.645 against 0.58), which makes that claim partial. Its evidence is lower on
lures than on cues in all 24 combinations of readings, but never with both
ratios within tolerance. The load effect on the classifier gives BSR 1.51
against 2.05, at most 1.66 under the claim's seed; two of the five registration
seeds would give reproduced, as did two full runs made before the registration
was seeded. Reduced evidence after 5 targets in the final test gives -1.24
against -2.58, with no reading below -1.96 under any seed. The record calls both
weak evidence against the paper, because the recall mask is carried over from
FreeSurfer's fsaverage in place of each participant's own segmentation and only
21 participants, 20 in the final test, have readable files. Slower responses to
reactivated cues reproduce at 2.50 and 2.60 (paper 2.51 and 2.62).
`fig4-weakening-greatest-five-targets` holds for response time and, in 6 of 12
readings, for classifier evidence but not for accuracy, and would be reproduced
if answers after 2.5 s counted as wrong. The normality claim is partial, and a
simulation shows that its test has almost no power against a mixture of two
normals two standard deviations apart. Round 1 found that the masks were
unstable across seeds and that the rule for filling labels dropped voxels; in
reply the alignment of the functional images, which moved by up to 11.6 mm with
the seed, was replaced and the rule, which had dropped 12 to 20% of the mask,
was corrected. Round 2 found that the notebook and README left out the two
earlier runs and that the seed ranges leave out the error of that alignment,
which is now stated. The final run took 47 minutes at first and 46 at the end;
one registration method was abandoned after 44 minutes on a test.

23 of the 184 image files cannot be decompressed, as no byte 0x20 is left in
them, and their checksums are those the archive lists, so they were damaged
before the archive computed them (major). They include the localizer runs of
sub-12 and sub-17, which removes both from every classifier claim, five runs of
the reactivation phase, five of the memory tests, the T1w images of sub-02 and
sub-16 and nine fieldmaps; no repair was attempted. The visualization ratings
and all data of Phases 1 and 2, the calibration and learning outside the
scanner, are not in the dataset, which blocks 11 claims (major). The sidecars of
three of the four tasks, and the headers of those runs, give a repetition time
of 1 s where the paper gives 2 s and the event onsets run to 794 s in runs of
405 volumes (major). There is no README and no description of the events
columns, and the onset is that of the dot probe, 18 s after the word, or of the
picture choice, about 8 s after the cue, so a user who takes it as the start of
the trial would model the wrong part (major). The other findings on the data are
minor. Response times in the memory tests are in milliseconds up to 2.5 s and in
microseconds above it (74 of 1,245). The picture choice is given as 2.5 s long
where the paper says 3 s, and `acc` scores the answers given later (31 in Phase
6, 19 of them correct); the paper's accuracy ratios for Phase 6 (-1.47, -0.95,
-0.29) are obtained only when those count as wrong (-1.45, -0.94, -0.30). The
BOLD files have been resampled, which the dataset does not say, and have 36
slices 3.9 mm apart where the paper gives 34 slices of 3 mm, and the fieldmaps
have no unit, echo times or phase-encoding polarity. The post-reactivation runs
of sub-02 and sub-04 hold 334 volumes in place of 335. In the paper, the
bootstrap ratio of classifier accuracy is 3.11 in the Methods and 3.18 in the
Results. The questions put to the paper's authors are how voxels were scaled,
which FreeSurfer labels made the recall mask and which volume is TR 0; whether
5-target accuracy is the mean of the two conditions and the median response time
was taken within each run; and whether answers after 2.5 s were counted as wrong
for accuracy but kept for response times.

The author's points on the protocol: the seed rule is per claim, but one
registration serves eight claims, and the seed of `classifier-above-chance` was
used with the five offsets, each paired with the matching bootstrap seed; it
does not ask for a check that a repeat run is identical, though ANTsPy 0.6.3
ignores its `random_seed` argument, and its deterministic setting was used; the
rule for `measured` covers only several matching readings, not none, and the
first reading listed was recorded for most such claims and the closest for
`phase5-one-target-faster`; claims of absence have no expected value, so
`measured` was left out and the numbers put in the notes; the reading that best
matches the paper's accuracy changes with the seed, as the readings are nearly
tied, and was chosen separately under each; it does not address an assumption
adopted after seeing results, which was marked `assumed` with the order of
events stated; no rule says how to treat participants whose files cannot be
read, and every participant with a readable localizer was kept; and the runtime
and conclusions are in the hashed entry, so correcting either forces a full
rerun, and the conclusions were written from a cached run and confirmed by the
clean one.
