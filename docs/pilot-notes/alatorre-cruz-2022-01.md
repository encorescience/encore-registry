# alatorre-cruz-2022, Alatorre-Cruz et al. 2022

Nine claims reproduced on the dataset, one partially and eight not reproduced;
ten are blocked, all for missing data. Twelve outcomes, all those tested on the
EEG, rest on an assumption: the paper removed components and segments by eye,
and automatic rules stand in for that (ICLabel for the components, repair of up
to nine channels within a segment), with a window width, the set of tests
corrected together and the sLORETA settings also assumed where they apply. Both
verification rounds agreed with all 28 outcomes and nothing was proposed after
the second, so there was no third round. It pins version 1.0.0. The paper,
Alatorre-Cruz et al., "Effect of Obesity on Arithmetic Processing in Preteens
With High and Low Math Skills: An Event-Related Potentials Study" (Frontiers in
Human Neuroscience, doi:10.3389/fnhum.2022.760234), records 128-channel EEG in
62 preteens, 29 obese and 33 not, who solve additions and subtractions, and
reports no behavioural difference between the weight groups but, in subtraction,
a longer P300 latency and shorter N400 latencies in obese children, a smaller
N400 in obese children with low math skills, lower P300 source activity in the
left superior parietal lobule in obese children with high skills, and
correlations of BMI with trail making scores and N400 amplitude. The claims were
written from the full text without the figures, and the paper links no analysis
code. The clustering, behaviour, sex and ERP claims could be tested; those on
the arithmetic pre-test (CAS), socioeconomic status, BMI percentile and the
psychometric tests could not, though the testable halves of two agree with the
paper (BMI F(1,58) = 144.93 against 144.88, and no effect on age). The
clustering gives groups of 14, 15, 18 and 15 against 14, 15, 17 and 16, on raw
values and without the CAS score, which could not move a child between clusters.
Response times match closely (skill effect F = 98.05 against 98.02 in addition
and 107.71 against 108.24 in subtraction), an effect partly built into the
groups, as response time is a clustering variable. `accepted-segments` is
partial: the percentage accepted does not differ between groups, but the means
are 59.2 and 57.7 segments against 54 and 50, and the repair rule was set on
segment counts in four subjects, so they are not independent evidence. None of
the six component averages has the paper's sign, and none of the paper's group
effects on the ERPs or their sources is found: P300 latency is 225.4 against
224.9 ms (p = 0.99), right central N400 latency 383.0 against 379.5 ms (p =
0.74), and the left parietal interaction has p = 0.595. The centro-parietal
interaction has the paper's direction with p = 0.065, and BMI correlates with
left parietal N400 amplitude at R = 0.29 (p = 0.14) against 0.38. The three ERP
and source claims of absence reproduce but are fragile: without the four
children whose event timing could not be confirmed one addition test passes the
correction (p = 0.023), and with log-transformed values one voxel passes in the
source claim (p = 0.025). With time zero moved 416 to 498 ms later all six
averages have the paper's sign, and near 400 ms the central N400 latency effect
appears, but no single offset gives all the paper's results, and later ones
break both ERP claims of absence, the addition one at 17 of 25 offsets and the
P150 one at 8 with 58 children; the check was chosen after the result and
decides nothing. The main ERP analysis keeps 58 children by the paper's forty
percent rule, where its F(1,58) means it kept all 62, and all 62 are shown
beside it. Round 1 found that the check for dead channels could not catch one,
that the two-operator problems and the task versions had not been tested in the
ERPs, and that the difference from the paper's waveforms was not explored; the
check was corrected, which moved the numbers slightly, and the tests and the
scan of time zero were added. Round 2 found that the record did not say that a
later time zero breaks the claims of absence, and that the centro-parietal
pattern was called never complete when offsets of 40 to 220 ms complete it; both
were corrected. Neither revision changed an outcome. The author asked a reader
no questions. The whole attempt took about 75 minutes before the reviews, with a
clean notebook run of 15 minutes, and the re-runs took about 12 and 24 minutes.
Nothing failed in the final run; one download stalled briefly during
development.

`sub-01_events.tsv` holds the responses of sub-02 (critical): accuracy and
response time are the same in all 240 rows of the two files, and against the
events inside sub-01's own EEG file response time agrees in 1 row and accuracy
in 118. In 60 of the other 61 recordings the two sources agree in every row, and
the attempt used the events inside the EEG files. The onsets in all 62 events
files do not match the time of the EEG files (major): they run through breaks
that the EEG files leave out, the difference changes by 39 to 1616 s within a
recording, in sub-11 they go backwards, and they are in milliseconds where BIDS
asks for seconds. Two versions of the task are mixed without a label (major): 40
children had 60 additions and 60 subtractions beside 120 problems with two
operators, 21 had 120 and 120, and one 90 and 90, where the paper says all had
120 and 120. The versions are spread unevenly over the groups (9 of 14 obese
low-skill children had the one-operator version, 3 of 16 non-obese high-skill
ones), which limits every group comparison. The events files do not say which
trials are additions and which subtractions, though the codes can be recovered
from the EEG files (major). The CAS score, socioeconomic status, BMI percentile
and all psychometric scores are not in the dataset, which blocks the ten claims
(major). The other findings on the data are minor: `sub-06_events.tsv` lacks the
last trial and sub-46 has 180 trials, not 240; the electrode positions are in
centimetres where `coordsystem.json` says mm; and channels stuck at one value
are not marked, among them E21 of sub-54 in 109 of 240 segments. In the paper,
Table 3 gives a subtraction accuracy of 1.86, above the maximum of the arcsine
transform and probably a misprint for a value the data give as 1.09, and the
chi-squared statistics printed for sex, 0.91 and 0.29, are the p-values of the
tests on these data. The questions put to the paper's authors are which event,
reference and baseline were used for the averages and whether the onsets came
from the events files, as the parietal regions are positive at 300 to 500 ms
here under every cleaning variant and negative in the paper; which components
and segments were removed, how all 62 children were kept under the forty percent
rule, how the measurement windows were set, whether peak latency was taken per
sensor and which p-values were corrected together; and which sLORETA
regularization, normalization and transform were used and whether the P300
entered as a window mean or frame by frame.

The author's points on the protocol: it gives no rule for claims with half their
data missing, and these were blocked with the testable half shown; nor for
claims that depend on one missing an input, and the clustering was tested
because no CAS score could move a child between clusters on raw values; it does
not say how to tune an automatic substitute for a step done by eye without bias,
and only quality measures were used; nor what to do when a rule of the paper
conflicts with its reported sample, and the rule was followed with both samples
shown; five seeds would mean five full ICA runs, so ICA was started from a fixed
identity matrix and only the clustering and permutation tests use seeds; the
rule against downloading files to disk is unclear for software templates, and
the head template that MNE fetches to a temporary folder was listed under
`inputs`; and there is no rule beyond the readings for variants that disagree
with the main analysis, which decided, with the exceptions listed in the notes.
