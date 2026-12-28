# neyhart-2024, Neyhart et al. 2024

Twenty-eight claims reproduced on the dataset, 12 partially, four not reproduced
and seven blocked, all seven for missing data. Twenty-four outcomes rest on an
assumption, among them the definition of the time of rise, the speed threshold
for a pupil dilation, the settings of the LSTM and the keeping of five VIS files
whose depth is unknown. The first verification round agreed with 50 of the 51
outcomes and gave `fig7e-generalizes-across-areas` as partially reproduced where
the record had reproduced; the author kept it, now holding out a tenth of the
recordings within each area, and the second round agreed with all 51, calling
the support for that claim weak. Nothing was proposed after it, so there was no
third round. It pins version 0.260610.2204, the only one published. The paper,
Neyhart et al., "Cortical acetylcholine dynamics are predicted by cholinergic
axon activity and behavior state" (Cell Reports 43:114808), images GRAB-ACh in
visual (VIS), somatosensory (SS) and motor (MO) cortex of head-fixed mice, and
basal forebrain axons together with rACh in VIS, and reports that acetylcholine
(ACh) follows running and small pupil dilations, that axon activity precedes it,
and that ACh can be predicted from axon activity and, with an LSTM, from pupil
size and running speed. The claims were written from the version of record, with
the figures and supplement read from the open PMC bucket; the paper's code holds
only the Wiener deconvolution. The run, dilation, axon, coherence and model
claims could be tested, and the ACh puffs, the fall of ACh with distance from
the axons, the axon segments and the hemodynamic controls could not. ACh follows
pupil radius with a median peak correlation of 0.52 over full VIS scans and 0.32
in quiescence, and rises around runs and dilations in all three areas. In the
mean traces axons reach half of their rise 0.80 s before run onset and ACh 0.95
s after it, and at dilations axons lead by 0.15 s. The axon model gives a mean
correlation of 0.66 (the paper has 0.8 +/- 0.2), with a decay of 7.60 s near the
lower limit of 12 +/- 5. The LSTM gives 0.70 on training epochs (0.73) and an
explained variance of 0.55 on held-out ones (0.57), but on the full set of files
the training value is within tolerance only when an iteration is read as a pass
through the data. Many of the partial outcomes keep the paper's direction and
miss a printed value, as with the peaks by run speed (9.34 to 24.45% against
8.34 to 27.22%). Not reproduced are the longer decay after running in VIS (5.23
s, against 5.32 in SS and 3.13 in MO), though without matching the runs VIS is
longest; the shorter lag at larger dilations and in VIS (-0.35 s in every area);
and the axon lead of 1.03 s in single runs. The last three rest on taking the
minimum of the trace as the time of rise, and each would be partially reproduced
with another definition. The sizes of the dilation responses match the paper at
a threshold of 0.01 mm/s on an assumed pupil scale, chosen on event counts after
the results of all six settings had been seen; at the stated 0.02 mm/s
`fig3c-peak-by-dilation-size`, `fig3d-peak-by-area` and
`fig4g-peaks-by-dilation-size` would be partially reproduced. Round 1 found that
the LSTM had been trained on 86 of the 104 GRAB-ACh files and the axon model on
21 recordings where the paper has 25, that coherence was biased upward in scans
with few windows, and that decay fits to rising traces were not dropped; all
were corrected and no outcome changed. Round 2 found eight sentences the outputs
did not support, missing assumptions and the undisclosed five files of unknown
depth; in reply a variant without those files was run, and four outcomes would
differ under it. A grading bug in an early draft gave three claims too low a
grade and was fixed before any conclusion was written. The clean run took 33
minutes at first, about 30 of them for the Figure 7 models, 51 after round 1 and
43 at the end; to stay under the 60-minute limit the LSTM of 256 units was
fitted only with single gradient steps.

The dataset holds 104 GRAB-ACh files and 28 files of axons with rACh, from 29 of
the paper's 34 mice, each with one trace per channel for the whole field of
view; the ACh puffs under anesthesia, the mutant-sensor and five-plane
recordings, and the movies or traces per distance bin and axon segment are
missing, which blocks seven claims (major). The pupil radius is in pixels with
no scale, and the largest radius per recording goes from 19 to 80 px between
groups of recordings, so the paper's 0.02 mm/s rule for a dilation cannot be
applied without an assumption (major). The imaging depth is zero, negative or
more than 1 mm in 30 of 132 files, five of them VIS files to which the paper's
exclusion at 100 um or deeper cannot be applied (major). Files that the paper's
own rules exclude are not marked: ten fail the dF/F rules, seven VIS files are
at 100 um or deeper, and the three axon scans discarded for having no spikes
during running are not named (major). The sign of the treadmill velocity has no
stated meaning and differs between files, with more than half of the movement
above 1 cm/s negative in 26 of 132, so the absolute value is needed (major).
session_start_time is not the time of recording: 17 scans start before the
mouse's previous scan could have ended, and the ages reach 1,085 days where the
paper has mice of 1.5 to 12 months (major). The VIS files give 579 runs by the
paper's rules where the paper has 751; 242 of the 960 runs in all 59 VIS files
start after the imaging had ended, and the rest of the gap is unexplained. Three
files have no pupil series and two more lack the radius for 80 and 97% of the
recording; ten two-area scans are deposited as two files each with the same
treadmill trace, linked only by their session ids; the excitation wavelength is
1000 nm in every file where the Methods give 920 nm for GRAB-ACh; and
imaging_rate is NaN throughout (all minor). In the paper, the Discussion says
dilation-linked ACh increases were larger in VIS than in anterior areas, where
Figure 3D and the data have VIS lowest; the smallest dilations of Figure 3C rise
by about 15 um, less than the stated threshold allows; and deconv.py computes
another form of the filter than the Methods print, with a decay of 245 ms for
rACh against 580 ms. The questions put to the paper's authors are how the time
of rise was computed, the pupil scale, filter and dilation magnitude, which runs
were selected and in what order the running rules were applied, the windows for
the peaks, how events were matched across areas, how the decay was fitted, the
settings of the axon model, spike detection and LSTM, whose coherence the Figure
S4 sentence describes, how lambda was compared, and how deep the five VIS scans
were.

The author's points on the protocol: the supplement and figures are not under
`paper/`, though many expected values come from them; it does not say whether
unlinked later code by the same authors may support an assumption; it gives no
rule for combining readings, which reach 72 for one claim; it does not say what
to do when a stated threshold cannot be applied because the files lack a unit,
or how to treat a choice made after results are seen; the five-seed rule does
not say how it combines with a criterion that already asks for 100 draws, is
costly for slow models, and is set per claim where the Figure 7 claims share
fitted models; the claims file says the figures favor the trace minimum as the
time of rise, though for runs the printed medians fit the baseline crossing
better; and streaming without a download leaves no cache, so every trial run
streamed the data again, about 30 s each.
