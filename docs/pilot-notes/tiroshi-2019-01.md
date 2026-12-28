# tiroshi-2019, Tiroshi et al. 2019

Nine claims reproduced on the dataset, three partially, three not reproduced
and one blocked, for missing data; `fig6-model-locking-phases`, a simulation
of the phase model in the paper's S1 Appendix (`data: elsewhere`), is counted
apart and reproduced (fixed points 0.536 and 0.599). Three outcomes rest on an
assumption: `fig2f-amplitude-comparable` and `figs1-voltage-independence`, that
amplitudes are compared one value per cell, and `fig4c-psth-peak-delayed`, that
the PSTH is aligned on the barrage start at 3.0 s. The first verification round
agreed with 15 of the 17 outcomes and gave `fig2f-amplitude-comparable` and
`fig5-current-entrainment` as partially reproduced where the record had not
reproduced; the author took both. The second round agreed with all 17 and rated
the finding on entrainment trials critical where the record had major, which
the author took; nothing was proposed after it, so there was no third round.
CRCNS does not version data sets, so the version is recorded as unversioned with
the data set's DOI (10.6080/K0S75DH3). The paper, Tiroshi and Goldberg,
"Population dynamics and entrainment of basal ganglia pacemakers are shaped by
their dendritic arbors" (PLoS Computational Biology), illuminates ChR2-expressing
GABAergic neurons of the substantia nigra pars reticulata (SNr) either near the
soma and proximal dendrites or over the whole field, and reports that full-field
illumination gives a larger phase lag of the somatic current, fitted with a
passive cable model in Table 1, slower ChR2 rise times, a phase response curve
(PRC) that peaks earlier, a later PSTH peak after barrage onset, and later and
more effective entrainment to periodic stimuli. The claims were written from the
version of record (PMC6382172) and the S1 Appendix code, without a PDF or
figures, and the extracted text lost every display equation, so Eq 2, 3, 5, 6,
7, 8 and 9 were read from the MathML of the version of record's JATS XML, an
outside input that is not data. The phase-shift, rise-time, decay, PRC peak,
rate, PSTH and Fig 6I entrainment claims reproduce, the PRC peak (theta 0.802
and 0.733) only under OLS tests that treat each cell's 50 bins as independent:
clustered by cell p is 0.23 to 0.26, and a paired test gives p = 0.31.
`fig6i-full-field-locks-later` holds only under the amplitude-weighted circular
mean, and the PSTH delay of 16 ms between model peaks is at the edge of 12 +- 4
ms, with a resampled 95% interval of about -20 to 68 ms. The cable fit gives
tau 8.94 and 11.51 ms, within tolerance, but rho at its lower bound and 0.315
against 0.05 and 0.44, and the -60 mV rho is 0.321 against 0.22, so
`table1-cable-fit` and `figs1-rho-minus60` are not reproduced. The PRC sits on
an offset of about -0.02 cycles per pulse, so `fig3d-prc-type-one` is not
reproduced; round 2 showed with a simulated pacemaker that the offset comes
mostly from the regression method (-0.017 and -0.023 with no PRC), and the
question of whether the criterion should judge the curve against zero went to
a reader in `questions/tiroshi-2019.yaml`. `fig2f-amplitude-comparable` is
partial on a Spearman correlation at 1.5 Hz (p = 0.005), `fig4b-barrage-raises-rate`
on percentages (no full-field reading within 19 +- 1.9%), and
`fig5-current-entrainment` because all 17 current-injection trials are locked,
so the detuning test cannot run. `soma-diameter` is blocked, as the two-photon
images are not in the data set. Round 1 found that spike detection was not
validated and missed spikes, that the per-cell PRC fits reversed the peak
order, that many Eq 9 fits merged the two time constants, that the ANCOVAs
inflate p by treating cell-frequency values as independent, that the f0 of
Fig 5 is circular, and that the bootstrap null was averaged unlike the observed
mean; in reply the spike threshold went from 0.5 to 0.2 of the 99th percentile
of candidate heights (the old one missed 3426 spikes in 12 barrage recordings),
which changed no outcome, clustered variants, a constrained fit, model-free
kinetics and per-trial chance levels were added, and the bootstrap was fixed.
Round 2 found sentences the outputs did not support, among them that no
current-injection trial was driven far from f0, when seven lock 1:1 at 1.27 to
1.95 times f0, which were corrected. The author's work took about 1.5 h (05:11
to 06:42 UTC), and the notebook ran in 410 s at first, with peak memory 2.7 GB,
and 426 s at the end, most of it streaming the archive. Nothing failed in the
final runs; during development a 0/0 in Eq 2 at rho = 0 was fixed and the phase
model moved from Euler to adaptive Runge-Kutta, as S1 Appendix sets METH=qual.

The entrainment structure lists 97 "cells" (17 current injection, 31
full-field, 49 proximal), described as "the various cells recorded", where each
is one trial at one stimulus frequency from the paper's 6 cells (critical); the
files carry no cell identifier and no stimulus frequency, so the trials could be
grouped into cells only from file dates and times and the frequency only from
the stimulus waveform. The barrage stimuli are not the same for every cell, as
the paper and the description say: the proximal recordings hold three pulse
trains with mean inter-pulse intervals of 2.21 ms (13 cells), 3.00 ms (5 cells)
and 1.95 ms (1 cell), against the stated 2.17 ms. Four ChR2 kinetics recordings
hold fewer than the 25 repetitions the Methods state (full-field Cell11 holds 3,
proximal Cell10 10, Cell11 17 and Cell2 22), and six entrainment trials are
driven at 1.5 or 2 Hz, below the paper's 2.5 to 21 Hz. The channel order
differs between files, and the current-injection trials hold a fourth channel
the description does not list. The same neurons are recorded at -60 and -50 mV
under different names, linked only by file times, and the -70 mV Cell6
full-field recording is split into two files. The PRC and PSTH file names its
structure 'Figure3D' where the description says 'BarrageStimulation'. The
two-photon images behind the soma measurements (n = 15) and Fig 2A are not in
the data set, which the paper names as holding all data files. In the paper,
Table 1 gives the PSTH noise parameter sigma in (ms)^-1/2, which with t in ms
would make every k != 0 term of Eq 8 vanish within 0.1 ms; the values fit t in
seconds. Four sets of questions are put to the paper's authors: at what level
and with what test the Fig 2F amplitudes were compared, how the PSTHs were
aligned and sigma constrained, how the mean locking phase and the natural rate
were computed, and how the PRC was corrected, the rate percentages computed,
spikes detected and rho fitted.

The author's points on the protocol: it does not say whether equations read
from the paper's typeset article count as an input, and they were listed under
`inputs`; it does not say whether a required test that cannot be run is
`not_reproduced` or `blocked`, and fig5 was first recorded as not reproduced;
it is unclear whether the rule on several readings applies to the pooling level
of a claim of absence, and one level was taken as an assumption with the other
shown; a variant test that contradicts the statement need only be noted, which
was done for the voltage effect of S1 Fig; `measured` cannot hold undefined
values such as lambda at rho = 0, so only the four fitted parameters were
listed; and it forbids writing data to disk but says nothing of cached
reductions during development, which were pickled to `$TMPDIR`.
