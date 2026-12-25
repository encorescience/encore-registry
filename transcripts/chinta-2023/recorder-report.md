# chinta-2023, Chinta et al. 2023

Fifteen claims reproduced on the dataset, six partially, one not reproduced and
18 blocked, ten for missing data and eight for insufficient metadata. Nineteen
outcomes rest on an assumption, all of them on a contact index the author built
from whisker curvature to say which surface movements gained (GoW) or lost (LoW)
whisker contact, as neither the files nor the paper list them; the index is not
checked against video. Two outcomes, `fig6a-chance-before-motion` and
`fig6d-accuracy-follows-contact-change`, change with the random seed. The first
verification round agreed with 39 of the 40 outcomes and gave
`fig6d-accuracy-follows-contact-change` as partially reproduced where the record
had not reproduced; the author took it, and also moved `fig5b-whisking-stable`
from not reproduced to reproduced after a point the round raised on the order of
scaling and averaging. The second round agreed with all 40, eight of the tested
outcomes and one blocked one with low confidence, and nothing was proposed after
it, so there was no third round. It pins version 0.230806.0034, the only
published version. The paper, Chinta and Pluta, "Neural mechanisms for the
localization of unexpected external motion" (Nature Communications,
doi:10.1038/s41467-023-41755-z), records single units in the superior colliculus
of head-fixed mice running on a treadmill while a surface moves against their
whiskers, and reports that external motion evokes a transient response when a
whisker gains or loses contact, that this response is larger than the activity
of self-generated touch and habituates with repetition, and that the population
encodes the location of the surface. The claims on the main experiment (12 mice,
873 units) could mostly be tested; those on external against self-generated
touch (Figures 3 and 4), on two movement velocities, on running speed and on
spike amplitude could not. The claims were written from the version of record
and its supplement without the main figures or the Source Data file, and the
paper links no analysis code. 61.8% of neurons respond to surface movement
against 67 ± 6%, but only when each movement type enters the ANOVA alone;
pooling the trials gives 44.1%, and the same test before movement calls 11.9 to
14.1% responsive. The transient response is larger than the self-generated one
in all 24 readings (14.5 against 10.8 spikes/s), which agrees with the Results
and not with the legend of Figure 2C, whose labels appear to be exchanged. It
declines with repetition (p = 2.1e-12 over 255 neurons, though p = 0.061 over the
10 mouse means) while the self-generated response does not (p = 0.18), and the
selected GoW movements are 67.4 s apart against 67 ± 5 s. Movements without a
contact change still make 17.0% of neurons transient, against 61.4% for GoW/LoW
movements and the 5% the criterion allows, so
`fig2a-no-transient-without-contact-change` is partial. Trimming lowers the
responsive share from 77.4% to 27.0%, where the paper has 59% to 6%, and in M38
18 of the 23 points come with fewer trials. In M42, taken as the example mouse,
decoding peaks at 89.4% with simultaneous trials, just inside 99 ± 9.9%, and at
95.9% with the toolbox defaults, which fail the timing condition; accuracy before
movement is 36.5% against a limit of 36.7%, and 4 of 10 runs are outside. The
external selective and self-responsive groups peak at 70.6% and 95.3%, not
equally high. The three groups of Figure 6D give 55.4, 45.6 and 46.7% against 94,
71 and 56% at the adopted contact threshold of 2, where their order fails; it
holds at the five other thresholds, which the outcome follows.
`figs4e-gow-whisker-number` is not reproduced on a small difference (12.8 against
11.9 spikes/s) that depends on the measure, and `figs8d-whisker-map` reproduces
in M41 with two movements that both go caudally, so the paper's rostral and
caudal pair was not tested. Round 1 also found that the start of trimming in M38
was assumed, that decoding had been run at one contact threshold only, that the
timing condition of `fig6a-decoding-accuracy` was never evaluated and that the
reason given for blocking the Figure 3 claims was partly wrong; in reply the
readings were rerun for two other trial selections in M38 and at six thresholds,
the condition was evaluated, and the seven Figure 3 claims that depend on touch
onset moved from `methods_underspecified` to `metadata_insufficient`. Round 2
found sentences the outputs did not support, among them that fewer trials do not
explain the fall after trimming and that the electrode table does not separate
the shanks, which were corrected. After the first full run the author had
changed `fig3e-external-over-self-gow` from reproduced to blocked, and the six
claims that depend on it, as the self touches found in M50 were not touches. The
author's run used about two of its five hours, and the notebook ran in about
12.5 minutes at first, over the ten-minute aim, and in 24 minutes at the end.

Nothing in the files says which surface movements gained or lost whisker
contact, which whisker was gained, which whiskers were tracked or when a whisker
touched the surface, and most of the paper's analyses start from these labels
(major). Two of the four mice of Figure 3 are present (M50 and M52), and the
matched touch experiment of Figure 4 (2 mice, 74 neurons) and the two mice
recorded at two velocities (33 and 81 neurons) are absent; the 12 mice and 873
units of the main experiment are complete (major). Running speed is in no file,
though the paper reports it and uses it to select data, and nothing marks
running or rejected trials (major). Trimming is not marked in sub-M38, whose
video ends at trial 205 and whose last 51 trials are probably the trimmed ones,
though responses persist until about trial 234, so an analysis of all its trials
mixes the two conditions (major). The units table has no spike amplitudes or
waveforms (major). The x, y and z columns of the electrodes are all described as
"my description", and by the NWB convention x orders the shanks of sub-M41
opposite to the paper, so a map made from x alone may be reversed; M26, M27 and
M29 have 64 channels on 4 shanks where the Methods describe a 3-shank,
128-channel probe (raised from minor to major after round 2, which did not
review that rating). The minor findings are whisker angles of sub-M36 and
sub-M37 in radians labelled degrees, whisker label positions that look like
pixels labelled mm, and curvature labelled degrees; surface positions labelled mm
that hold inches, and a first trial of sub-M45 with the wrong location; the
control flag for trimming set on single trials of sub-M29, sub-M41, sub-M42 and
sub-M52 that trimming cannot explain; two trials of sub-M29 with location 0 that
hold movement times; no video for the last 20 trials of sub-M37 and the last 51
of sub-M38; video at 250 frames/s in sub-M26 and sub-M27 where the Methods give
500; surface movements of about 210 to 690 ms where the peer review file gives
about 175 ms; and a strain of EMX or DRD where the Methods say CD-1, with M50 and
M52 19.8 and 20.8 weeks old against 9 to 15. In the paper, the legend of Figure
2C contradicts the Results and prints "p = 526". The questions put to the
paper's authors are which movements were GoW, LoW or no change in each mouse,
with the whiskers engaged and the mice of the Figure 6D groups; how movements
entered the ANOVA; how touch onset was found and over what period the self-motion
rate was taken; which GoW movement was used for habituation and where neurons
both transient and sustained belong; at which trial M38 was trimmed, which mouse
Figure 6A shows and which movements gained C1 and C3; whether the labels of the
Figure 2C legend are exchanged; and over what range whisker position was
normalized.

The author's points on the protocol: it does not say what to do when one of two
expected values cannot be tested, and the claim was blocked with the other value
reported; it has no rule for choosing among many crossed readings when one open
choice feeds most claims, and one set was adopted throughout with the others
shown; it does not say whether "within tolerance under a reading" still counts
when most readings fail, and the criterion was applied as written with the
counts given; a claim that depends on a blocked claim must be blocked even if its
own result is consistent; it does not say how to check a detector the paper
leaves undescribed, and the step of the population rate at onset was used; it is
unclear whether `assumed` applies when all the readings run agree; it gives no
advice on caching during development when nothing may be written to disk, and the
files were streamed again each time; the header table must list blocked claims,
so the verifier's round 1 package shows them; and the example entry follows an
older protocol, so its findings lack `severity` and `output`, and the schema was
used instead.

---

Most of the paper's findings on how the mouse superior colliculus responds to a surface moving against the whiskers held up in this data, but its comparison of external with self-generated touch onsets could not be tested. The transient response to external motion exceeded sustained activity during self-generated touch and weakened with repetition, and population activity encoded surface location. That only gained or lost whisker contact evokes this response held in part: 17% of neurons also responded without a contact change, possibly because contact was inferred from whisker curvature. Decoding was best in mice with more contact changes under most contact thresholds, but less accurate than reported. The touch comparisons lack touch times and several mice.
