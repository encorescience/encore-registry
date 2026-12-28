# velasquez-2024, Velasquez et al. 2024

Eleven claims reproduced on the dataset, four partially and six not reproduced,
none blocked. Fifteen outcomes rest on an assumption: the 14 ERP claims, on the
filter, mastoid channels, ICA rule and rejection rule the paper does not give,
and `gold-msi-no-relation`, on the choice of Pearson correlations. Both
verification rounds agreed with all 21 outcomes and nothing was proposed, so
there was no third round. It pins Zenodo record 22553919, the only version. The
paper, Velasquez et al., "Music training is related to late ERP modulation and
enhanced performance during Simon task but not Stroop task" (Frontiers in Human
Neuroscience, doi:10.3389/fnhum.2024.1384179), records EEG in 23 participants,
11 with high and 12 with low formal instrument training, and reports a smaller
Simon effect in the high-training group with no difference in the Stroop
effect, a greater N100 difference wave (incongruent minus congruent) in both
tasks, and a greater and earlier N450 in the Simon task. The claims were
written from the version of record and both supplementary files, without the
figures; the paper links no code. All claims could be tested, by rebuilding the
trials from the event markers and reprocessing the raw EEG. Incongruent trials
are slower by 79.5 ms (Simon) and 161.4 ms (Stroop) in 23 of 23 participants,
and the Stroop effect does not differ between the groups (p = 0.881).
`simon-effect-group` is not reproduced on correct trials, which the criterion
asks for (71.95 ms in the high and 86.35 ms in the low group, p = 0.165), but
with error trials included the markers give 44.92 and 60.99 ms (p = 0.037)
against the printed 44.89 and 61.0 ms, so the record says this is not a plain
absence of the effect. The N450 claims in the Simon task fail in all fifteen
preprocessing versions; in the main one the high-training mean is lower at all
three sites (Cz 3.34 against 4.23 uV, p = 0.319) and the peak at Pz is not
earlier (497.5 against 486.0 ms, p = 0.324). The Simon N100 difference is
significant at Cz and Pz, with the low group's means outside tolerance, and is
partial in all fifteen. `n100-mean-amplitude-stroop` reproduces in the main
version (Cz p = 0.039, Fz p = 0.020) and is fragile: four versions give
reproduced, six partially reproduced and five not reproduced. The groups
already differ in the first 30 ms after the stimulus at Cz in the Simon task,
so the difference may not be specific to the N100. The author changed the
rejection rule after seeing results, as the first one (100 uV at any of five
sites) left participant 115 with 12 of 120 incongruent Stroop trials because of
a noisy F7; three outcomes depend on the change, those of
`n100-mean-amplitude-stroop`, `n100-peak-amplitude-stroop` and
`p200-p300-mean-amplitude`, and the record says so. Three claims of absence
fail on a few tests among many (2 of 240 for
`condition-waves-no-group-difference`, 1 of 22 for `other-peak-amplitudes` and
4 of 71 for `other-latency-auc-slope`), and the record treats the first and the
last as establishing no group difference, while the one in
`other-peak-amplitudes`, the Simon N100 at Pz, agrees with the paper's
supplement and goes away under the other peak rule. Round 1 found that the
changed rule, the error trials, slope tests with missing participants and the
peak rule bore on the conclusions, and that the ICA of participant 126 had not
converged; in reply the conclusions were reworded and five preprocessing
versions were added. Round 2 found Simon numbers in the text that did not match
the outputs, and that `f7-f8-no-interactions` fails under the wider ICA rule,
which the record had denied; in reply the text was corrected, and the ICA of
participants 121 and 126, which depended on rounding, was made stable, with no
outcome changed. The author asked a reader no questions. The notebook took
about 7 to 8 minutes at first, and the clean runs after the two revisions took
629 s and 752 s. Reading headers with eight threads triggered Zenodo's rate
limit (HTTP 429), and the helper now reads them one at a time and retries.

The Simon reaction times in `Beh_Musicianship_Simon&Stroop.csv` are means over
every trial with a response, errors included, which nothing in the table says,
while the Stroop means are of correct trials and the paper says incorrect
trials were excluded from both (major): for participant 122 the incongruent
mean is 349.9 ms where the correct trials give 408.1 ms, and the group
difference in the Simon effect is significant with the table's means (p =
0.037) and not with correct trials (p = 0.165). The record does not say which
23 participants the paper analysed (major): its table of groups has 27, of whom
26 have recordings, and the README speaks of 23 participants and 46 recordings
where the zip holds 78 recordings; the sample was found from Table 1 as the
coded participants without 118, 119, 120 and 134. The other findings on the
data are minor. `mus_code_tab.csv` gives no group for participants 102, 107,
125 and 127, whose two tasks are recorded in full, lists participant 134, who
has no recording, and has years of training turned into dates by a spreadsheet
(9-Jun, 5-Mar). StroopA_125 holds the Stroop task and then the Simon task (630
and 615 stimuli) under a Stroop name. The README lists response times and
accuracy for each trial and complete questionnaire responses, but the record
holds only mean reaction times and scale scores, so the Gold-MSI scoring could
not be checked, and no table gives a participant's sex. The event codes are not
explained, and the response codes differ in the ten short Simon files of 101
and 102 from January 2020. In the paper, Table 1 prints the Simon congruent
reaction time with the groups exchanged; its Simon error rates (0.4% to 1.3%)
are far below the incorrect responses in the markers (19% to 22% of incongruent
trials) and close to the rates of trials with no response; the printed F(1,21)
= 6.92 for the Simon effect comes out as 4.99 from the deposited means; and the
printed F of 7.41 for the N450 latency does not follow from the printed means
and SDs, which give about 0.7. Four questions are put to the paper's authors:
how an incorrect Simon trial was scored and whether such trials stayed in the
reaction times and ERPs, which preprocessing settings were used and which
segments and how many trials were kept, what the settings of the peak detection
were and where a slope starts, and which test and scales lie behind the
Gold-MSI statement.

The author's points on the protocol: the expected Simon values come from means
that include errors while the criterion says correct trials, and the criterion
was followed with the other shown as a variant; it does not cover changing an
assumption after seeing results, which was disclosed with the first rule kept
as a variant; running every reading has no limit when raw EEG must be
reprocessed, and the main version and nine others were run at first, mostly
changing one choice at a time; one result among dozens of test families fails a
claim of absence even at the chance rate, and the criterion was applied with
the number expected by chance given; the severity of a mislabelled column that
is misleading alone but revealed by the markers in the same record is unclear,
and it was rated major; the MD5 of a zip that is never read whole cannot be
checked, so the CRC-32 of each file read was checked; and finding the sample
from published means is described only for outside data, so it was recorded as
a deviation.
