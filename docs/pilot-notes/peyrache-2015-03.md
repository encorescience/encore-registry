# peyrache-2015, Peyrache et al. 2015, third attempt

Twenty-one claims reproduced, eight partially, six not reproduced and none
blocked; nine outcomes rest on an assumption, four of them on the choice of
thalamic sessions and two on the form of a linear estimator the paper does not
describe. Both verification rounds agreed with all 35 outcomes as they stood.
After the first the author moved `ensemble-sizes` from reproduced to not
reproduced and `fig5b-adn-decoded-tuning` from reproduced to partially
reproduced, because the lab's stored head-direction (HD) flags, which are not
one of the criterion's two readings of an HD cell, had decided them; the second
agreed with both changes and nothing was proposed after it, so there was no
third round. The reconcile step, which compared the record with
`peyrache-2015-02`, found ten outcomes that differ and holds that two of the
reproduced ones are not supported: the least-squares fit behind the HD cells
stops at a local minimum in 8 cells of the post-subiculum (PoS) and 2 of the
antero-dorsal thalamic nucleus (ADn), and at the lowest minimum there are 125
PoS HD cells, not 117, so `hd-cell-fraction` would be not reproduced and
`supptable1-per-animal`, with 6 of 10 counts within tolerance and not 8,
partially reproduced. It left both as recorded, and the counts above include
them as reproduced. It recorded the attempt as not blind, since the author had
read the release notes of the pinned DANDI version, which mention a reproduction
attempt and list known gaps; the author saw no outcome of an earlier attempt.
The attempt pins DANDI version 0.261106.1949 and records CRCNS:th-1, the lab's
own deposit, as `unversioned`. The paper, Peyrache, Lacroix, Petersen and
Buzsaki, "Internally organized mechanisms of the head direction sense" (Nature
Neuroscience 18, 569-575), records HD cells in the ADn of seven mice and in the
PoS of three, in an open field and in sleep, and reports that the HD signal
stays coherent in sleep, moves about tenfold faster in slow-wave sleep (SWS) and
at waking speed in REM, and that ADn drives PoS. The claims were written from
the NIH author manuscript and its supplements, without the main figures, and the
paper links no code. Every claim could be tested, but values printed only in
figures could not be compared. Reproduced are, among others, the preserved rates
and pair correlations in sleep (pair r at least 0.819), the REM speed similar to
waking, Bayesian decoding (median error 11.1 degrees in ADn and 16.2 in PoS),
packet coherence, on a test the record calls lenient, the noise correlations,
the prediction of PoS cells from ADn in every state, the fast synchrony of ADn
cells and its fall with the difference in preferred direction, and the shared
preferred direction of 12 connected pairs. The fast oscillation peaks at 154,
162 and 136 Hz in waking, SWS and REM, but evidence for more than one cycle is
weak in waking and absent in REM. Partial are the SWS speed-up (median ratio
12.4 in ADn pairs and 5.98 in PoS pairs, against 9 to 11), the decoded speed,
the 60 degree crossing, the stronger correlations in ADn (p at most 4.1e-05 with
HD cells from the least-squares fit, hd-b, against the text's 1e-05), the linear
estimator of Figure 4d, the readout windows (178, 141 and 71 ms in waking, REM
and SWS against 123, 133 and 79) and the stronger prediction from ADn to PoS
than the reverse, which holds in waking and SWS and not in REM. Not reproduced,
besides the ensemble sizes (PoS mean 5.57 or 4.19 against 5), are the shares of
cells with a second peak, the rate independence of Supplementary Fig. 5, the
covariance gain of Figure 4e (ratio 0.411 in ADn, p = 0.066 between structures),
the connection fractions of Figure 7 (4.43% from ADn to PoS, within tolerance,
but 0.474% in reverse against 0.35%) and the absence of a difference in HD
information between PoS interneurons driven by ADn cells and the others, which
would be reproduced under hd-b. With all thalamic sessions `hd-cell-fraction`
would fail and `adn-pos-peak-rate` and `supfig2a-unimodality` would be partially
reproduced. Round 1 also found that the session selection was fitted to the
paper's numbers, that the 0.5 Hz rule was not applied to the fine correlograms,
that the oscillation peak depended on leaving out one duplicated pair of units
and that the linear estimator variants were misdescribed; in reply every claim
was run under both HD readings, the rate rule was applied, and with 0.5 Hz
required in every state the peak no longer depends on the exclusion, and the
text now says that the estimator's gain does not come from correlations between
cells, against the paper's reading. Round 2 asked for two more outcomes to be
marked as assumed and for corrections of text, which were made. The author asked
a reader no questions. The first two full runs took 44 and 50 minutes, the runs
after the two revisions 54 and 32, and at the end the two notebooks ran in 1910
and 427 s; to save time only part of the PoS LFP was read. One command that read
a saved tool output outside the checkout was refused, and the author used its
own copy.

The dataset was converted by CatalystNeuro (catalystneuro/buzsaki-lab-to-nwb).
Three units are largely copies of another unit of the same session, sorted on
the neighbouring shank, and no column of the unit table marks them (critical):
91% of the spikes of unit 20 of Mouse17-130129 fall within 0.1 ms of a spike of
unit 18, 83% of unit 14 with unit 12 in Mouse17-130131 and 77% of unit 17 with
unit 13 in Mouse25-140123. Three of 1212 units are affected, so most population
results change little, but the first pair can move the SWS peak of the fast
correlogram from between 158 and 162 Hz to between 174 and 250 Hz. CRCNS:th-1
holds the same three copies with identical spike trains, a finding of its own
(critical) that was added after round 2, so no verifier has seen it. Neither
dataset marks the thalamic sessions the paper kept (major): all 42 sessions hold
855 ADn cells against 720 in the paper, and the counts of Supplementary Table 1
with the Methods' three-day rule single out 29 sessions with 721, two pairs
fitting Mouse24 equally. Mouse28-140314, Mouse32-140820 and Mouse32-140822 have
no head direction in the DANDI files, and Mouse32-140820 has no epochs or brain
states either (major); th-1 has the head direction of the other two. Five
sessions lack the paper's sleep scoring, which th-1 has for three of them
(major). In Mouse12-120808 the position of sub-recording 03 and the spikes are
not aligned, HD cells being sharpest when the direction is read 2.75 s earlier
(major). In Mouse20, 9 units are labelled Postsubiculum (8) or Field CA1 (1),
where th-1's session table names no post-subicular probe for this animal
(major); the reconcile step found that the lab's recording description agrees
with that table. In th-1, Mouse28-140314 and Mouse32-140820 have no spike
archive (major), and the spike times of Mouse32-140822 are written with about
five significant digits, so every time after 10,000 s is a whole second (major).
The other findings on the data are minor: spikes in Mouse17-130130 continue 1101
s after the last sub-recording ends; the two sets of .ang files in th-1 differ
by a constant angle in the two sessions compared; the open_field epochs of
Mouse12-120808 are the second environment; the head direction of Mouse17-130201
has one sample more than the LED positions; and position ends 665, 4905 and 6538
s before the recording in Mouse20-130515, 130516 and 130517. The last three were
found on the prompt of the earlier attempt, all 12 of whose findings are still
present. In the paper, the text counts 42 sessions and Supplementary Table 1
sums to 50, as 8 sessions are in both columns, and no analysis code is linked.
The questions put to the paper's authors are how the optimal linear estimator of
Figure 4d,e was defined, which rate rule was used in which figure, which spikes
entered the connection analysis and whether pairs were counted once per
direction, whether the prediction model had a constant term and the readout
windows are standard deviations, how the von Mises fit was made, which wavelet
normalisation and frequency range gave the cell classes, and how the angular
speed of the decoded direction was computed.

The author's points on the protocol: summaries and transcripts of the earlier
attempts were still in the checkout, where the author saw their names and did
not open them; the release notes of the pinned DANDI version reveal an earlier
attempt and its known gaps; it does not say whether a dataset's own stored
classifications count as a reading; the rule on duplicates covers recordings and
not one cell sorted twice; the severity table makes one unit deposited as two
critical even when only 3 of 1,212 units are affected; for `fig7` the criterion
gives not reproduced where the general definition suggests partial, and the
criterion was followed; correcting `runtime_minutes` after a run forces a full
re-run; and the local-path check flagged ordinary text.
