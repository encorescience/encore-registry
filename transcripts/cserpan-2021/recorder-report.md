# cserpan-2021, Cserpan et al. 2021

Thirteen claims reproduced on the dataset and one partially, none not
reproduced and none blocked; the six claims that also need clinical variables
printed only in the paper's Table 1 (`with_inputs`) are counted apart and all
reproduced. The link claim `table1-patient-link`, which the author added to
match the dataset's subjects to the patients of Table 1, is left out of these
counts and reproduced. Thirteen outcomes rest on an assumption, most often on
which of the deposited intervals are used, and two of them are marked seed
sensitive. The first verification round agreed with 20 of the 21 outcomes and
gave `reliability-5min-age` as not reproduced, which the author kept as
reproduced; the second agreed with all 21. After it the author proposed
changing `reliability-5min-worse-than-10min` from reproduced to partially
reproduced, and a third round reviewed that one claim and agreed. It pins
version 1.0.1, the one the paper cites. The paper, "Scalp high-frequency
oscillation rates are higher in younger children" (Brain Communications,
doi:10.1093/braincomms/fcab052), detects ripples (80 to 250 Hz) in N3 sleep
scalp EEG of 30 children and adolescents with epilepsy, and reports higher HFO
rates below 7 years of age and with continuous spike-and-wave during sleep
(CSWS), a test-retest reliability that rises with the rate, and an HFO frequency
that falls and a signal-to-noise ratio (SNR) that improves with age. The claims
were written from the article's text and the authors' detector code, without the
figures. Every claim could be tested, on the HFO markings deposited with the
data. Rates are 2.392 HFO/min in younger and 0.640 in older children (P =
0.0222), and this holds with all deposited runs too, but of seven split ages
only 6 and 7 years give P below 0.05, and the correlation of rate with age has P
= 0.086. The CSWS median is 6.073 HFO/min, though one patient without CSWS is
above three of the four with it. In the linear model CSWS adds 6.561 HFO/min and
the older group has 1.438 less, the latter at the threshold (P = 0.0450, and
0.0504 with all deposited runs). HFO frequency falls with age (r = -0.562) when
it is the mean of the stored `fmax_FR` and `Ftrough`, a measure chosen after
seeing that it matches Table 1; the two readings the criterion names give r =
0.039 and -0.260 and would not be reproduced. SNR rises with age at r = 0.376 (P
= 0.0443; 0.0503 with all deposited runs). For the reliability the paper gives
only a citation. `fig2a-reliability-10min` was at first partially reproduced and
`fig2b-reliability-10min-age` not reproduced, with an odd last 5-min interval
kept when 10-min intervals are formed; a reader's answer to the author's
question in `questions/cserpan-2021.yaml` amended the claims file so that it is
dropped, and both then give the paper's values (median 100%, 15 of 26 patients
at 100%, and P = 0.208 between age groups). The amendment followed results on
the data, and the paper does not state the rule. The 5-min difference between
age groups is at the threshold (P = 0.0451 under the claim's seed, 0.0499 in the
limit of many permutations) and is met with the percentile taken per pair of
intervals, not with the products pooled (P = 0.0800). With that same reading,
as its criterion asks, 5-min reliability is lower than 10-min reliability (P =
0.0062), but 8 patients reach 100% where 9 to 11 are within tolerance; the other
four seeds and the limit give 9, so this is not a stable failure. Round 1 found
that the 5-min result depends on the seed, that the choice of runs decides
several outcomes and that the first matching set of runs was used without a
sensitivity check; in reply all 1152 combinations of equally good sets were run
and changed no outcome. Round 2 found statements the outputs did not support,
among them that the HFO medians and Figure 3F rest on the channel used for two
patients, which were corrected, and that the reading used for
`reliability-5min-worse-than-10min` did not follow its criterion. The author's
notebook took about 3 minutes at first, one of them streaming 14 GB. No analysis
failed; Europe PMC returned an error for the paper's XML, which is read from
NCBI, and `tools/claims_check.py` printed only its usage text in the author's
session, so the quote check was not run again there.

The dataset has 227 N3 intervals (1135 min) where the paper describes 211 (1055
min), and nothing marks the ones left out (major). Eleven subjects have more
runs than Table 1 has intervals, most of all sub-22 with 11 against 5, whose
runs 1 and 2 have a ripple band RMS of 13.73 and 5.31 uV on Fp1-F3 where the
others have 1.33 to 1.77. The paper's intervals were inferred from the counts in
Table 1, and seven of its findings change outcome with the runs used when the
channel stays that of Table 1. In the events files `fmax_FR` is exactly 300 Hz
in all 6719 events (of 89121) without a trough frequency and in 1112 that have
one, which `events_description.json` does not explain; `Amplpp` and
`EventPeak2Peak` share a description but differ in 31% of accepted events, no
column has a unit, and it is not stated that indices count samples at 2000 Hz
from 1 (major). Seizures per month, focal or generalized epilepsy, CSWS and the
aetiology class are not in `participants.tsv`, and six of the paper's findings
need them (major). The other findings on the data are minor. The pathology of
sub-10, sub-15 and sub-28 is less specific than Table 1 or differs from it.
`task-hfo_eeg.json` gives 1024 Hz for all raw recordings, while those of sub-07
and sub-30 are at 2048 Hz, and the unit field in the EDF headers of the bipolar
runs is empty. 534 of 18839 accepted events in channels with a homologue (2.8%)
overlap an accepted event in the homologous channel, where the paper says such
events were rejected. `dataset_description.json` does not name the paper. In the
paper, the text has 26 patients with more than 20 min where Table 1 has 24 with
20 min or more, and 15 patients at 100% reliability where the table has 16;
Table 1's amplitudes are half the peak-to-peak amplitude for patients 1 to 29
and the full one for patient 30; and for patients 14 and 25 it names a channel
with one HFO less than another. The printed 5-min difference between age groups
depends on the random permutations: with the products pooled, patient 13
decides, whose single pair of intervals has 2.523% of channel orders above the
actual product against a limit of 2.5%. The questions put to the paper's authors
are which intervals are the 211 of Table 1 and why the others were left out, how
the reliability was computed (intervals, odd last interval, pooling), which
windows and filter give the ripple band activity, whether the HFO frequency is
the mean of `fmax_FR` and `Ftrough`, how the channel was chosen, and whether
patient 13 was at 100% and the 5-min result holds with more permutations.

The author's points on the protocol: it is unclear whether clinical values
printed only in the paper count as outside data, and the six claims that need
them were marked `with_inputs` and a link claim added; there is no rule for a
deposit larger than the paper's sample with nothing marking the difference, and
both selections were run and one adopted per group of measures; a criterion can
exclude a variant that the data support, and it was scored as written and a
reader asked, although this is not strictly a misreading of the paper; the rules
"reproduced under any reading" and "the outcome all readings give" conflict, and
each claim's own criterion was followed; for claims near P = 0.05 the claim's
own seed decides even when most other seeds disagree, which was followed and
flagged; and the format of the questions file is not documented, so its fields
were taken from `tools/build_site.py`.

The paper's main findings held up in this data: scalp high-frequency oscillation (HFO) rates are higher in children under 7 years and highest in those with continuous spike-and-wave during sleep. HFO frequency fell and signal-to-noise ratio improved with age, but the frequency result holds only for a measure chosen after seeing it match the paper's table. Detection was more reliable at higher rates, as reported. The 10-minute reliability values matched only under some readings of a method the paper does not fully describe, and the advantage of younger children with 5-minute intervals sits at the threshold of significance. Several results depend on which recordings are used, as the dataset holds 227 intervals against the paper's 211, unmarked.
