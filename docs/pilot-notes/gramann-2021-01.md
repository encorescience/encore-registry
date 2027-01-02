# gramann-2021, Gramann et al. 2021

Sixteen claims reproduced on the dataset, eleven partially and thirteen not
reproduced; three are blocked for missing data. Twenty-nine outcomes rest on an
assumption, all 25 on EEG sources and four on behaviour, and ten are marked
seed sensitive. The first verification round agreed with 34 of the 43 outcomes;
seven outcomes changed after it, when the parietal and occipital clusters were
chosen anew, three of them to another outcome than the verifier's, and the
author kept three others against the verifier. The second round agreed with 42
and judged `fig3-parietal-joyr` not reproduced where the record has partially
reproduced, which the author kept with the disagreement recorded; nothing was
proposed after it, so there was no third round. It pins version 1.1.0. The
paper, Gramann, Hohlefeld, Gehrke and Klug, "Human cortical dynamics during
full-body heading changes" (Scientific Reports 11:18186), compares 19
participants who rotated with the whole body in virtual reality (physR) or
turned the view with a joystick (joyR), and reports smaller heading errors
after physical rotation, and source clusters in or near the retrosplenial
complex (RSC), parietal and occipital cortex whose activity varies with
rotation velocity, with wide-band synchronization in physR and alpha
desynchronization only in joyR. The claims were written from the version of
record, its supplement and Figures 1 to 3; the paper links no code, and two
toolboxes it relies on were read for method details. The behavioural claims
could be tested directly, except the three on the sickness and presence
questionnaires, which are blocked. The claims on EEG sources could be tested
only with a substitute for the authors' decomposition, as the dataset holds raw
EEG only: automatic rejection for the cleaning by hand and extended infomax for
AMICA. The mean absolute heading error is 8.87 degrees in physR and 18.90 in
joyR, smaller in physR in all 19 participants (F(1,18) = 30.41, against 33.78
in the paper), and all six means by eccentricity are within tolerance. Reaction
times are 0.479 and 1.134 s, against 0.48 and 1.12 s. Of the behavioural claims
tested, `supp-relative-flip-110` is partial, with two of four crossings within
11 degrees of 110, and `supp-velocity-bins` is not reproduced: the durations
match, but none of the ten bin edges is within tolerance. All ten would be if
the joyR velocity were multiplied by 1.5, as if its 60 Hz data had been taken
as 90 Hz, which the record calls a conjecture. The RSC cluster has 15
participants and lies 14.1 units from the paper's centroid, inside the limit of
17.2, but the parietal and occipital clusters used for the later claims are
24.8 and 35.7 units away, and no seed has both inside, so the claims on them
say little about the paper's sources. Amplitudes fall with velocity in all nine
bands in all three brain clusters and both conditions. The claims on
velocity-graded distances are weak evidence, as shuffled velocity bins often
give the same outcomes (18 of 40 draws for `fig2-physr-narrow-distance`). Most
Figure 3 claims fail for lack of detection with a test of low power. In RSC the
8 to 30 Hz difference between conditions has the paper's sign (-0.96 dB, joyR
minus physR) and misses FDR 0.01 (smallest corrected p 0.034), while at FDR
0.05 and with a cluster-based permutation test, which is not the paper's, it is
significant in all five seeds. `fig3-no-alpha-desync-physr` reproduces, but for
occipital cortex only as a lack of detection. Round 1 found that the parietal
and neck clusters were the same one in the main seed, that the rule for
blocking untestable claims ignored FDR, that the 10 degree categories had an
edge at odds with the paper's figure and that ICLabel cleaning was run under
one reading only; in reply each source got a cluster of its own, by a rule
revised when participant counts were known, the blocking rule was dropped, the
edge was changed and two other ICLabel readings were run. The copy that
verifier read had other clusters than the record, as clustering changes with
the rounding of the machine, and the processor instructions are now fixed.
Round 2 found that the random draw of permutations alone decides
`fig3-parietal-joyr`: of 200 draws 38% give partially reproduced and 62% not,
the exact test gives partially reproduced with no bin to spare, and all four
check seeds give not reproduced. It also found sentences the outputs did not
support, which were corrected. The check seeds use 1,000 clusterings where the
main seed uses 10,000, as five full searches would not fit the time limit, and
the ICA of sub-06 and sub-12 stopped before its tolerance; without these two
participants `supp-rsa-eye` and `fig3-parietal-occipital-difference` would not
be reproduced. The author asked a reader no questions. `behaviour.ipynb` ran in
55 s and `eeg.ipynb` in about 36 min at first, and in 102 s and 45 min at the
end. The author reports no failed run.

In `participants.tsv` the age, sex and handedness of sub-11 to sub-20 are an
exact repeat of those of sub-01 to sub-10, in versions 1.0.0 and 1.1.0
(critical): the file gives 12 women and a mean age of 26.00 (SD 3.89, 21 to
34), where the paper and the README give 11 women and 30.25 (SD 7.68, 20 to
46), so the rows of at least ten participants are not their own. The EEG
recordings are not repeated, and no claim depends on these columns. The answers
to the Simulator Sickness Questionnaire and the Igroup Presence Questionnaire
are not in the dataset, which blocks three claims of the supplement (major).
The other findings on the data are minor. Head tracking frames are missing in
physR, up to 27% of them (sub-16), and sub-06 has a gap of 26.3 s, so time has
to be taken from the latency column and not from the stated 90 Hz. The README
says the original recordings are in `/sourcedata`, which the snapshot does not
hold, and BIDSVersion is "n/a". The PhaseSpace body tracking of physR is absent
for sub-06, sub-13, sub-16, sub-19 and sub-20. The events of sub-01 and sub-02
do not log position and orientation at the markers, so the alignment of their
motion and EEG cannot be checked as in the other 18. The marker strings in
`events.tsv` are not documented. The HTCVive motion file of sub-06 in physR is
stored twice, once outside any session. Channels N29, N30 and N31 are typed EEG
in every recording and hold no signal. The motion `channels.tsv` files give
quaternion components in rad, where they are unitless, and the joyR position in
vm, which is not defined. In the paper, the supplement's text places the larger
signed error in joyR at anti-clockwise 45 and clockwise 135 degrees and its
Figure 1 at clockwise 45 and anti-clockwise 135; the data agree with the figure
(p = 0.0056 and 0.0019, against 0.24 and 0.54). The questions put to the
paper's authors are whether the cleaned EEG or the lists of rejected channels
and segments, the AMICA decomposition and the cluster memberships can be
shared; how the clusters other than RSC were picked, how the ICLabel threshold
of 0.7 was applied and whether the eye and neck clusters were cleaned too; how
the joyR velocity was computed for the bins; whether heading errors were taken
modulo 360 degrees, whether the 3 SD rule applied to absolute or signed errors
and how many comparisons each correction counted; and whether the fine
threshold of the movement detector was that of the Methods or of the toolbox.

The author's points on the protocol: it does not say what to do when one seed
of an expensive step takes minutes, and the check seeds were run with 1,000
clusterings; it does not say which seed applies to a random step upstream of
several claims, and the cluster claim's seed was used for the clustering and
each claim's own for its tests; it covers claims that depend on a blocked claim
but not on one that was not reproduced, and these were tested with a fallback
cluster rule; the claims file's rule of the nearest qualifying cluster can
select a different source, up to 47 units away in the first run; it does not
cover tests that cannot reach significance, for which a blocking rule was added
after the first full run and dropped after round 1; it does not say whether a
claim can be both seed sensitive and blocked; it asks about seeds only, though
a change at the level of rounding also moved the clusters; `measured` does not
fit several values for one expected value, and it was left out for
`supp-relative-flip-110`; the README is part of the run hash, so correcting one
word there forces a full rerun; and `entry.py` needs packages the default
Python lacks, so it was run through `uv run --with`.
