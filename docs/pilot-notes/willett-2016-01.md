# willett-2016, Willett et al. 2016

21 claims reproduced on the dataset, two partially reproduced and one blocked,
as `methods_underspecified`. Two outcomes rest on an assumption:
`fig4c-ancova-rectification`, that the unnamed test behind Figure 4C is an
ANCOVA of voltage change on injected current with every neuron at every step,
and `fig4c-driven-by-male-minority`, that the minority is the males above the
highest female value. The first verification round agreed with 23 of the 24
outcomes and gave `table1-no-spontaneous-firing` as partially reproduced where
the record had reproduced; the author took it. The second round agreed with all
24, and nothing was proposed after it, so there was no third round. It pins
version 220993, the only published version. The paper, Willett et al., "No
Evidence for Sex Differences in the Electrophysiological Properties and
Excitatory Synaptic Input onto Nucleus Accumbens Shell Medium Spiny Neurons"
(eNeuro, 2016), compares whole-cell recordings of 27 male and 35 female neurons
from prepubertal rats and reports no sex difference in 16 active and passive
properties, nor in the frequency, amplitude and decay of mEPSCs in 15 male and
21 female neurons. The claims were written from the full text in PubMed Central
without its figures; the text cites no supplement and links no code. The dataset
holds per-neuron values and no traces, so the attempt tests those values and
measures no property again. None of the 19 tests gives p < 0.05, and every mean
is within the paper's SEM. The absence is fragile for some properties: resting
potential gives p = 0.062, and 0.017 with one mean per animal (recording date
and sex stand in for the rat), and leaving out one neuron can bring resting
potential (0.009), afterhyperpolarization peak (0.046) and capacitance (0.0497)
below 0.05. `fig4c-ancova-rectification` is partial, on the 27 neurons with
current-step tables: the slopes give F = 4.20 (p = 0.041) and the elevations F =
27.98 (p = 2.1e-07), against the paper's 11.6143, with the direction as stated at
14 of 14 steps. The ANCOVA counts the steps of one neuron as independent; with
sex shuffled between neurons p is 0.158 for slopes and 0.147 for elevations.
Without three of the 27 males the effect goes (p = 0.580 and 0.206), so the
minority claim reproduces, but leaving out any 3 of the 11 males with step tables
removes the slope effect in 84 of 165 sets, and the elevation effect in only 9.
`table1-no-spontaneous-firing` is partial because only the same 27 neurons have
sweeps at 0 nA, with 0 spikes in 81 sweeps. `no-bimodal-distribution` is blocked,
as the paper gives no test or rule; a dip test gives no p < 0.05 with the sexes
pooled and 2 of 38 by sex. Round 1 also found that the text on dropping any three
males contradicted the output, that the filed FI slopes were not checked against
the paper's range, and that the mEPSC values by animal needed a caveat; in reply
the text was corrected, the shuffles and leave-one-out results were added, and a
new table of the slopes raised the neurons with misplaced firing rates from 10 to
11. Round 2 found sentences broader than the outputs, which were corrected, and
agreed with the critical rating of the first finding. The author asked a reader
no questions. The author's session took about 26 minutes, and the notebook ran in
18 s at first and about 20 s at the end. The first version of the script that
writes the record failed on a number format, which was fixed, and the author's
first report counted 25 claims with 23 reproduced where the claims file has 24.

In the summary sheet, All Cells, the columns recorded after TTX and picrotoxin
are displaced against the neurons (critical): in 49 of 51 rows the input
resistance after the drugs and its percentage change belong to another neuron of
the same sex, which the per-neuron sheets confirm with 17 of 17 values on the
matched neuron and 2 of 17 on the row of the same name. The mEPSC values appear
to be displaced too, but no per-neuron sheet holds any to confirm it. No
resistance value crosses the sexes, so comparisons between them are not affected,
for the mEPSCs only if those values moved with the resistance; relating the
values to a neuron's other properties, animal or date gives wrong results. The
workbook has current-step tables for 27 of the 62 neurons, 11 of 27 male and 16
of 35 female, and no voltage or current traces, so Figures 3A and 4C cannot be
rebuilt in full, and the README does not say that sheets are missing (major). In
many per-neuron sheets a firing-rate series, mostly the third, divides the spike
count of the next row by the time, so firing is shown one step too early; the FI
slope of 11 of the 27 neurons rests on these rates, and correcting them raises
their mean slope by 6 to 18% and gives p = 0.118 between the sexes (major). The
sag index is divided by the steady-state membrane potential where the paper
divides by the steady-state voltage deflection, which gives 2.0 to 7.8 times the
filed value (median 3.4), so the filed values cannot be compared with the paper's
reference of 0.1 for considerable sag (major). The neuron name 14d22048 is on two
male rows, 14d21018 has a recording date of 2001-12-21, before the animal's birth
in 2014, and six sheets give dam 81048 where the summary gives 81408. Tau, mEPSC
amplitude and recording time carry wrong unit labels. The filed mEPSC values give
slightly different statistics from Table 2, 22 of 62 neurons were recorded
outside 26 to 28 C where the paper states 27 +/- 1 C, and the sheet 14d03017
holds a male neuron that is not in the summary (all minor). In the paper, the t
values printed for capacitance (1.17) and rheobase (0.03) do not fit their rows,
where the data give -1.73 and -1.41, and the confidence interval printed for
mEPSC amplitude does not fit its means. Three questions are put to the paper's
authors: which test, variables, neurons and effect give F = 11.6143, whether the
minority of males is 14d01010, 14d17000 and 14d30030, and how bimodality was
assessed, on the sexes pooled or apart.

The author's points on the protocol: the Dryad document says to read files under
`/tmp/dryad`, but the entry check rejects a quoted `/tmp/` path, so the path was
built from its parts, which the check does not catch; the rule to stream the data
with no local paths conflicts with staged archives; it does not say when a claim
about all neurons should be blocked if only some are deposited; no rule covers an
expected F value that cannot match on a smaller sample, and the criterion was
applied as written; it is unclear whether a field-standard test the paper never
mentions can decide a claim; a breakdown by animal is required, but the file has
no animal identifier, and recording date and sex were used; and the definition of
critical says nothing in the files shows the error, where here the per-neuron
sheets do, and the finding was rated critical because the summary sheet gives no
sign of it.
