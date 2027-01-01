# broadway-2018, Broadway et al. 2018

Twenty-four claims reproduced on the dataset, three partially and six not
reproduced; none is blocked. Twelve outcomes rest on an assumption: eleven on
which session was the drug, taken from `Placebo_Sessions.mat` against
`participants.tsv`, one of these also on raw Ospan and one on the attempt's own
rule that reading (a) of unanswered trials decides when the readings differ,
and `omnibus-ancova-condition-by-drug` on raw Ospan alone. Both verification
rounds agreed with all 33 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 1.1.0. The paper, Broadway et al.,
"Dopamine D2 agonist affects visuospatial working memory distractor
interference depending on individual differences in baseline working memory
span" (doi:10.3758/s13415-018-0584-6), gives 1.25 mg cabergoline or placebo in
two sessions to healthy people, 25 in the final sample, and reports that
distractors lower visuospatial working memory capacity (K), that the drug has
no main effect on K, that people with a higher operation span (Ospan) show a
larger distractor decrement under cabergoline, and that this increase goes with
more false alarms at distractor locations (FA-in errors). The claims were
written from the full text without the figure images; the paper reports
behaviour only, so the EEG was not read, and it links no code, though the
dataset holds the task code. Every claim could be tested, but the direction of
the drug effects could not be settled, as the files contradict each other on
the drug order. The sample matches (mean Ospan 67.76, SD 5.349), and K is lower
with distractors by 0.126 to 0.134. Ospan moderates the effect of the drug on
the decrement (F(1, 23) = 14.033, p = .001), and its correlation with the drug
difference is -.616 against the printed -.543, partial because it is stronger
than the tolerance allows; with the order of `participants.tsv` it is +.616.
`kdelta-drug-effect` is reproduced on raw Ospan, which tests the drug at an
Ospan of zero, and does not show a greater average decrement under cabergoline
(paired t test p = .526). `fig3a-ospan-kdelta-placebo` is not reproduced, as
the correlation the paper finds absent under placebo is significant (r = .490,
p = .013), nor is `fig2b-group-tests-not-significant`, as the high-span group
differs between drugs (p = .035), a fragile result that leaving out any one of
8 of its 13 people takes above .05 under reading (a).
`fig4-partial-correlations` keeps the paper's pattern but not its values. With
the task code's score, which takes one hit away for each unanswered target
probe, these three and the partial `fig3c-ospan-kdeltadd` and
`table3-ospan-kdeltadd-subsample` would be reproduced. The other three failures
are on FA-in errors: 22 people made one where the paper has 20, their
correlation with the drug effect on the decrement is -.347 (p = .113) against
-.535, and it does not differ from that under placebo (p = .213).
`table4-fa-in-cabergoline-unique` is reproduced with weak support, under
reading (a) only. Round 1 found that the README supports `participants.tsv`,
which the notebook had left out, that the match to Table 1 makes the higher K
under cabergoline circular, that the conclusions should say which claims the
task code's score would reproduce, and that the paper's use of other probes is
inferred, not shown; in reply the text was corrected and values per person were
printed. Round 2 found a misplaced sentence in the notes on Figure 3A, that the
paper's p of .080 is sensitive to three people and not to one, and that the
match on FA-in errors depends on one error of sub-008 whose place is not known,
which were corrected. One question went to a reader in
`questions/broadway-2018.yaml`, on which side of the median split an Ospan of
68 falls; the claims file was amended so that the printed sizes of 13 and 12
decide, and no outcome changed. The author's run took about 45 minutes, and the
notebook ran in about 1 minute at first and 96 s after round 1. The search for
the trial order did not succeed for five of the 54 sessions.

The files give the drug order in two opposite ways for all 27 people, and
nothing says so (critical): `participants.tsv` and `NSF_Metadata.xlsx` agree
with each other, while `Placebo_Sessions.mat`, which the authors' script
`BP_AFFECT.m` reads, names the other session as placebo. The paper's Table 1 is
matched with the order of `Placebo_Sessions.mat`, and with the other the
paper's main result is reversed; the README, signed by an author, points to
`participants.tsv`, and blood pressure, heart rate, symptoms and people's own
guess of the drug (p = .136) do not settle which is true. The labels of the two
response codes are exchanged in all 54 events files, so that accuracy with the
labels as given would be 11.7% in a task with a chance level of 50%; the
finding was rated critical and lowered to major in round 2. The events files do
not give the squares of the targets, distractors and probe, or say whether a
negative probe lay where a distractor had been, which the FA-in analysis needs
(major); for 49 of 54 sessions the order of trials was recovered by repeating
the task code's shuffle, and it agrees with every recorded trigger and with the
onset jitter (r at least 0.996). The trigger of the first array is missing in 23
of 54 sessions, three probe triggers are missing in two sessions, and the
columns duration, sample, response_time and stim_file are empty in every events
file (minor). In the paper, the printed values on FA-in errors are matched by
the 12 negative probes that were not on a distractor, not by the 13 that were,
if the open error of sub-008 lay on a distractor. The task code `WM.m` scores an
unanswered trial as -1 in the hit count, which the Methods do not say, and with
this score the printed statistics on K are matched, most to every digit; 73
trials have no answer, 44 of them in three sessions, and without sub-009, who
left 19 unanswered under placebo, the paper's two non-significant results are
significant with that score too (p = .013 and .008). The text says Ospan was
normalized, but two printed effects are matched only with raw Ospan and the F <
1 for filtering only with z-scored Ospan. The questions put to the paper's
authors are which session was the drug for each person, whether the flag for
distractor probes was read the wrong way round, on what scale Ospan was entered,
how unanswered trials and rates of 0 or 1 in d' were treated, which N entered
the second comparison of correlations, and whose median the split used and on
which side a score of 68 falls.

The author's points on the protocol: trusting the data does not help when two
files disagree and the values cannot decide, and the order the paper's numbers
fit was used, marked as assumed, with both shown; the rules cap unsettled
problems at major, and the drug order was rated critical because one file is
certainly wrong and nothing shows it; it does not say what standing code in the
dataset has when the paper does not link it, and its scoring was kept as a
variant that never decides; a criterion can contradict itself once the data are
seen, as the median split did, and the printed group sizes were used and a
reader asked; an effect stronger than printed counts against a claim, so
`fig4-partial-correlations` is not reproduced although its pattern holds; the
handover removes only the result cells and the summary, so outcomes are printed
only after the summary heading, while the text on the drug order and the
distractor probes stays in because the analysis needs it; and the rule on seeds
does not cover repeating a program's own random numbers, where it was noted that
no result uses a random draw.
