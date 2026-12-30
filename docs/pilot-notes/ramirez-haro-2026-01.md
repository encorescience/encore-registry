# ramirez-haro-2026, Ramirez-Haro et al. 2026

Six claims reproduced on the dataset, three partially and one not reproduced,
and four are blocked for missing data. Seven outcomes rest on an assumption, as
the paper states no Bayes factor threshold, no minimum duration and no rule for
an onset, a drop or a peak, and does not say that accuracies are smoothed or
that partial and full images are pooled; the readings are those of the claims
file, drawn in part from the authors' code. Both verification rounds agreed
with all 14 outcomes and nothing was proposed after the second, so there was no
third round. It pins version 1.0.0, the only snapshot. The paper, Ramirez-Haro
et al., "The neural processes of illusory occlusion in object recognition"
(Journal of Vision 26(8):4), shows partial and full object images with Kanizsa
inducers that are aligned, so that an illusory shape appears, or misaligned,
and reports from two online experiments and the EEG of 29 participants that
alignment does not change recognition of partial objects, that the illusory
shape can be decoded from 150 ms after stimulus onset, and that object and
category information arises earlier, from about 100 ms. The claims were written
from the article text and the authors' repository (commit 6749109), without the
published figures. The ten EEG claims could be tested, on 27 participants, and
the four on the behavioral experiments could not. Alignment is decoded from
148.9 ms with a Bayes factor above 2 and 149.9 ms above 6, with a largest group
accuracy of 0.5058; partial images alone give 176.9 ms, which would make the
claim partial, and unsmoothed accuracies give no run of 9 samples, which would
make it not reproduced. Object decoding is above chance in both conditions but
starts at 76.9 ms (aligned) and 85.9 ms (misaligned), before the tolerance of
90 to 110 ms, and category decoding starts at 557.9 and 189.9 ms, or 112.9 and
114.9 ms on the accuracy curves, so both onset claims are partial; the aligned
category onset is unstable, at 150.9 ms without sub-12. Objects lead the
illusory shape by 72.0 and 63.0 ms, inside 25 to 75 ms, but by -8 and -13 ms on
the curves. The two time course claims reproduce under measures the claims file
had to supply. Category decoding shows no run of 9 samples with a Bayes factor
of at least 3 between aligned and misaligned inducers (largest 3.44), though
the 12 folds of the authors' code would give two such runs and make the claim
not reproduced. The brief advantage of misaligned inducers in object decoding
reproduces, with Bayes factors of 902 at 105 ms and 492 at 222 ms.
`fig4c-object-no-sustained-effect` is not reproduced because that early effect
lasts 13 samples, 99 to 111 ms, against the limit of 9; it is the effect the
paper itself reports around 100 to 110 ms and calls not sustained, so the
disagreement is about the word and not the data, and a limit of 14 or more
would make the claim reproduced. The peak claim is partial, as category peaks
after the onset of the illusory shape in both conditions and object, at 107 ms
with misaligned inducers, does not. The author asked a reader one question, in
`questions/ramirez-haro-2026.yaml`, whether the limit of 9 samples should be
longer; the reader kept it, as no longer limit has support in the paper or the
code, and no outcome changed. Round 1 found that the "sustained" outcome turns
on an assumed duration, that the category result depends on the folds, that the
partial-only variant was not carried into the dependent claims and that a check
of the object names had failed silently; in reply the check was corrected, the
variants were added and the conclusions reworded. Round 2 asked for one policy
on what counts as an assumption, which flagged two more claims,
`fig3-alignment-decodable` and `object-category-peak-after-illusion`, and found
statements that were overstated or incomplete, among them that the alignment
claim would fail without smoothing, which were corrected. Applying that policy
also showed that unsmoothed curves would make the peak claim reproduced under
one combination of readings, which the verifier has not seen. The author's
notebook took 26 minutes and the last run about 18 minutes. One preparatory run
stopped on the short file of sub-12, which is how the truncation was found, and
the full notebook was run again to correct a 0.1% error in the Bayes factor
integration, with no outcome changed.

The two online behavioral experiments (138 and 61 participants) are not in the
dataset, though its README says two behavioral experiments were run, and no
other public copy was found, which blocks four claims (major). The recording of
sub-12 is cut short: its header declares 2508 s and the file holds 1987.3 s, so
926 of its 4458 events have no complete epoch, and its 19 complete sequences of
24 were used (major). The other findings on the data are minor. sub-06 and
sub-23 are listed in `participants.tsv` but have no recording or events, and
nothing says why. sub-22 has a recording but no events file, again without
explanation; the paper's code names it as the participant excluded for a
technical error, and its triggers mark stimulus onsets with one code, so the
stimuli cannot be recovered. This leaves 27 usable participants against the
paper's 29. `time_stimon` and `time_stimoff` are described as relative to the
start of the EEG recording but are on another clock, consistent with that of
the stimulus computer, and differ from `onset` by -98 to 235 s; `onset` and
`onsetsample` are right. The events sidecar describes `presentationnumber` and
`stimdur` where the columns are `presentation_number` and `stimduration`,
`participants.json` describes `sex` where the column is `gender`, the stimulus
file names carry the conditions with no key, the channels are labelled A1 to
B32 with no `channels.tsv`, and eight external channels of sub-26 are not
described. The README and the EEG sidecar say participants pressed a button at
every target, while the paper says they counted the targets and typed the
number after each sequence, and the events files hold no responses of either
kind. In the paper, the Methods leave out one of 24 sequences, while the code
does so for alignment only and uses 12 folds of two sequences for category and
object; with 12 folds the object onsets come to 83.9 and 84.9 ms, near the 83
and 85 ms the authors' notebook prints. The paper's counts of 23 women and 1
nonbinary among 29 participants seem to include the excluded one, as
`participants.tsv` has 22 women without sub-22. Three questions are put to the
paper's authors: which threshold, duration and curve give the onsets, the drops
and the judgement that the object effect is not sustained, whether 24 or 12
folds were used for Figure 4, and whether the published Figures 3 and 4 come
from pooled images and smoothed accuracies, as in the code.

The author's points on the protocol: the rule of several readings is switched
off for claims of absence, but the paper gives no threshold for them, and the
claims file's rule was applied and the outcome marked assumed; it is unclear
whether `assumed` applies when the assumption sits in the criterion itself, and
it was set where the open choice could change the outcome; one expected value
can apply to two conditions while `measured` takes one, and the aligned value
was recorded with the other in the notes; no finding kind or severity example
covers truncated files, and `format_error`, major, was used; missing
participants fit both "trials missing" (major) and "small difference in counts"
(minor), and minor was chosen; a reader may be asked only about a misreading,
and the question on a criterion that conflicts with the paper's own description
was asked anyway; equivalent faster routines are not mentioned, and they were
listed as a deviation and checked against MNE and scikit-learn; and the
`dataset`, `paper` and `asked` fields of the question file are not in
`questions/README.md`, and were copied from existing question files, of which
the first lines of three were opened, with nothing on this paper.
