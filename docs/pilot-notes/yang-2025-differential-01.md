# yang-2025-differential, Yang et al. 2025

Fifteen claims reproduced on the dataset, two partially and 21 not reproduced;
none is blocked. Seven outcomes rest on an assumption, as they change with a
method detail the paper leaves open, with the participants kept or with the
removal of ICA components. Both verification rounds agreed with all 38 outcomes
put to them; after the first the author changed `fig3c-offset-older-change`
from partially reproduced to not reproduced, the second agreed with that too,
and nothing was proposed after it, so there was no third round. It pins version
1.0.3. The paper, Yang et al., "The Differential and Interactive Effects of
Aging and Mental Fatigue on Alpha Oscillations: A Resting-State
Electroencephalography Study" (Brain Sci 15(6) 546,
doi:10.3390/brainsci15060546), analyses eyes-closed EEG of 198 younger and 227
older adults of the Dortmund Vital Study before and after a 2 h cognitive task
battery, and reports lower high-alpha power, aperiodic offset and exponent in
older adults, and after the task lower low-alpha power, a higher exponent and
weaker alpha connectivity and network efficiency, with interactions of age and
task. The claims were written from the full text and the publisher's figures;
the paper links no code. Every claim could be tested, but with fixed rules in
place of the paper's removal of artifacts and ICA components by hand, and with
a mixed model written in Python that was not compared with glmmTMB, as R was
not available. With at least 60 s of clean data required, 196 younger and 222
older adults are kept. Most age effects hold: high-alpha power, offset and
exponent are lower in older adults in every region and every reading, and so
are high-alpha wPLI and efficiency before the task. The age effect on low-alpha
power is significant in the middle region only, and high-alpha wPLI differs by
age after the task as well (1471 of 2016 pairs), where the paper finds no
difference. The task effects run the other way: low-alpha power rises (z =
8.73, 10.73 and 8.30 against -7.69, -8.56 and -8.55) and the exponent and the
frontal offset fall, while under the adopted readings wPLI and network
efficiency show no significant decrease in either group. The 12 task z values
of Table 1 correlate with those found here at -0.96, and at 0.96 when pre and
post are exchanged. The electrode offsets, which grow from the recording
labelled pre (median 269 uV) to those labelled post (1111 and 1129 uV), support
the files' labels without proving them, and the exchange does not recover the
efficiency results of Table 2 or the high-alpha wPLI decreases. No interaction
of Table 1 or Table 2 is significant with the paper's sign.
`discussion-exponent-older-steepen-less` is reproduced by the letter of its
criterion only, as the exponent falls in both groups and falls more in older
adults. `fig4c-low-alpha-wpli-older-mixed` is partial on two pairs of 2016,
both increases, and `fig3c-offset-older-change` fails in the four readings with
the rank-sum test the paper names and reproduces in the four with a paired
test. Round 1 found that ICLabel was given data unlike those it was developed
on, that participants flagged for late triggers had not been looked at and that
the limit on clean data had not been varied; in reply ICLabel got
average-referenced data of 1 to 100 Hz, which changed the one outcome, and with
other limits or without the flagged participants or those with breaks 35 of 38
outcomes stay the same. Round 2 found that the text quoted numbers from another
run than the outputs; the numerical libraries round differently by type of
processor and the ICA amplifies this, so the helper now fixes that choice and
the record names the p values near 0.05 that crossed it, with no outcome
changed. The author asked a reader no questions. The first full run failed on a
75 min cell timeout, because numpy was loaded before the helper limited it to
one thread; the author's final run took 47 min and ended after the session's
time mark, and the last run after round 2 took 56 min.

The findings on the data are all minor. The README says to ignore the physical
minimum and maximum in the EDF headers, but they are the only scale the files
carry, it differs between files from 0.023 to 0.5 uV per bit, and it is right
wherever it could be checked (760 of 866 files, and the 11 stored in steps of
0.5 uV), so a user who ignores it mixes recordings of different scale. The
dataset gives no acquisition times, so the order of the recordings labelled pre
and post cannot be checked. In 830 of the 866 files the last 40 to 960 ms are
padding at the digital minimum on every channel, which the metadata do not
mention and which a filter spreads into the data before it. Event onsets are in
ms where BIDS asks for seconds, 47 recordings hold numbered S codes that
nothing describes, and there are no markers for the start and end of the
eyes-closed period, by which the paper says it segments. The columns
`late_ses1` and `late_ses2` are described as a sign that recordings are
probably not continuous, but they count the events later than 1000 ms, and of
the 69 participants with a count above 0 in session 1, 39 have trigger codes
and no break. Fpz, AFz, P9, P10 and Iz, drawn in Figure 1a, are not recorded,
and FT9, FT10, TP9, TP10, PO9 and PO10 are recorded and not drawn. In the
paper, the 198 and 227 participants kept after 11 exclusions need 436, where
the files hold 433 (203 and 230). Table 1 prints the same age z values for
offset and exponent, the text calls changes in older adults decreases where
Figures 3b and 3c draw increases, the Discussion says the exponent steepens
less in older adults against the positive interaction of Table 1, and the text
gives significant changes of high-alpha efficiency in older adults that Figure
5b marks as not significant. The questions put to the paper's authors are
whether pre and post were exchanged at some step; which 11 participants were
excluded, by what rules artifacts and components were removed, what a piece
beyond 100 uV is and which markers were used to segment the data; by what
formula alpha power was corrected, over which segments wPLI was averaged,
whether the network threshold is a share of edges or a wPLI value and which
local efficiency was used; and how the metrics were rescaled and the factors
coded for the beta model, which comparisons the Bonferroni correction covered
and whether pre and post were compared with a paired test.

The author's points on the protocol: seeds are set per claim, but one ICA feeds
every claim, and a fixed starting point with no random numbers was used; it is
unclear when an outcome counts as `assumed` if every outcome rests on a
stand-in that never changes it, and it was set only where the outcome varies
across readings or without component removal; a mismatch between files and
paper is said to be about the data, but a problem with nothing wrong in the
files about the paper, and the reversal of the task effects was filed under the
paper; the claims file counts 2016 pairs of 64 electrodes, but restoring FCz
makes 65, and the 64 recorded ones were used; 866 file identifiers are too many
for the notebook's header, so the first code cell prints them; any edit to the
entry, even to its text, forces a full run of 47 min, so the texts were written
from a development run and the numbers compared afterwards; the paper names no
dataset version and its access date fits 1.0.2, and 1.0.3, which holds the same
data, was used; and the handover removes the result cells and the summary, but
other text, plot titles and printed outcomes can still give conclusions away.
