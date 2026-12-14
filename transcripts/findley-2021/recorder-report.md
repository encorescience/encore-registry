# findley-2021, Findley et al. 2021, second attempt

Three claims reproduced, seven partially, one not reproduced and thirty
blocked, 28 for missing data and two as `metadata_insufficient`. Six outcomes
rest on an assumption: the three trial duration outcomes on reading
stop_time minus start_time as running from the initiation poke to the reward
poke, which the files do not define, and `fig3bc-shorter-sniffs-in-trials`,
`fig3a-sniff-time-course` and `fig3-sampling-omission-changes` on a minimum
peak prominence of 0.01 V for sniff detection, which the paper does not give
(0.005 and 0.02 V give the same outcomes). The first verification round
agreed with 35 of the 41 outcomes; it gave `fig2b-exceed-80-within-four` as
blocked where the record had partially reproduced, and five claims as
partially reproduced where the record had blocked them, four whose trial
duration or sniff time course holds and `fig3-sampling-omission-changes`,
whose sniffing half the record had not tested; the author took all six. The
second round agreed with all 41, and nothing was proposed after it, so there
was no third round. It pins version 0.220125.2004, the only published
version. The paper, Findley et al., "Sniff-synchronized, gradient-guided
olfactory search by freely moving mice" (eLife 10:e58523), trains 26 mice in
a freely moving two-choice search for the side of an odor gradient, records
sniffing with an intranasal thermistor and tracks the nose, head and body,
and reports that performance falls as the gradient becomes shallower, that
mice are at chance when odor is omitted, that sniffing is faster during
trials and synchronized with head and body movement, and that behavioral
motifs fit by an AR-HMM show investigation and approach strategies. The
claims were written from the version of record and its figure legends,
without the figures; the paper's code covers Figure 1E and Figure 2, and the
MATLAB code of the sniffing, tracking and motif analyses is not published.
Every file of the dandiset holds only a trials table and 122 also a
thermistor signal, so Figure 1 and every analysis of Figures 3F to 10 are
blocked. The drop in performance with the ratio of Figure 2D (75.89, 70.46
and 54.78% for 100:0, 80:20 and 60:40, p = 0.018, 8.7e-05 and 3.0e-07), the
equal performance under two gradients of one ratio of Figure 2E (p = 0.465
per mouse, the paper's value) and the shorter sniffs within trials than
between them, in all 11 mice under every reading, reproduce. On omission
trials mice are 52.77% correct over 3110 trials (one-sided binomial p =
0.0011), above chance, so `fig2c-omission-chance` is not reproduced; the
paper's code drops sessions with 0:0 performance of 60% or more, which the
Methods do not state, and with it p = 0.9997, near the reported 0.9989, but
the exclusion selects on the outcome tested and would leave 45.11% correct
if every 0:0 trial were at chance, so it does not count. The first-session
means of Figure 2B and Figure 2 supplement 1 match (74.38% and 62.58%), but
the counts of mice fall short (19 against 24, 13 against 17) as first
sessions are missing. The trial duration halves of three claims, the sniff
time course and the sniffing half of the omission changes hold, with
tortuosity, the sniff-rate map and head turns untested. Round 1 found the
untested sniffing half, that the code's exclusion selects on the outcome,
that times after the last trial were counted as ITI, that assigning copied
sniff signals to sessions uses the direction `fig3bc` tests, that Figure 2D
has 18 mice against the paper's 15 and that mouse 2054's interleaved session
3 was dropped with its copies; in reply the sniffing half was tested, the
exclusion's effect at chance was computed, the ITI was fixed, a per-mouse
table and a paired duration test were added and the session was kept. Round
2 found p-values that did not match the verifier's run and a statement that
the gap after errors is longer in every experiment type, where it is in
seven of nine, and asked that the duration outcomes be marked assumed; the
p-values differed because the smoothing went through OpenBLAS, whose rounding
depends on the CPU, and the sniff detector now sums in a fixed order. The
author's work took about 1 h 20 min (02:04 to 03:25 UTC), and the notebook
ran in 640 s at first, with under 1 GB of memory, and 563 s at the end.
Nothing failed. The attempt was blind. The earlier attempt,
`findley-2021-01`, came from an author run marked as failed and was never
verified, and the reconciliation, which had to fetch its entry from older
history as the checkout was shallow, traces the five outcomes that moved
from blocked to partially reproduced to labelling and the move of
`fig3bc-shorter-sniffs-in-trials` from partially reproduced to reproduced to
the reading of the peak threshold.

One 160-trial table is in 124 files of 14 mice and five experiment types,
122 of them dated 2021-01-01; it is aligned with the sniff signal of mouse
2054's interleaved session 3, so it is that session's table copied into 123
files that stand for sessions whose trials are not in the dandiset, and
nothing in a file shows it (critical). 113 of the 122 files with a
thermistor signal hold one of 18 signals byte-identical to another file's,
and of the 27 distinct signals 26 are aligned with the trials of the
lowest-numbered session holding them and, but for one weaker case, with no
other (critical). Two sessions, of mice 2071 and 2073, are each deposited
twice with identical tables, as nostril-occlusion and as interleaved
(critical). No file holds the nose, head and body tracking, the nose-poke
events, the photoionization detector maps or the calibration recordings,
though the dandiset's description names movement tracking (major), and the
paper's Dryad deposit (doi:10.5061/dryad.r7sqv9sc0) does not resolve, so
these data are not public anywhere. Session numbers are missing in 30 series
of a mouse and experiment type, and mice 2058, 2060 and 2062 have no 100:0
session of their own (major). The naris occlusion condition and the odor of
each session are not in the files, which blocks Figure 2F and Figure 2
supplement 2A, and the abs-conc, non-spatial and mineral-oil experiment types
are not described (major). The trials columns carry no key for their codes,
`chosen` holds correct or incorrect where it is described as the chosen side,
and start and stop times are not defined; the sniff signal's rate holds
0.00125, the sampling interval of the 800 Hz recording; the first row of
every trials table is all NaN; and 240 of 1121 files carry the placeholder
start 2021-01-01 (all minor). In the paper, the code's contamination rule is
not in the Methods, the Figure 2E p-value is that of the per-mouse test where
the Methods say trials are pooled, and the Methods selection keeps 18 mice
for Figure 2D where the paper has 15 without saying which it left out. All
ten findings of the earlier attempt are still present. One question is put to
the paper's authors: which peak detection parameters were used, and whether
inhalation onset is a peak of the signal as recorded.

The author's points on the protocol: it has no rule for a claim with one
testable and one untestable part, and such claims were blocked when the
missing part could change the outcome; a criterion without a partial clause
does not cover a count that falls short because sessions are missing while
the mean, SD or proportion match, and these were recorded as partial; seeds
come only from claims, so the clock check used 99 evenly spaced time shifts;
the clock check guidance is written for spikes and decoding, and for the
sniff signal the rate within trials was compared against the trials shifted
in time; and it does not say whether two findings may point to the same
output cell.

---

The paper's findings on choices and sniffing mostly held up in this data, but its movement findings, most of the paper, could not be tested. Performance fell as the odor gradient became shallower, two gradients of one ratio gave equal performance, and sniffs were shorter in trials than between them in every mouse. On odor omission trials mice were slightly above chance (52.77% correct), where the paper reports chance; its result follows from a session exclusion in its code that the Methods do not describe. Sniff-movement synchrony, behavioral motifs and search strategies could not be tested, as the dataset holds no tracking. Learning matched in part, as some first sessions are missing.
