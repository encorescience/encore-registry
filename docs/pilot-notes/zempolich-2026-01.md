# zempolich-2026, Zempolich et al. 2026

Twenty-six claims reproduced on the dataset, ten partially, ten not reproduced
and eight blocked, all eight for missing data; the five claims that also use
recordings of a non-skilled lever task (`with_inputs`) are counted apart, and
all five are blocked for missing data. 21 outcomes rest on an assumption, among
them that a zone or microzone condition holds every press that lands in the
range, that the permutation test shuffles trial labels within each neuron, and
that a press apex needs a fall of 0.59 mm. The first verification round agreed
with 52 of the 59 outcomes; the author took the verifier's outcome for six of
the other seven and moved the seventh, `fig3e-m2-sustained-error-activity`,
from partially reproduced to reproduced where the verifier had given not
reproduced, after running the equal-window test the verifier asked for. The
second round agreed with all 59, and nothing was proposed after it, so there
was no third round. It pins version 0.261013.2200, the only published version.
The paper, Zempolich, Zhou, Holey, Williams and Schneider, "A shared cortical
manifold links sensory error to motor planning" (bioRxiv,
doi:10.64898/2026.08.02.742317), trains head-fixed mice to push a lever into a
target zone marked by an entry and an exit tone, and reports that auditory
cortex (A1) signals overshoots and undershoots and predicts their correction,
that secondary motor cortex (M2) holds a graded plan of the coming press that
error feedback shifts, and that the two areas share a low-dimensional geometry
that depends on auditory cortex activity and on skill. The claims were written
from the preprint and its Extended Data; the paper links no code and has no
data or code availability statement. Most behavior and laser claims reproduce,
among them the shift of presses with the zone, the corrections after errors
(+1.80 mm after undershoots and -1.52 mm after overshoots) and the fall in
performance under M2 silencing; `fig2b-ac-silencing` is partial, as the fall
against the block after is not significant (p = 0.063), and
`fig1h-improves-within-block` and `ed2d-entry-speed-falls-in-block` hold with
mouse by trial position as samples and fail with mice. In A1, 6.84% of the
exit-tone neurons fire more on overshoots that are then corrected, against
0.80% for uncorrected ones, but decoding the correction from single neurons
(0.589 against 0.428) rests on the paper's circular choice of neurons and is
not significant when they are chosen on held-out trials (p = 0.21). The A1
response counts are higher than the paper's (37.0% against 28.2% for the exit
tone, 499 neurons against 414 for the entry tone), the response to the omitted
tone is highest at 365 ms and not within 75 ms of the apex, the omission
neurons are also active at the start of correct presses, and the overshoot and
undershoot populations share 147 neurons against the paper's 34, about what
independent responses give. The graded planning signal reproduces in M2 (R2 =
0.935 against 0.93) and A1 (0.962 against 0.96), with every press in the range;
with correct presses only, M2 gives 0.724. The deflections after feedback are
partial: undershoots move by +1.2 [-4.6, +6.8], correct trials fall as much as
overshoots by 125 ms, and for presses aimed at zone 2 the gap has closed by the
time of the feedback. None of the eight qualifying recordings shows both
deflections on the nine-microzone axis, the A1 curves do not part after the
feedback, and the execution axes separate by outcome, though partly before the
feedback. The Procrustes distance of A1 and M2 is 0.334 against 0.18, far below
the 0.976 of time-shuffled M2, and the held-out R2 of the shared space is 0.719
against 0.96. Blocked are the training sessions, the tone-omission blocks, M2
activity during auditory cortex silencing and the non-skilled task. Round 1
found that the author had dropped the (+) or (-) suffix of the genotype field,
so that a finding rated critical, that labels were wrong, was false and the
groups were off, and that rank-sum tests on windows of unequal length were
biased; in reply the groups became the paper's 12 and 9 and 4 and 4, which
changed two outcomes, and equal windows gave 173 and 171 neurons for
`fig3e-m2-sustained-error-activity` against 158, a match that depends on the
seed and on the size and place of the window and that round 2 called the
weakest reproduced outcome in the record. Round 2 also found that the text
credited the closing of the gap in `fig3p-m2-error-deflections-toward` to the
feedback, which was corrected, and in the same revision the author found and
corrected an error of their own in the finding on the passive tone times. In
the author's session one population run hung for 50 minutes, most likely from
too many linear-algebra threads, another run was killed for memory, and a 1.8
GB local cache written against the no-download instruction was deleted; the
three notebooks ran in 0.6, 20 and 23 min at first and in 60 s, 42 min and 28
min at the end.

The dataset was converted by CatalystNeuro
(catalystneuro/schneider-lab-to-nwb). In all 34 recordings the spike times and
the raw voltage are on another clock than the trials, tones, licks and lever:
the events lie 750 to 1157 s later, by a different constant in each file, and
nothing in the files says so (critical). The attempt measured each offset from
the tones and corrected it for every neural claim; the electrical artifact of
the tones confirms it within 0.5 ms in 21 recordings, while in five of the nine
M2 recordings it rests on the passive tones played after the task, which leaves
room for a steady drift of at most 17 ms at the first trial. In m54_ses-231030
the spike times also run 1.5 times too long, with the last spike at 4050.9 s in
a raw recording of 2700.6 s (critical). Data the paper analyses are not in the
dataset (all major): the M2 recordings during auditory cortex silencing (533
neurons), as no recording has laser trials; the tone-omission blocks and the
training sessions; and the recordings of the non-skilled task (1326 M2 and 409
A1 neurons), for which no public deposit was found. Lever positions and zone
limits are in encoder counts without a scale, and the scale differs between
files, with zones 6 counts wide in 2023 and 30 in 2024 (major). The rest are
minor. Nothing explains the (+) and (-) suffix of the genotype field, and m67,
m79, m80 and m81, which are (-), can be taken for VGAT(+) mice by the name of
the line. The M2 recordings hold 862 units marked good where the paper has 676,
with no mark of which were left out, while the A1 count (1342) agrees with the
paper. Three encoder series are complex128, many 2023 series have single NaN
samples, the lick signal of two sessions is on throughout, and the eight 2024
auditory cortex laser files list 1000 passive tone times of which 860 are NaN.
The descriptions give the tones as "16 Hz" and "10 kHz" (16 and 8 kHz in the
paper), the sorter as Kilosort 2.5 (Kilosort4 in the Methods) and the zone as 2
mm wide (1.77 mm in the Results), and describe `opto_time_end` as the start of
the laser. In the paper, the Results call the N = 9 of M2 subjects, where
Extended Data Figure 11a and the files show nine recordings from eight mice.
Five groups of questions are put to the paper's authors: the samples of the
rank-sum tests on behavior and licking; how apices and turn-arounds were
detected; what the permutation test shuffles, what counts as corrected and how
the 235 omission neurons were selected; which windows gave the 145 and 158 M2
neurons; and, for the population analyses, which presses form a zone, how the
variance explained is taken, and how equal dynamics and onsets were judged.

The author's points on the protocol: some criteria have no partial outcome, and
the general definition was used at first; it asks for a clock check but does
not say what to do when the check fails; it has no rule for labels that seem to
contradict the paper, a case that round 1 traced to the author's misreading of
the genotype field; tests on bootstrap runs or splits find any small
difference, so a claim of no difference cannot hold with them; a comparison of
bare percentages can pass by one neuron, and the paper's rank-sum test was
used; "moves in its direction" has no threshold, and the 95% interval was
required to exclude zero; it does not cover readings added after the others
were seen; any text edit forces a full re-run, 44 minutes here; and one
`methods_unavailable` finding per open question would be unwieldy, so they were
grouped by topic.
