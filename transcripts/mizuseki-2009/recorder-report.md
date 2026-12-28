# mizuseki-2009, Mizuseki et al. 2009

Five claims reproduced on the dataset, five partially, two not reproduced and
24 blocked, all for missing data; `fig8-ec-population-predicts-sinks`, which
also needs the current source density phases of Montgomery et al. (2009)
(`with_inputs`), is counted apart and is blocked as well. All 12 tested
outcomes rest on assumptions: CA1 pyramidal layer theta in place of EC3 theta,
the thresholds for theta epochs, the rule separating pyramidal cells from
interneurons and the choice of the pyramidal layer channel, each varied in the
notebook. The first verification round agreed with 34 of the 37 outcomes: it
gave `fig5-rate-phase-shift` and `fig5b-burst-double-peak` as not reproduced,
where the author kept partially reproduced, and held that the CA1 part of
`figs6-identified-cells` could be tested, which moved that claim from blocked
to partially reproduced. The second round agreed with all 37 and nothing was
proposed after it, so there was no third round. The record lists CRCNS hc-2
only, as `unversioned`. The paper, Mizuseki, Sirota, Pastalkova and Buzsaki,
"Theta Oscillations Provide Temporal Windows for Local Circuit Computation in
the Entorhinal-Hippocampal Loop" (Neuron 64:267-280), records entorhinal
cortex (EC) and hippocampal neurons in five rats on four tasks, and reports
that EC2 and EC3 principal cells fire at theta phases roughly opposite to
those of their hippocampal targets, with offsets of 50 to 85 ms, that EC2 and
CA1 cells move to earlier phases as their rate rises, and that phase
precession is most prevalent and strongest in CA1. The claims were written
from the version of record and its supplement; the paper links no code. Only
what concerns CA1 cells in the open field could be tested, so the EC, CA3 and
dentate comparisons, the time offsets between regions, the comparison of tasks
and phase precession on the linear track could not. Pyramidal cells and
interneurons are least active at 335 and 325 degrees, on the ascending phase of
theta, in each rat and variant. The preferred phases agree across the three
ways of computing phase (within 0.6 degrees) and across rats (within 7.3
degrees for pyramidal cells and 56.6 for interneurons, where 90 decides), more
spikes fall at low than at high rates, and burst and single spikes differ in
phase by more than 90 degrees in 69 of 235 cells. Pyramidal cells advance by
133.1 degrees from 4 Hz to >= 40 Hz (95% interval 127.8 to 138.2), short of
the criterion's 135. Mean R is 0.197, inside tolerance, but 93.1% of cells are
modulated against a bound of 92.4, and a theta ratio above 3 puts both inside.
Burst spikes have the two peaks but lie 162 degrees from the >= 40 Hz spikes,
and time and phase offsets correlate in pyramidal cell-interneuron pairs (r =
0.674) but not closely in pyramidal pairs (0.107). Identified principal cells
are 3.4 degrees from all pyramidal cells, but only 7 inhibiting cells were
found against 210 exciting. Interneurons shift by 44.8 degrees with rate
against a bound of 33, though the strictest cell-type rule gives 32.2, and
ripple increases are 10.28 and 4.26-fold, or 7.56 and 2.06 with the other
baseline, against about 6 and 3. Round 1 found that the first cell-type rule
called 104 nearly silent units interneurons, that the theta reference looked
off the pyramidal layer in two sessions and that a statement placing rat i01
in the paper's open-field counts had no support; the rule and the channel
choice were revised and the statement withdrawn. Round 2 listed eight sentences
that were unsupported or too broad and claims without all the variants the
README promised; the sentences were corrected and the variants run, with no
outcome changed. The author asked a reader no questions. The author's work ran
from 20:49 to about 22:10 UTC, and the notebook, which streams 22 GB, took
about 10 minutes at first and 529 s at the end. The first full run left the
conclusion cells as placeholders and an early channel choice picked noisy
channels in three sessions, both fixed before the final run.

The dataset holds only the CA1 open-field part of the paper's data, 21 sessions
of rats ec13, ec14 and ec16: the EC, CA3 and dentate recordings, the linear
track, T-maze and wheel sessions and rats ec12 and i01 are not in it, so 25 of
the 37 claims cannot be tested. Its 920 units with spikes, of both types, are
fewer than the 1083 CA1 principal cells the paper tested in the open field, so
it probably lacks part of the open-field sessions too, which the data
descriptor does not say. No unit carries a cell type or a region or layer
label, as the structure and type fields in the .xml files are empty or '--',
and several results depend on the rule assumed in their place. The files do not
say which channel lies in the CA1 pyramidal layer, and some channels are noisy,
such as channel 49 of ec016.582, which has the largest ripple-band power but
correlates with its shank at r = 0.52; theta phase differs by up to about 70
degrees between channels of one session, so the choice matters. Positions are
in video pixels with no scale, and scaling them to the stated platform sides
gives 0.86 to 0.91 cm per pixel in the 120 cm sessions and 1.01 to 1.09 in the
180 cm sessions, so either the camera view changed or the stated sizes do not
match the tracked area. Sessions ec015.041 and ec015.047 are listed under rat
ec14 in the data descriptor, and nothing in the files confirms which animal
they come from. Four questions are put to the paper's authors: which power
ratio, window and speed or behaviour criterion set the theta epochs, which
thresholds separated principal cells from interneurons, which sessions, bin,
baseline and averaging give the ripple increases of Figure S2, and which rats
and sessions make up the open-field counts of Table S1 and which of them are in
hc-2.

The author's points on the protocol: `docs/archives.md` covers only CRCNS zips,
while hc-2 is gzipped tarballs, which were streamed once each; it does not say
how to judge a claim whose expected values all involve missing rats or tasks
when the dataset gives related counts, and `tables1-cell-counts` was blocked
with the counts in its notes; it forbids downloading but does not say whether
reduced data may be cached during development, which was done in `$TMPDIR`
only; it does not say how to show compactly that several assumptions underlie
nearly every outcome, and each tested outcome was marked as assumed with the
shared deviations listed; and the criterion of `fig5-rate-phase-shift` failed
narrowly while the effect is clearly present, for which partially reproduced
was chosen.

---

Most of the paper's main findings could not be tested, because this dataset holds only CA1 recordings in the open field. These include the opposite theta phases and time offsets between entorhinal cells and their hippocampal targets, and phase precession on the linear track. In CA1, cells were least active on the ascending phase of theta, as reported. Pyramidal cells also fired at progressively earlier phases as their rate rose, by 133 degrees against the paper's more than 150, but their burst spikes did not share the phase of fast spikes. Among minor findings, preferred phases agreed across rats, while firing increases during ripples did not match, and the paper does not say how it measured them.

---

Two points on the sources, which are not in either file. The task names hc-2 and hc-3 as the data, but the attempt record covers hc-2 only and does not mention hc-3. `targets/dandisets.json` has no entry for either dataset, so the notes say nothing about a CatalystNeuro conversion.
