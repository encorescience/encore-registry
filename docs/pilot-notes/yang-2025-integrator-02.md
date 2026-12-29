# yang-2025-integrator, Yang et al. 2025, second attempt

Thirteen claims reproduced on the dataset, ten partially, three not reproduced
and seven blocked, five for insufficient metadata and two for missing data; the
three model claims, which use no deposited data (`data: elsewhere`), are counted
apart, with `fig6bc-timer-model` and `ed1-network-models` reproduced and
`ed9-feedforward-models` partially. Eleven outcomes rest on an assumption about a
method the paper leaves open, and three are marked seed sensitive
(`ed4k-alm-str-ramp-timing`, `fig4fghi-alm-recovery` and
`fig4jm-str-during-alm-silencing`). The first verification round agreed with 32
of the 36 outcomes; the author took three of the other four
(`ed2-temporal-scaling-cells` and `fig5e-inhibition-efficacy` to not reproduced,
`fig4jm-str-during-alm-silencing` to partially) and, on the round's points, moved
`str-cell-types` from not reproduced to reproduced and `ed11-rewind-direction`
from blocked to partially. The second round agreed with 35, and nothing was
proposed after it, so there was no third round. In both rounds the verifier gave
`ed4-trial-history-predicts-slope` as not reproduced, since 13 of 23 sessions
(57%) pass where the criterion asks for 76 to 93%; the author kept it as partial,
as the correlation is negative over sessions (p = 0.0011) and mice (p = 0.037),
and the record states the disagreement. It pins version 0.251125.0504, the only
published one. The paper, "Integrator dynamics in the cortico-basal ganglia loop
for flexible motor timing" (Nature, 2025, doi:10.1038/s41586-025-09778-2),
records the premotor cortex (ALM) and striatum of mice that time a lick after a
cue, and reports that both areas ramp at a speed that follows lick time, that
silencing the ALM pauses the timer and that inhibiting striatal D1-SPNs rewinds
it. The claims were written from the full text without the supplement or the
figure axes, and the paper's repository has no code for the data analyses. The
block adaptation, the scaling of population activity with lick time in both
areas, the coupling of the two areas (11 of 11 selected sessions on both
measures) and the share of striatal units inhibited by ALM silencing (64.4%
against 60%) reproduce. ALM silencing in the delay shifts the median lick by
+0.525 s against 0.47 s and bilateral D1-SPN inhibition by +0.892 s against 1.0
s, both with trials pooled over sessions; by session the shifts are 0.61 and 2.14
s. After ALM silencing the ALM returns to its earlier level, but the correlation
of slopes before and after has p = 0.0599, below 0.05 under three of five seeds.
The rewind is less clear: in `fig5hk-str-rewind` striatal ramp activity falls
from 0.6 to 0.9 s and no further to 1.2 s (+0.048, p = 0.727), in
`fig5lo-alm-rewind` the ALM's decoded time does not return more slowly than after
ALM silencing (p = 0.584), and in `ed11-rewind-direction` the measure cannot tell
a rewind from a partial fall in rate. The shares of temporal scaling cells (76.2%
and 69.8% against 68.1% and 56%, for licks after the delay) miss under every
reading, and with those trials made-up cells that code time from the cue only
pass as often. The trial-history claims are partial
where they need constant delay sessions, and in `ed5d-trial-history-mode-predicts`
the striatal slope is significant too (p < 0.001, paper 0.33). Blocked are the
cortical screen and cue intensity, whose sessions are missing, and the claims on
the light's onset, duration and power, on attenuation over days and on D2-SPN and
dorsomedial inhibition. Round 1 also found that the Methods imply that units with
violated inter-spike intervals were left out, that the timer model's main reading
builds in part of the effect it tests, and that `ed3-three-modes-explain` depends
on how the explained share is averaged; in reply the rule on intervals of the
work the Methods cite was applied, with an assumed refractory period of 2 ms,
which gives the paper's striatal cell types (61.5% SPNs, 30.0% fast-spiking,
2,053 units), and the second averaging, now shown, puts the striatum at 67.3%,
under the limit of 72%. Round 2 found sentences the outputs did not support,
among them that this rule was fixed before the shares were computed, which was
withdrawn. Questions on the claims file went to a reader in
`questions/yang-2025-integrator.yaml`. The attempt was made blind to
yang-2025-integrator-01, which has no verification rounds on record; the
reconciliation finds all ten earlier findings still present and 17 outcomes
changed, two of them through an error in the earlier attempt
(`fig4c-str-decrease-alm-silencing`, where a rank-sum test without tie correction
gave 52.8% inhibited, and `ed2l-trial-history-encoding`, blocked though its
criterion allows a partial result), and warns that the absence of a timing
difference in `ed4k-alm-str-ramp-timing` is not firm. The notebook ran in 28
minutes at first (1,706 s), 41 minutes after round 2 and 3,101 s at the
reconciliation, all by streaming. The first full run exposed two sentences with
swapped values, a finding that claimed too much and an outcome that did not
follow its criterion, fixed before the second.

On all 16 simultaneous days of the five D1-SPN optrode mice the ALM file also
holds every unit of that day's striatum file, 370 units with identical spike
trains labelled "MOs" (critical); 216 of them pass the paper's ALM selection, so
an analysis of the ALM files counts striatal units as cortical, and the attempt
left them out. The other findings on the data are major. PhotostimulationType is
a number without a key, all 24,784 stimulated trials of the sessions described as
"Others" are type 3 with site "NA" although the light falls at different times
among them, and no column gives the light's power, onset or duration, which
blocks five claims. On 6 of the 34 days with an ALM and a striatum file the two
files code the same trials differently, and 567 trials in 14 files have no type
and are marked as not stimulated, though in the six ALM files with enough of them
the ALM rate shows that they were silenced. Spike times are stored per trial in
windows of -7 to 7 s that overlap those of neighbouring trials, which nothing in
the files says: in five files checked, 21 to 41% of a trial's spikes recur in the
next one, and counts over a whole spike train count them twice. The start and
stop times are 0 for every trial in all 261 files, so trials cannot be placed in
the session, and the task columns carry the description of stop_time. The
dataset has no constant delay, random delay, cue-intensity or clear-skull
screening sessions, which blocks two claims and leaves three tested in part. More
units pass the paper's rules on area, rate and spike width than it reports (5,724
against 4,467 in the ALM, 3,274 against 1,972 in the striatum), and no column
flags the ones it used. In the paper, the trial-history mode as the Methods
define it has the opposite sign to Extended Data Fig. 5d. The model code and
Supplementary Table 2 disagree for all four networks of Extended Data Fig. 9 and
for the "consistent with data" model of Extended Data Fig. 1f, which with the
table's connection from A1 to S1 (0.3, against 0.03 in the code) licks 0.11 to
0.23 s after the cue, before any perturbation. Eleven questions are put to the
paper's authors, among them whether median lick times are pooled over sessions
and count licks after 5 s, whether single-trial activity was smoothed, whether
the warped rate was divided by warped or real time, which refractory period and
quality cut-offs selected the units, and what value r_decay has in the timer
model.

The author's points on the protocol: some criteria define a partial result more
narrowly than the protocol does, and the criterion was followed; it does not say
whether a claim half covered by the dataset is partial or blocked, and partial
was used when the testable half held; when readings inside a criterion disagree
and none is marked as main, one was chosen and the outcome marked `assumed`;
blocked claims with something to show were given tagged cells that decide no
outcome; counts "of 19 sessions" were compared as shares, as the dataset has
another number; for counts with a different base `measured` holds the raw count
and the notes the base; the duplicate rule covers recordings and not units
repeated across areas, which were dropped from the ALM with the coupling result
also shown with them; the claims file says the supplement was not supplied though
its text is under `paper/`, and it was used for methods with the claims left as
they are; and it does not say whether a port of MATLAB-only code is acceptable,
and the port to numpy was recorded as a deviation.
