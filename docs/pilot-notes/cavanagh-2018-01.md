# cavanagh-2018, Cavanagh et al. 2018

Twenty-three claims reproduced on the dataset, eight partially and four not
reproduced; none is blocked. Sixteen outcomes rest on an assumption, most often
the rule for removing blinks, the medication label of one patient or the
amplitude as the classifier's feature, and five are marked seed sensitive. The
first verification round agreed with 32 of the 35 outcomes; it read a copy run
on another processor, where the ICA of a few recordings ended in another
solution, and gave the two claims on the OFF correlation of Figure 2C as
partially reproduced where the record had not reproduced, and
`fig6c-off-correlation-grows` as partially reproduced where it had reproduced.
The author kept all three, and the second round agreed with all 35. The author
then proposed five changes from a run on another machine, and a third round
agreed with none of them, as the executed copy did not print the numbers they
rest on; the verified outcomes stand and the proposals stay in the record as not
agreed. It pins version 1.1.0. The paper, "Diminished EEG habituation to novel
events effectively classifies Parkinson's patients" (Clinical Neurophysiology,
doi:10.1016/j.clinph.2017.11.023), records EEG in a three-stimulus auditory
oddball task from 25 people with Parkinson's disease (PD), ON and OFF
medication, and 25 matched controls, and reports that the response to novel
sounds habituates in controls and not in PD, that this change goes with years
since diagnosis OFF medication, and that a classifier on the novelty response
separates the groups with up to 82% accuracy. The claims were written from the
accepted manuscript and the authors' scripts, without the figures, so values
shown only in figures are not held to. Every claim could be tested, but the
authors picked blink components by eye, so the two automatic rules in their
script were run in place of that choice. The classifier reaches 84% for OFF
against controls with novel sounds (82 to 84% over five seeds), and novelty is
the best condition in both states, but ON (68%) and OFF (82%) differ by 14
points where the criterion allows 8.2. The habituation of the ERP does not
reproduce as worded: from the first to the last third of novel trials the
voltage at Fz tends to rise in controls (+0.86, p = 0.146) and falls ON
medication (cluster at 650 to 826 ms, p = 0.009), the opposite of the paper's
words, and only ON differs from controls in the cluster test (p = 0.031, OFF p =
0.100). `fig2b-laplacian-frontal-midline` and
`fig4c-habituation-not-one-component` are reproduced only in the sense that a
difference exists, in that opposite direction, and do not support less
habituation in PD. Phase consistency does behave as worded: it declines in
controls (p = 0.003), does not change significantly in PD, and declines more in
controls than OFF (p = 0.029). The OFF correlation with years since diagnosis is
0.39 (p = 0.054) and 0.32 without the outlier, against 0.50 and 0.43, and falls
on either side of 0.05 with the blink rule, the medication label and the
machine. `habituation-novel-only` is fragile, as the other blink rule and both
ICA restarts give a change for standards in controls. The evidence that
classifier confidence goes with years since diagnosis ON and not OFF is weak: it
holds with Spearman (ON 0.43, p = 0.033) and not with Pearson, under two of five
seeds, and the two states are not shown to differ. With a 1 Hz high-pass filter
the P3a trend goes away but does not reverse. Round 1 found that the blink rule
was weak in 25 of 75 recordings, that the direction of the change had to be
stated and that the claims on classifier confidence and on the number of
features were unstable; in reply checks with a filtered eye channel, ICA
restarts, bootstraps and further trial draws were added. Round 2 found numbers
on Figure 7 from another run than the executed copy, and the statement that
machines agree was withdrawn; round 3 found the same fault more widely, and the
text and record were rewritten from one executed copy. The cause of the
difference between machines was not found. The author asked a reader no
questions. The first full run failed after 60 minutes, because numpy was loaded
before the one-thread limit was set; the notebook then ran in 28 minutes, and in
47 minutes at the end.

The onsets of standard and target tones in the events files are triggers, and
the tones sounded 450 ms later, while novel sounds started at theirs; neither
the README nor the sidecars say so, and ERPs made from the onsets as given are
450 ms late for two of the three sounds (major). The files disagree on which
session of sub-018 was ON medication: `participants.tsv` and
`code/PDDys_4BIDS.xlsx` say session 1, and `code/ONOFF_4Oddball.mat`, which the
paper's scripts read, says session 2 (major). The first two fit the paper's 13
patients who were ON first, and six claims change outcome with the label.
Session 1 of sub-009 holds 63 of 200 sounds, as the second file that the paper's
code merges for it is not in the dataset, so it cannot be used for change over
the task, and nothing in the README or `participants.tsv` says that it is cut
(major). The other findings on the data are minor. In 10 of 75 recordings the
VEOG channel has little in common with the frontal electrodes, and whether these
people blinked little or the channel failed cannot be told. Participant 892 has
a target count of 75 for a block with 15 targets, participant 896 has none, and
the sheet does not say from which visit the patients' counts are. The task is
named Rest in every file name, although each recording also holds the oddball
task, and the types and units of all channels are n/a. In the paper, the
Methods and the code take the change over novel trials as first minus last
third, while the legend of Figure 2 says last minus first and the words of the
Results fit only that, so the words on the direction of the ERP effects may be
reversed. The features called 1 to 50 Hz run from 0 to 64.5 Hz, and about 11 of
50 per electrode are copies of lower ones. In the paper's code, the trials of a
set that was cut to size are left in shuffled order before they are split in
thirds, and with that order neither trend of Figure 6C appears; the code also
differs from the Methods in the number of PCA factors, the P3a measure, the
wavelet width, the number of permutations and the use of amplitude for power.
The questions put to the paper's authors are which blink components were removed
and whether the ICA weights could be shared, which sign Figure 2 shows, whether
the features were amplitude or power, which correlation was used with
confidence, how the difference between thirds was formed and whether the thirds
were in order of time, when patient 820 (sub-018) was ON medication, whether the
missing file of patient 810 (sub-009) can be added, and from which visit the
target counts are.

The author's points on the protocol: it does not cover labels that conflict
inside a dataset, and the best-supported file was taken as an assumption and the
other run as well; it does not cover a cut recording in a matched design, which
was used in whole-task averages and left out of analyses of change, with the
alternatives run; it does not say how seeds and readings combine, and the five
seeds were run on the main reading only; the target-count criterion has no
partial outcome, and partial was recorded as two of its three values match;
claims that share one computation, as on Figure 7, conflict with one generator
per claim, and they share that of the first; the paper's code and tables sit
inside the dataset and were treated as dataset files, not as outside inputs; it
has no rule for fewer repeats in costly variants, and the Figure 7 variants used
20 where the main reading used 50; and the handover removes conclusions but not
outcome labels, so the verifier sees the criterion's result in round 1.
