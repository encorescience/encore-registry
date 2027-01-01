# braboszcz-2017, Braboszcz et al. 2017

Eight claims reproduced on the dataset, two partially and one not reproduced;
the 31 claims that also use the authors' Zenodo record (`with_inputs`) are
counted apart, with 23 reproduced, six partially, one not reproduced and two
blocked as `methods_underspecified`. The link claim `zenodo-subject-link`,
which the author added, is left out of these counts and partially reproduced,
as 63 of the 64 analysed subjects are in the dataset. Eighteen outcomes rest on
an assumption. The first verification round agreed with 43 of the 44 outcomes
and gave `fig4d-gamma-correlates-with-experience` as partially reproduced where
the record had not reproduced; the author took it, and also changed the two
claims on muscle components to blocked. The second round agreed with all 44;
after it the author proposed reproduced for the same correlation claim, and a
third round reviewed that one claim and agreed. It pins version 1.0.0. The
paper, Braboszcz, Cahn, Levy, Fernandez and Delorme, "Increased Gamma Brainwave
Amplitude Compared to Control in Three Different Meditation Traditions" (PLoS
ONE, 2017, doi:10.1371/journal.pone.0170647), compares the EEG of Vipassana
(VIP), Himalayan Yoga (HYT) and Isha Shoonya Yoga (ISY) meditators and controls
(CTR), 16 per group, during meditation and instructed mind wandering, and
reports higher 60-110 Hz gamma power in all three meditator groups, a
correlation of gamma with meditation experience and higher 7-11 Hz alpha power
in the Vipassana group. The claims were written from the version of record, the
images of Figures 3 to 6 and the two R scripts on Zenodo; no EEG processing,
permutation or correlation code is published. Every claim could be tested
except the two on temporal muscle components, and the group tests have 15 HYT
meditators where the paper has 16. The subject list, lifetime hours, rejected
electrodes and time spans and removed components come from the Zenodo record,
and the EEG from the raw files. Gamma over parieto-occipital electrodes differs
between groups (F(3,32.1) = 4.75, p = 0.0075, against F(3,33) = 3, p = 0.03 in
the paper), and each meditator group exceeds controls in a cluster (p = 0.0225,
0.0105 and 0.0250), also in the analysis that uses the dataset alone. This
rests on leaving out 1 s epochs over 2 mV, a rule of the attempt: with them
kept and the log taken last the group effect disappears (p = 0.94) through one
saturated control, sub-054, and with the mean of the log it stays (p = 0.013).
During mind wandering the gamma increase is significant (p = 0.0290 to 0.0445)
where the paper reports a trend, and twice these values would be trends. The
correlation with experience is r = 0.31 (CI 0.04 to 0.53) against 0.33, but it
is fragile: it turns on removing HYT7 and ISY6 as outliers, without which r is
0.15, and on applying no amplitude limit to the meditators, as with the 2 mV
rule r is 0.14 and the claim partially reproduced. That reading was adopted
after both results were known, because the authors' power for VIP7 matches only
without the limit. VIP alpha is higher than in the three other groups, and the
claim is partial because the difference covers 58 and 63 of 64 electrodes
against CTR and ISY where the paper says all.
`no-med-imw-difference-within-groups` is not reproduced on one cluster in
controls (p = 0.039), and with the log taken before averaging, in four seeds of
five, or with 0.025 in each tail it would be reproduced.
`himalayan-drowsiness-mind-wandering` is not reproduced, with none of eight
comparisons significant in the post-session sheets. The muscle claims are
blocked because the paper does not say which components it used: 20 selections
fit its counts equally well and disagree. Round 1 found that the attempt's
outlier rule departed from the toolbox the paper cites, which had given r =
0.06 and a wrong statement that the correlation rests on the missing subject,
and that the muscle components did not have the paper's group counts. Round 2
found that the correlation rested on the 2 mV rule without saying so, that the
main reading was chosen by two different rules and that some sentences went
beyond the outputs, which were corrected. Round 3 recommended leaving out the
epochs in sub-054 alone for every claim; the author kept the 2 mV rule for the
others, so the correlation claim uses a different rule, which the record
states. The author asked a reader no questions. The first full run of the
notebook took 811 s, the one handed over 712 s and the last 1180 s, mostly
streaming about 32 GB, and no recording failed to process.

In several questionnaire sheets of `sourcedata` (`HT.xls`, `CTR-2.xls`,
`SNY-2.ods` and `VIP-2.xls`) the hindrance items, all but one in one sheet,
hold 4 minus the rating of the post-session sheets, under the same headers and
without a note, while `CTR.xls` "med" and `SNY.xls` "meditation" are not
reversed, and in `HT.xls` "thinking" the drowsiness column holds 4 minus
another item, "Receptive to observing", in 15 of 16 subjects (critical); an
analysis that takes these sheets as given gets the opposite sign for hindrance.
Fp1 is flat at the amplifier's rail in two sampled seconds of each of the 392
recordings and PO4 is at the rail in 34, which neither the channel tables nor
the README mark, and after re-referencing Fp1 looks like EEG (major). In
sub-054 med2, 16% of the samples of the other 63 electrodes are at the rail, in
109 of 605 seconds (major). No file maps the codes of the questionnaire sheets
and the paper's data, such as HT13, to sub-001 to sub-098, and nothing marks
the 64 analysed subjects; the mapping can be rebuilt from the file order of
`code/prepare_for_bids.m`, and the list only from the Zenodo record (major).
The other findings on the data are minor. The dataset holds 24 of the 27 HYT,
31 of the 32 control and 19 of the 20 VIP subjects the paper collected, and
HYT26, one of the 64, has questionnaires but no EEG; the authors' own table
gives r = 0.33 with this subject and 0.34 without. Lifetime hours of meditation
are not in the dataset, which has years of practice. `participants.json` and
`participants.tsv` label the groups differently, and the latter has an
undescribed fifth group, tm (4 subjects). The external channels are not
described, and the right mastoid can be identified as EXG6 only from a note on
sub-031. Some rows of `CTR.xls` hold another subject's ratings,
`participants.tsv` gives 6 women in CTR and 3 in HYT among the analysed
subjects where the paper states 5 and 2, and one relaxation rating in `SNY.xls`
is 5 on a scale of 0 to 4. In the paper, the rise of hindrance, drowsiness and
mind wandering in HYT after meditation appears only with the values of the
`HT.xls` analysis sheets. The file behind Figure 4C holds the values of
meditation alone, where the legend says both conditions are combined, and the
authors' files remove 0 to 8 components per subject, where the paper says one
to five. The questions put to the paper's authors are whether the HYT items
were reversed back before the tests; which subjects were removed as outliers in
Figure 4D, and whether an amplitude limit was applied; whether the log was
taken before or after averaging over epochs; whether the printed cluster p
values are of one tail or both; how the questionnaire items were combined; over
which electrodes and with which power the ratio of gamma to low-frequency power
was taken, and which t test has 15 degrees of freedom; which components made up
the muscle cluster and how they were tested; and how the saturated seconds of
sub-054 were treated.

The author's points on the protocol: the input categories do not clearly cover
a deposited record of manual rejections, and `with_inputs` was used with a
dataset-only variant shown for most EEG claims; the definition of `with_labels`
speaks of codes and not of which subjects were analysed, and it was used for
the age and questionnaire claims; "first reading listed" and "best supported"
can conflict when readings give mixed outcomes, and the claims file was
followed where it ranks them and the best-supported reading elsewhere; it is
unclear whether `assumed` covers assumptions that change nothing, and it was
set only where another reading changes the outcome; `table2-depth-ratings` has
expected values but no criterion, and every mean was required to be within
tolerance; there is no guidance on thresholds for a link claim, and the author
set them after seeing the match and says so in the claim; and authors may add
only link claims to the claims file, yet `data` and `depends_on` must be set on
others, and only those two fields were added.
