# cavanagh-2019-joint, Cavanagh et al. 2019

Sixteen claims reproduced on the dataset, two partially and seven not
reproduced, and eight blocked for missing data. Three outcomes rest on an
assumption: `table2-injury-characteristics`, on which free-text entries count
as motor vehicle accidents, `fig4ac-theta-power-cue-effect`, on the rule for
removing blink components, and `suppfig11-no-posterior-difference`, on the
sites CP3 and CP4, taken from the authors' revision script; nine EEG outcomes
are marked seed sensitive, as they depend on the random draw of A trials. The
first verification round agreed with 32 of the 33 outcomes and gave
`suppfig7-recovery-by-hemisphere` as not reproduced where the record had
reproduced. The second also agreed with 32 and gave that same claim, by then
not reproduced in the record, as reproduced; the author kept it and the
disagreement is recorded. The author then proposed `table3-eeg-reliability` as
not reproduced in place of partially reproduced, and a third round reviewed
that one claim and agreed. It pins version 1.0.0, the only published version.
The paper, "Joint analysis of frontal theta synchrony and white matter
following mild traumatic brain injury" (Brain Imaging and Behavior,
doi:10.1007/s11682-019-00171-y), follows 52 patients with sub-acute mild
traumatic brain injury (mTBI) and 32 controls over three sessions with
questionnaires, the DPX cue and probe task with EEG and, at the first session,
diffusion MRI, and reports more symptoms and slower responses in the
patients, frontal theta synchrony that predicts their recovery, and a joint
component of synchrony and fractional anisotropy (FA) that separates the
groups. The claims were written from the main text and the authors' scripts,
without the supplement or the figure images. The questionnaire, behavior and
EEG claims could be tested, behavior only as scored from the EEG triggers; the
joint ICA claims and the whole-brain FA comparison could not, and the claim on
clusters of abnormal FA was checked only at its last step, on the authors'
deposited counts. The group effects on the three questionnaires match Table 3
to the digits printed (F = 10.15, 13.06 and 15.21). The patients are not
significantly slower (p = 0.097) but are less accurate (p = 0.011), the
reverse of the paper, which fits a Table 3 with its RT and accuracy rows
exchanged. B cues evoke more theta power than A cues in all ten runs (two blink
rules by five seeds), but the largest difference lies at 3.95 Hz in the adopted
one, just below the 4 to 8 Hz asked for. The same effect on synchrony has no
significant cluster at the claim's seed (p = 0.100 and 0.317), though the mean
in the window is above zero. The group by session interaction of left synchrony
appears (p = 0.025 and 0.015) without the group effect, and in only three of
ten runs. Session 1 synchrony goes with recovery in the paper's direction in
all ten runs but weakly (r = -0.198, p = 0.28, against -.34), and the
reliability of power is 0.157 and 0.127 against .68 and .85, an outcome that is
fragile, as seven of ten runs would be partially reproduced. The result of no
deficit specific to control depends on a slip in the scripts' probe codes: the
group effect on accuracy has p = 0.069 with them and 0.033 with the codes of
the task program. Round 1 found that the left synchrony matched the authors'
deposited values poorly (r = 0.36 to 0.45); the cause was an error of the
attempt, which interpolated bad channels with another formula than EEGLAB's,
and correcting it changed three outcomes. Round 2 found that the EEG text
quoted numbers from another execution than the notebook it reviewed; the ICA
had stopped before converging and has several solutions, so the fit was made to
converge with fixed numerical routines, and two full runs then printed the same
numbers. The match with the deposited synchrony is now r = 0.75 and 0.79 under
the two blink rules with the draws averaged. The author asked a reader no
questions. The notebook ran in 22 minutes at first and 52 minutes at the end.

Session 1 of participant 3013 is stored twice, as sub-036 and sub-037, with
the same checksum and identical events, so counting folders gives 91
participants where there are 90 (critical). In `events.tsv`, `trial_type` names
only 1954 of 9590 B cues and no bX probe: the other 7636 B cues are STATUS, and
the bX probes are labelled as bY onsets (2522 events) or STATUS (3876), so an
analysis by `trial_type` loses most B cues and takes bX probes for bY, while
the trigger codes in the value column are right (critical). The diffusion data
are missing, as the README says that MRI will be uploaded later, and no
participant's FA map is in the snapshot, which blocks the eight claims (major).
25 recordings have fewer than 240 of the 250 cues and 12 have fewer than 100,
one of them empty, and nothing in the files marks them as incomplete; the
authors' script merges second parts for some of these participants that are not
in the dataset (major). Session 1 of sub-056 and sub-079 has triggers of
another kind, which `events.tsv` labels as 1269 and 1271 cue onsets, five times
the number of trials, and the script that repaired them is not in the snapshot
(major). The other findings on the data are minor. The behavior files and
`QUALITY_CHECK.xlsx` are missing, and with the latter the list of blink
components and the mark of the sessions the authors left out. `channels.tsv`
gives no units, and `eeg.json` states a CPz reference for all recordings where
six have CPz as a recorded channel and lack T7 and T8. Participants 3008, 3022
and 3120 are in the authors' table and not in `participants.tsv`. In the
paper's code, script s1 stores accuracy first and RT second and s4b names them
the other way round; the scripts take trigger 62 as bX and 63 as bY, the
reverse of the task program; the 500 shuffles of the cluster test are commented
out in favor of a fixed threshold; and s6b pairs F5 with AF8 where the paper
has F6, which makes the group by session by laterality term significant. In the
paper, the t printed for the Rivermead is that of a slope over session and not
of the one-way ANOVA the Methods name, and TOPF, the estimate of pre-morbid IQ,
is reported not to correlate with the change in FrSBe, where the 27 mTBI
patients of the joint ICA with both scores give r = -0.49 (p = 0.009) and all
40 give r = -0.16 (p = 0.33). The questions put to the paper's authors are
whether the RT and accuracy rows of Table 3 are exchanged, whether the slip in
the probe codes was noticed, whether the list of blink components or the
preprocessed data can be deposited, which cluster test and threshold made
Figure 4, what the repeated and random terms of the mixed models were, whether
Table 3 rests on F6 or AF8, which posterior sites were compared, which injuries
make up the 52% of motor vehicle accidents, which participants entered the TOPF
correlation, and how the joint ICA was run.

The author's points on the protocol: it blocks any claim that depends on a
blocked one, though the deposited component maps would allow
`fig6d-fewer-voxels-in-mtbi` to be tested and show its pattern, and the numbers
went in the notes; it does not say whether an author's deposited results per
participant can test a claim, and they were used for the cluster claim and
recorded as a deviation; the rule for several readings is said not to apply to
claims of absence, but the criterion of `suppfig11-no-posterior-difference`
lists readings, and the criterion was followed with the sites of the authors'
script; it does not cover a script in the dataset that the reader never saw,
which was treated as the paper's code; it does not say what to do when the
claims file repeats an error of the authors' code, and the file's codes were
kept as the main test with the corrected ones as a variant; it does not say
which reading the five-seed check applies to when readings differ, and the
adopted one was used; and it does not cover using the paper's unversioned
shared folder for debugging, where eight participants' files were compared
while preparing and this was disclosed as not run in the notebook.
