# liebherr-2021, Liebherr et al. 2021

Twenty-four claims reproduced on the dataset, one partially and none not
reproduced; none is blocked. The partial one, `fig3-walking-task-differences`,
rests on an assumption, that the larger MMN difference of the Ignore task was
read at the plotted electrodes, Fz and Cz. The first verification round agreed
with 24 of the 25 outcomes and gave that claim as partially reproduced where
the record had reproduced; the author took it. The second round agreed with
all 25, and nothing was proposed after it, so there was no third round. It
pins version 1.1.1, where the paper cites 1.1.0; the two differ only in
`CHANGES` and `dataset_description.json`. The paper, Liebherr, Corcoran and
colleagues, "EEG and behavioral correlates of attentional processing while
walking and navigating naturalistic environments" (Scientific Reports,
doi:10.1038/s41598-021-01772-8), has participants count or ignore deviant
tones while seated in the lab, walking round a sports field or finding their
way on a campus route, and reports that counts are lowest on campus, that the
MMN and P3 are smaller while walking, that counting amplifies the P3 and that
steps are faster and more variable on campus. The claims were written from the
full text and the supplement, without the images of Figures 1 to 4 and without
the authors' code, which is inside the dataset; the author read it there and
it settles several open details. Every claim could be tested, starting from
the deposited single-trial window means and participant averages, as
preprocessing was not repeated. Outcomes are judged on the data as deposited,
which the paper analysed, and the results agree with Tables 1 to 4 to within
0.01: the three-way interaction is chi2(2) = 7.67 in the MMN window and 33.40
in the P3 window, and steps are 18.0 ms shorter in Campus than in the Field.
With the wrong condition labels corrected, three claims would come out
differently. Counted deviants are then more positive than ignored ones in
Campus as well (0.134 microvolts, p below 0.001, against -0.014, p = 0.998),
which would not reproduce `fig4-p3-counted-deviants-same-campus`; the Lab
against Field part of `mmn-counting-effect-differs-from-field` is gone (p =
0.80); and step time is 5.8 ms longer in Count (p = 0.0275), which would make
`table3-no-task-effect-on-gait` partial. That last claim is reproduced only
because the authors' code uses the raw median absolute deviation, as two of
the eight readings find a task effect on variability. The partial claim holds
for the P3, but the MMN difference is larger in Ignore at Fz (-0.69 against
-0.46) and not at Cz (-0.71 against -0.77); over the frontal electrodes it
would be reproduced. The missing P3 effect for ignored tones in Campus (p =
0.588) rests on the correction over 66 pairs, without which p = 0.032, and
with one mean per participant the counting effect on the P3 is not significant
in any environment of the deposited sample. Round 1 found that the wrong
labels and late responses had to accompany the results they change, that the
gait readings disagree, that very small p-values rest on the variation between
trials and that convergence was not shown; in reply a model with a
by-participant slope of the stimulus and paired tests over participants were
added, the window means were checked against the epochs for all 36
participants, and the convergence check exposed fits that stalled from one
starting point, so the optimizer was corrected, with no conclusion changed.
Round 2 found sentences the outputs did not support, among them that over all
31 electrodes the MMN difference is no larger in Ignore, which were corrected.
The author asked a reader no questions. The author's run took about 55
minutes, and the notebook ran in 163 s at first and 203 s at the end. One full
run stopped on a syntax error, the first attempt record was invalid YAML and
the OpenNeuro API returned a few 502 errors, so the helper now retries.

The environment labels of the tone events contradict the accelerometer in
seven participants (sub-08, 20, 25, 26, 31, 32 and 41), with segments labelled
Field or Campus recorded while seated and one labelled Lab while walking, and
in sub-25 Count and Ignore are exchanged as well (critical); the deposited
single-trial windows of the five who are in the ERP analysis carry the same
labels. The trigger-corrected tone markers of sub-30 are not from its
recording: none of the 4500 is at a marker of the raw file, and its deposited
averages are nearly flat (0.11 microvolts, against 0.64 to 2.45 in the 35
others) (critical). In sub-01 to sub-04 the deviant minus standard wave comes
136 to 172 ms later than in the other participants, so their MMN and P3
windows hold other parts of the response (critical); the cause is not known,
as the dataset has no recording of the sound to compare the markers with.
`participants.tsv` gives the wrong place of the Lab in 10 of the 83 orders of
environments that can be checked, which files counts under the wrong
environment (critical), though correcting it changes none of the three count
outcomes. The first three are in every version from 1.0.1 to 1.1.1 and the
fourth in all five versions. The log of sub-07 is of another session than its
EEG, starting on 2017-12-20 against 2018-01-02 (major). The other findings are
minor. The Ignore blocks in the Lab have no labelled tones for sub-24, the
last condition of sub-02 has 645 of 750 tones, and some EEG, EEGLAB, channel
and tone label files are missing for sub-05, 06, 31 and 32. The events files
give onset as a sample number and duration as 1 for a tone of 150 ms, with no
`events.json`, the main-tree events of sub-01 have only unlabelled markers,
and `channels.tsv` is not UTF-8 and lists the accelerometer axes as EEG
channels in microvolts. Two questions are put to the paper's authors: at which
electrodes the accentuated MMN of the Ignore task was read, and how the lag of
the trigger device was measured, whether it was checked for the first four
participants and how the markers of sub-30 were made.

The author's points on the protocol: it says to trust the data but not what to
do when labels are shown to be wrong, and the outcomes were judged on the
deposited data with the corrected results beside them, a choice that decides
three outcomes; it says to pin the version the paper cites where the task
named 1.1.1, which was used; readers cannot open code that is inside the
dataset, so the claims file lists as open details that the code settles; it
does not say which wins when readings disagree and the code settles the
choice, and the code was followed without marking the outcome as assumed; it
has no rule on how far to check deposited derivatives; the severity of the
late responses was unclear, as the effect is plain but its cause is not, and
they were rated critical; the handover removes result cells and the summary
but not the notebook's header, which gave away conclusions and was rewritten;
and it does not cover caching during development, for which parsed tables were
kept in a temporary folder and then deleted.
