# moscato-2019, Moscato et al. 2019

One claim reproduced on the dataset, one partially and 20 blocked, 18 for
missing data and two, `fig3b-opto-modifies-pause` and
`fig4f-opto-changes-oscillation`, for insufficient metadata. One outcome,
`fig2b-burst-latencies`, rests on an assumption: the 0 to 100 ms window in
which the initial response is looked for, the first third of each block taken
as free of light, and the use of only the units whose response stands out
from chance. The first verification round agreed with 20 of the 22 outcomes.
It gave `pause-first-latency` as not reproduced where the record had partially
reproduced; the author changed it to blocked for missing data, as no
responding unit is pause-first once units at chance are left out, and the
second round accepted that. It gave `fig3b-opto-modifies-pause` as blocked for
insufficient metadata where the record had partially reproduced, and the
author took it. The second round agreed with all 22, and nothing was proposed
after it, so there was no third round. It pins version v1. The paper, Moscato,
Montagna, De Propris, Tritto, Mapelli and D'Angelo, "Long-Lasting Response
Changes in Deep Cerebellar Nuclei in vivo Correlate With Low-Frequency
Oscillations" (Frontiers in Cellular Neuroscience 13:84), records 51 fastigial
units in urethane-anesthetized mice during air puffs on the lip or whisker
pad, and reports burst-first and pause-first responses (26 and 25 units),
stimulus-induced PSTH oscillations in two clusters, long-lasting changes after
theta sensory stimulation (TSS) whose size follows a Lorentzian in oscillation
frequency, and effects of optogenetic stimulation of the molecular layer on
pauses, oscillations and the TSS changes. The claims were written from the
version of record as served by Europe PMC, with no PDF; the paper links no
code, gives its data as available on request, and its Lorentzian equation was
lost in extraction. The dataset holds only optogenetics recordings, four units
of about 605 s with 300 puffs at 0.5 Hz, so only the spontaneous rate and the
response measures could be tested. The spontaneous rate reproduces at 8.49 Hz
(SEM 1.95) against 8.19 +/- 0.99 Hz, from the pre-stimulus parts of the control
trials as the criterion allows. Only mice 1 and 2 respond to the puff above
chance (p = 0.016 against 61 shifted times), both burst-first: mouse 1 has a
single peak at 15 ms lasting 10 ms, within tolerance, and mouse 2 two peaks at
15 and 25 ms, outside. The TSS, pharmacology, stability-control, oscillation
cluster and slice claims are blocked for missing data. Round 1 found that the
light epoch the record assumed (the second third) had no support, that the
15 ms bins were not aligned to the puff, that units at chance level made up
the whole pause-first group, and that every pause change beyond 3 SD came from
a pause not detected under light; in reply the `Cycl` store and the `Stm1`
timing were printed, the bins were aligned, a response test against shifted
times was added, and undetected pauses were counted apart. Round 2 found
sentences the outputs did not support, among them that no unit has a side
peak above chance below 16 Hz, which were corrected; a new cell then showed
mouse 1's side peaks in the later thirds at 8.33 and 9.52 Hz, above the
shuffle, so "no low-frequency units" now holds only for the control thirds.
The author's work took about 55 minutes, and the notebook ran in 196 to 229 s
at first and 221 s at the end, streaming four tanks of 1.9 GB with peak memory
around 2 GB. The only failures were transient HTTP 500 and not-found errors
from the data proxy, handled with retries.

Nothing in the files or the data descriptor says when the laser was on (major):
no tank store carries a laser trigger, the stimulus store `Stm1` holds the same
pulses in all three thirds of every block and no 50 ms pulse, and the epoc store
`Cycl` is a 1 Hz event whose values do not change between thirds, so a block
with light on every puff cannot be told from one with a control period, and the
comparison of light with control, the purpose of the dataset, cannot be made.
The dataset holds four units, one per mouse, each a single block of about 605 s,
where the paper reports 51 units with 5 min of spontaneous activity, 20 min of
control puffs, TSS and at least 40 min after it, pharmacology and stability
controls; none of these are in it, and it holds 4 of the 8 optogenetics units
(major). Two of the four units (mice 3 and 4) have no response to the puff that
stands out from the same statistic at 61 shifted times (p = 0.532 and 0.371 in
the first third, 0.081 and 0.677 over all 300 puffs), while the paper says all
its units responded; the finding was rated minor and raised to major in round 2,
as the paper's 2 SD rule still assigns these units categories and latencies,
and the same rule finds a response at stimulus-free times in 9 of 24 cases. The
SpikeTrain files hold the sorted spikes and trace of only the first third of
each block, so the other two thirds must be sorted again (minor). The data
descriptor gives the recording site as -5.8 AP from Bregma, the fibre at 300 um
and the AAV injection at three weeks after birth, where the paper gives -7.8 mm
AP, about 250 um and 30 days old (minor), and it names none of the tank's
stores, the unit's channel (SPK1 channel 14) or which `Stm1` pulse is the puff
(minor). Two questions are put to the paper's authors: which trials had light,
and which windows after the puff and before it, and how many trials per PSTH,
the response detection used, with how the oscillation side peak was picked.

The author's points on the protocol: the dependency rule blocks a claim whose
dependency is blocked, while the criteria of `fig2b-burst-latencies` and
`pause-first-latency` ask for results over the units the dataset holds, and
both were tested as a deviation; the EBRAINS guide recommends
`scipy.io.loadmat`, which cannot read the `.spd` files, MATLAB classdef
objects, so they were read with `mat-io` from an in-memory file; the data
proxy gave intermittent errors and fsspec cannot seek with `block_size=0`, so
ranged reads with retries were used; it does not say whether reduced arrays may
be cached on disk during development, and they were cached in `$TMPDIR` only
then; the rule for `measured` does not cover a partial match under one reading,
which was recorded and said so in the notes; it does not say whether a
within-data null outranks the criterion's threshold, and the criterion was
applied with the shuffle null reported; and when a unit has no stimulus
response the clock cannot be shown with spikes, so those mice were named.
