# ramachandran-2026, Ramachandran et al. 2026, second attempt

No claim could be tested: 33 claims are blocked, all for missing data, and
`figs2-arf-spike-rate-correlation`, which also takes the ARF values from the
paper's text (`with_inputs`), is counted apart and is blocked as well. No
outcome rests on an assumption. The first verification round agreed with all
34 outcomes and raised seven points, none bearing on an outcome; the second
round agreed with all 34 again, and nothing was proposed after it, so there
was no third round. It pins version 0.260826.1943, the only published
version. The paper, Ramachandran, Gao, Lee et al., "High pressure
transcranial focused ultrasound stimulation induces parameter-dependent
cell-type specific effects" (Microsystems & Nanoengineering), records S1 of
ten rats with a 32-channel flexible nanoelectronic thread (NET) electrode
while focused ultrasound is given at 100 to 1300 kPa in a pressure, a duty
cycle (DC) and a pulse repetition frequency (PRF) series, and reports that
the flexible electrode removes the vibration artifact a rigid probe shows,
that regular-spiking (RSU) and fast-spiking (FSU) units differ in their
time-locked and delayed responses across these parameters, simulations of
electrode displacement and acoustic radiation force, and negligible brain
heating. The claims were written from the version of record and its
supplement; Figures 1 to 7 were read only from their legends and the
Results, and the paper links no code. The units carry spike times only, so
the k-means split into RSUs and FSUs of `fig7a-cell-type-sorting` cannot be
made, and the 22 per-cell-type claims of Figures 4 to 6 and the Discussion
depend on it, with figs2 through `fig4a-rsu-time-locked-pressure`. The
rigid-electrode recordings of Figure 1, the weekly recordings of
Supplementary Figure 1C, the simulation output of Figure 2 and the
temperature recordings of Supplementary Figure 5 are not deposited. As the
criterion allows, the flexible half of `fig1-flexible-no-artifact` is
reported alone: at 1300 kPa and 1500 Hz the bandpassed trial-averaged trace
is at least twice baseline in 3 of 5 subjects (BH627 4.93, BH633 5.07, BH643
2.74), so under the criterion's measures the flexible half would fail. With
all units pooled, which tests no claim, the 1500 Hz pressure series gives
mean time-locked responses of 105.2 to 902.8% from 100 to 1300 kPa against
99.4% in the shams of its own 3 subjects, and the sham units alone do not
differ from baseline (p = 0.41 time-locked, 0.83 delayed). Round 1 found
that the units in the rigid-labelled files may hold artifact, that one 100
kPa group was pooled across series, that the raw-trace clock attributes were
not read, that the whole-recording spectrum was a 20 s stretch, and that
trial counts and a subject threshold were the author's own; in reply a cell
on spikes shared between units and a sham-alone test were added, each file
went into the series recorded with it as an assumption, and the spectrum
was computed on the whole recording, which put the 1500 Hz ratio above 3 in
3 of 5 recordings. Round 2 found sentences the outputs did not support,
among them "2 of 5" in the paper finding and 22 where 24 claims are blocked
by the missing waveforms, which were corrected, and noted that the flexible
measure used unfiltered traces where the criterion asks for a bandpassed
one; the 300 Hz to 5 kHz band was then used, with the same 3 of 5. The
attempt was made blind to the first (ramachandran-2026-01); the
reconciliation found all nine earlier findings still present, added two on
prompt, and found no outcome that differs, as both attempts blocked all 34
claims. The author's session took about 50 minutes (03:57 to 04:44 UTC),
and the notebook ran in 8.0 minutes at first and 12.3 min after round 2.
Re-sorting the 180 GB of raw traces to recover waveforms was judged too
large and was not attempted, and the reconciliation's first run failed on a
transient connection reset and passed with fewer download threads.

The units tables hold spike times only, with no waveforms, channels,
electrodes or cell-type labels for the 12696 units of the 213 files with
units, which blocks 24 of the 34 claims (major). Recordings are deposited
more than once under different subjects or conditions (critical): the
population spike counts of 36 pairs of files correlate at 0.457 to 0.904,
against at most 0.254 for the other 22542 pairs, thirteen files of BH674
match BH678's files of the same condition, all 14 of BH677's match BH675's,
and four pairs among files with trials have identical trial start and stop
times. BH643's `BH643_4500_67_50V` recording is deposited twice, with
identical samples in three 1 s stretches and identical trial times
(critical). Many sorted spikes are held by more than one unit of the same
file, in 211 of the 213 files above twice the chance level; in three 30 Hz
files 25 units are the ultrasound pulses, and 16 units of 1 to 5 spikes are
identical to another unit's (critical, raised from major in round 2). In 28
of the 84 files with units and trials at a PRF of 300 Hz or more, all from
BH670, BH671 and BH672, the spikes of the 0 to 67 ms window lock to the pulse
train within 45 to 163 microseconds at 1500 to 4500 Hz, which suggests that
part of the time-locked spikes are pulse artifacts (major). The 84 files of
six subjects have units but no trials table or stimulus times, and the raw
traces of 5 subjects (55 files, 181 GB) have no units, with no file linking
units to traces (both major). The stimulation parameters are written only in
each file's identifier, whose second number is microseconds in some files
and cycles in others, and the voltage-to-pressure calibration and the sham's
parameters are given nowhere (major). The 7 subjects with units and trial
times name a rigid silicon probe where the dandiset describes a flexible
electrode (major). In the deposited NET traces at 1300 kPa, where the paper
says the artifact is eliminated, 3 of 5 subjects show a deflection of 2.7 to
5.1 times baseline that locks to the pulses but may be in part neural, and
the other two show no change at the trial start, so their clock could not be
established. 1 of the 184 files with trials has the stated 505 trials and
one has 46; the dandiset has 18 subjects against the paper's 10 rats, with
nothing saying which were used; and the Methods give the 30 Hz, 0.6% DC
condition a TBD of 300 µs, which is a 0.9% duty cycle. No questions were put
to a reader or to the paper's authors.

The author's points on the protocol: the dependency rule blocks 22 claims
though cell-type-free effects are visible, and pooled results were shown as
a table that decides nothing; it has no outcome for the half result the
claims file allows, which went into the notes and a finding; the clock check
does not fit raw traces with no units, and multi-unit crossings were used;
the severity table rates a duplicate that is visible from its identifiers as
critical, as it was rated; no finding kind fits two contradicting labels when
neither can be shown wrong, and `other` was used at major; reading F1 asks
for 3 GB recordings in full, and a 20 s stretch was first used as a
deviation; and it is unclear whether a finding may point at a `sanity` cell.
