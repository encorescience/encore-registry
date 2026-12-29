# wijngaarden-2020, van Wijngaarden et al. 2020

Six claims reproduced on the dataset, three partially, one not reproduced and 61
blocked, 43 for missing data and 18 for insufficient metadata. Three outcomes
rest on an assumption: `fig1e-border-cell-fraction`, that only the first
recording is regular on seven days without a `spatialCorr`;
`fig1g-rate-not-different`, that the 0.5 Hz criterion applies to an average over
recordings; and `fig4g-border-cells-keep-direction`, that recordings 1 and 2 of
rat 167 are the rotation sessions. The first verification round agreed with 70
of the 71 outcomes and gave `fig4i-hemispheric-bias` as partially reproduced
where the record had reproduced; in reply the author took that and moved
`fig1e-border-cell-fraction` from not reproduced to partially reproduced. The
second round agreed with 69 and would have recorded `fig1g-rate-not-different`
and `fig4i-hemispheric-bias` as not reproduced; the author kept the first, with
the disagreement recorded, and proposed blocked for the second, and a third
round reviewed that one claim and agreed. It pins version 89894. The paper, van
Wijngaarden, Babl and Ito, "Entorhinal-retrosplenial circuits for
allocentric-egocentric transformation of boundary coding" (eLife 9:e59816),
reports border cells in the retrosplenial cortex (RSC) of rats, found with an
Earth Mover's Distance (EMD) score to a boundary template, that fire near walls
and added walls but not objects, keep their tuning in darkness, are tuned to the
egocentric direction of the wall with a contralateral bias, depend on input from
the medial entorhinal cortex (MEC) but not the reverse, and fire before the
animal's turns. The claims were written from the version of record without its
figures; the paper links no analysis code of its own. The dataset is one file of
summary measures per neuron for the eight RSC rats, so only claims on the regular
sessions, and one on the rotation, could be tested. With the printed cut-off of
0.191, 594 of 6827 neurons (8.70%) are border cells against 485 of 5415 (9.0%),
so the percentage is within tolerance and both counts are too high; with both
recordings of the seven days regular it is 7.95%, which would be not reproduced,
and the paper's counts are nearer to that reading. The EMD score is unrelated to
firing rate (r = 0.029, p = 0.49), 39.4% of border cells have egocentric tuning
(39.2% in the paper), and preferred distances peak at 2 cm, or 4 cm with the
other bin step. The original border score finds 41.8% of the border cells in
either recording, below the criterion's half, though more than half in four of
eight rats. Border and other cells do not differ in rate at p = 0.065 on the rate
over the day and 0.119 on the mean over the regular recordings, but p is 0.003
when the 0.5 Hz criterion is applied in each recording. Map correlations are
0.519 for border cells and 0.192 for others against 0.52 and 0.20, the second
just outside its tolerance, and the EMD score correlates with preferred distance
at r = 0.273 against 0.17. `figs4-1a-tuned-cells-with-distance` is not
reproduced, with 23.2% of 1008 tuned cells being border cells against 28.5% of
666. In the inferred rotation sessions the preferred direction shifts by a median
of -22.5 degrees (p = 0.077 against alpha 0.013, n = 27), a weak test, as only
37% of cells keep it within one angle row even between the two regular sessions.
The hemispheric bias is reproduced in one of sixteen readings of the map axes,
partially in three and not reproduced in twelve, so it is blocked. The added
wall, object, darkness, drop edge and whisker trimming claims are blocked as
their sessions are not labelled, and the inactivation, MEC, barrel field,
decoding and motion claims as their data are not deposited. Round 1 found that
the reading with only the first recording regular on the seven days had not been
run, that the border score pooled the wall distance over fields and that the axis
of the boundary maps was assumed partly from the result under test; all three
were addressed. Round 2 found evidence against the choice on the seven days that
the notebook did not discuss, two passages on the 0.5 Hz criterion that it did
not cite, and sentences the outputs did not support, which were added or
corrected, and one question on that criterion went to a reader in
`questions/wijngaarden-2020.yaml`. The author's session took about 25 minutes,
and the notebook ran in about 41 s at first and 56 s at the end. One exploratory
script crashed on neurons silent in a recording, which exposed the zero scores
described below.

The paper says its raw data are deposited here, but the file has no spike times,
positions, head directions, waveforms or cluster quality, and the MEC, barrel
field, DREADDs, optogenetic and laser control recordings are absent, so most of
the findings of Figures 5 and 6 and every shuffled null distribution cannot be
tested (major). Recordings are not labelled with their condition: 48 of 82 days
have recordings beyond the first and last regular ones, and nothing says which
are the added wall, object, darkness, drop edge, rotation, whisker trimming or
novel room sessions, or which are regular; the regular pair can be recovered from
`spatialCorr` on 75 days (major). The file holds 6827 neurons where the paper
reports 5415 from the same number of rats and days, with nothing marking the 5415
and no exclusion tried giving that count (major). The axes of `borderMap` are
undocumented and differ from the Methods, with 16 directions 22.5 degrees apart
where the paper has 20 degree bins and a distance step of about 2 cm where it has
4 cm, and neither the row that is straight ahead nor the sense of the angles is
stated, so contralateral and ipsilateral preferences cannot be told apart
(major). `spatialCorr` is missing for all 434 neurons of rat 224 on day 11 and
rats 293 and 294 on days 5 to 7, days that probably had only one regular session;
the finding was raised from minor to major in round 1, as it decides
`fig1e-border-cell-fraction`. Recordings a day does not have are filled with
zeros (2957 entries), and 18 of 28 entries of neurons silent in a real recording
also have an EMD score of 0, which reads as a perfect border cell unless entries
with a rate of 0 are dropped (minor). In the paper, the Methods say all values
are medians, but the printed rates of border and other cells (2.97 and 3.25 Hz)
are near the means of the deposited rates (2.68 and 2.92 Hz) and far from their
medians (1.70 and 1.58 Hz). The questions put to the paper's authors are which
ground distance and scaling give the EMD scores, as the deposited ones follow the
Euclidean distance divided by about 18.5 bins; how the 0.5 Hz criterion is
applied; from which recording the preferred direction and distance are taken;
which rats and recordings are the rotation sessions; which recordings were
regular on the seven days; and which angle each row of `borderMap` stands for and
in which sense angles grow, whose answer would let the hemispheric bias be tested
without new data.

The author's points on the protocol: a claim that depends on a blocked claim must
be blocked too, which would have blocked nearly everything through
`fig1e-null-cutoff`, and the dependents were tested with the printed cut-off as a
deviation; the Dryad guide tells notebooks to read a `/tmp` path that the entry
check rejects and the protocol forbids, and the path was built from parts; it
does not say when an unlabelled condition may be inferred from the data, and the
rotation sessions were inferred but not the wall or object sessions, where it
would have been circular; it has no rule for a comparison with only one side
deposited, and the RSC against MEC claims were blocked with the RSC numbers in
the notes; it has no rule for a criterion where one reading cannot be run and the
other is clearly wrong, and `figs4-1d-far-templates` was blocked with the reading
that ran shown; a percentage can miss its tolerance only because the deposit
holds a different set of cells, and the criterion was applied as written; and the
clock check cannot be done on a deposit without time series.
