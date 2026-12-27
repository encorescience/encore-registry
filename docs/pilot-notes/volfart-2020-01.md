# volfart-2020, Volfart et al. 2020

Twenty-six claims reproduced on the dataset, three partially, one not reproduced
and nine blocked, eight for missing data and one, `exp2-task-equal`, for
insufficient metadata. Ten outcomes rest on an assumption: four on amplitudes
being doubled, two on the scalp Z-score leaving out the adjacent bin, and one
each on the noise measure, on uncorrected left-right tests within each
condition, on averaging the base harmonics over all 128 channels and on the
meaning of two undescribed event codes. The first verification round agreed with
38 of the 39 outcomes and gave `exp2-roi-noise-equal` as partially reproduced
where the record had reproduced; the author took it. The second round agreed
with all 39 but noted that the criterion, applied strictly, gives not
reproduced; the author proposed that change, and a third round reviewed that one
claim and agreed. It pins version 55448, the one Dryad lists. The paper, Volfart et
al., "Neurophysiological evidence for crossmodal (face-name) person-identity
representation in the human left ventral temporal cortex" (PLoS Biology,
doi:10.1371/journal.pbio.3000659), presents famous faces and names at 4 Hz with
the identity changing every seventh stimulus, and reports scalp EEG responses at
the identity-change frequency over both occipito-temporal regions (Experiment 1,
12 participants), a response in the Face Name condition that exceeds the sum of
the Face Only and Name Only responses, significantly in the left hemisphere
alone (Experiment 2a, 20 participants), and "pure" face-name responses at three
intracerebral contacts in the left ventral anterior temporal lobe (Experiment
2b, 7 patients). The claims were written from the version of record and the
legends of its supplementary figures, with no figure opened; the paper links no
analysis script, only its toolbox, Letswave, whose code was read. The scalp EEG
claims could be tested, from files that hold one average per participant and
condition, and all eight intracerebral claims are blocked. Many scalp values
match the print closely: individual Z-scores in Experiment 1 run from 2.589 to
11.600 (printed 2.59 to 11.60), the Face Name response exceeds the sum of the
controls at p = 0.041 or 0.037 by baseline reading, with p = 0.015 or 0.014 on
the left and 0.158 or 0.144 on the right, and the controls amount to 68.3% of
the Face Name response on the left and 80.0% on the right as a ratio of group
means (the mean of participants' ratios is 80% and 141 to 142%). The map of that
difference is larger on the left, but over participants the two sides do not
differ (p = 0.27 and 0.28), which the criterion does not ask.
`exp2-harmonic-range` is partial because the second oddball harmonic has Z =
1.93 or 1.74, not p < 0.001, and `exp2-scalp-harmonics-by-condition` because 5,
4 and 3 harmonics are significant against the paper's 5, 2 and 0; no variant of
the whole-scalp Z-score recovers all the printed levels, so how the paper
computed that spectrum is not known. `exp1-task-and-recognition` is partial only
because the questionnaire is missing. `exp2-roi-noise-equal` is not reproduced
with the noise taken around 0.571 Hz alone, where all four versions find a
left-right difference in Face Only and Name Only; with the noise summed over six
harmonics three of four versions would reproduce it, and the reading was changed
after round 1, when the results of both were known. Round 1 also found that the
Z-scores of patient P6 were at the wrong frequencies, and they were removed.
Round 2 found sentences the outputs did not support, which were corrected, and
that contacts P'2 to P'5 of P3 meet the paper's definition of a pure response;
the paper reports no anterior temporal response in P3, and its text would
exclude them if P' is a temporal pole electrode, which is inferred from
coordinates. The notebook ran in 31 s at first and 54 s at the end. The only
failure was the entry check rejecting a literal data path, and while looking
into it the author's search showed one-line excerpts of other entries' helper
files; no result comes from them.

The SEEG files of patients P1, P2, P4 and P5 hold an empty array in every
condition, and five of the seven significant anterior temporal contacts and
seven of the eight posterior ones the paper reports are in these patients
(major). The files of P6, which has the other two anterior contacts, hold 14.9 s
of each sequence instead of 59.5 s, as the recording was sampled at 2,048 Hz but
cut to the 30,471 samples that make 34 identity cycles at 512 Hz (major). No
file says which contacts the paper counted as anterior temporal, posterior
temporal, grey matter or anterior fusiform, so the 196 anterior temporal
contacts cannot be recovered; the 41 posterior ones match the F' electrodes
(major). In Experiment 2a the three condition files of a participant carry the
same event list, with all 12 sequences and no mark of the condition of each, so
behaviour cannot be split by condition (major). The questionnaire on the famous
faces and the patients' task events are not in the dataset (major). The event
codes of the scalp headers are not described; the coordinates the paper prints
for TB'4 of participant 1 and TM'1 of participant 2 are exchanged in the
coordinate files, more likely an error in the paper; the coordinate file of P3
has five rows named "error" and that of P6 a wrong sign for TM4; 39 of the 148
contacts of P7 that have coordinates have no signal channel; the SEEG is low-pass
filtered at 30 Hz, where the paper says no further preprocessing was applied;
and the headers of all 32 scalp participants list an ICA step, where the README
names 3 in Experiment 1 and 6 in Experiment 2 (all minor). In the paper, the
printed F(2,38) = 5.996 for the effect of condition does not fit its p < 0.001
and d = 2.27, which the F of 24.5 to 24.7 found here does, and the Wilcoxon
p-values said to be Bonferroni adjusted match the unadjusted ones. Six questions
are put to the paper's authors: whether the amplitude spectrum is normalised and
doubled, whether the scalp Z-score leaves out the adjacent bin, how the noise was
compared in Experiment 2a, whether the left-right tests were corrected over the
three conditions, over which electrodes the base and whole-scalp oddball
harmonics were tested, and within what time a key press counted as a detection.

The author's points on the protocol: `docs/archives/dryad.md` says to read a
`/tmp/dryad` path that the entry check rejects, and the path was joined from
parts; it does not say what to do when a criterion could give partially
reproduced only because subjects are missing, and the SEEG claims were blocked;
one of the three expected values of `exp1-task-and-recognition` cannot be
computed, and `measured` was left out; judging a claim of absence on the paper's
test alone does not cover an open measure, and the noise measure was treated as
an assumption; "matches under any reading" and "the outcome all readings give"
both apply to numeric claims with open methods, and the stricter rule was used
except where the criterion allows either reading; and `assumed` is defined for
methods the paper leaves open, but was also used for the meaning of undocumented
event codes.
