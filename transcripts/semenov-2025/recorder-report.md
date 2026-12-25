# semenov-2025, Semenov et al. 2025, sixth attempt

Eleven claims reproduced on the dataset, ten partially, 15 not reproduced and
eight blocked, six for insufficient metadata, one for missing data and one,
`fig3-not-heating`, as `other`, since no neuron was tested at 63 V/cm in both
solutions. Twenty-six outcomes rest on an assumption, among them the reading of
AP peaks on a 1-ms running mean, the use of neurons with a session just below
threshold only, the volts taken as delivered and the camera's level without
light left in the emission. The first verification round agreed with 43 of the
44 outcomes and gave `fig3-extrapolated-threshold` as not reproduced where the
record had blocked; the author took it. The second round agreed with all 44, and
nothing was proposed after it, so there was no third round. This attempt uses
all eleven dandisets with one claims file, written again from the
paper to replace five files, one per dataset. Against `semenov-2025-05` ten
outcomes differ, all because the claims changed: seven were blocked before for
want of ROIs, which the new file has rebuilt from the images, and three have new
criteria. All 14 earlier findings are still present, one of them added to this
record only on prompt. The attempt is recorded as not blind: in its second
revision run the author printed the summary of `semenov-2025-05`, which
`tools/blind.sh` does not hide, after the outcomes had been set and verified, and
that run changed none. The paper, Semenov, Kim, Silkuniene and Pakhomov,
"Excitation and polarization of isolated neurons by high-frequency sine waves
for temporal interference stimulation" (Cell Reports Physical Science 6,
102660), images the optical membrane potential of cultured rat hippocampal
neurons and reports that unmodulated 2- and 20-kHz sine waves excite every
neuron, at thresholds similar to or lower than those of waves modulated at 20 Hz,
that lower conductivity halves the thresholds, that tetrodotoxin (TTX) blocks
both APs and sustained depolarization, and that sine waves polarize the membrane
less than 2-us pulses. The claims were written from the NIH author manuscript and
the supplement, without the images of Figures 1 to 6; the paper links no code,
and 12 details are left open (O1 to O12). The halving with conductivity, the
effect of cell orientation on charging and the claims on the cells of Figures 5
and S3 could not be tested. Unmodulated waves gave more APs than modulated ones
in 47 of 49 pairs, AP number rose with field in 36 of 36 cases, and TTX left 0 of
278 APs and no sustained depolarization at any of 9 fields. At 2 kHz 28 of 29
neurons fired, but at 20 kHz 15 of 17 did (88%, against the 90% asked). The 2-kHz
threshold is 93.6 V/cm with bracketed neurons and 75.5 with every neuron, against
57.7 ± 3.6; it would match if 58 to 65% or 72 to 81% of the stated amplitude was
delivered. The 20-kHz thresholds are 2.07 to 3.19 times the 2-kHz ones, against
about 2, the median onset delay is 61.6 ms against 100 to 200, and the median
rate ceiling is 39.1 Hz against 60 to 90, or 59 to 62 Hz under the other AP rule.
Modulated thresholds are significantly higher for 20 kHz and 5 APs only, on two
modulated neurons, and 97% of 112 APs fall near a beat's peak. In the strobe data
the sine sensitivity is below the pulse sensitivity in all 18 ROIs, at 38% of it
(the paper 42%), but the pulse value is 13.7% per kV/cm against 28 ± 2.5; with
the camera's level subtracted, which the paper does not mention, it is 25.8 and
`fig6b-pulse-sensitivity`, `fig6c-sine-sensitivity` and `fig4-no-pole-difference`
would reproduce under the adopted readings, 6B in 1 of 4 readings and 6C in 3 of
24. None of the four pooled time constants is within the paper's error. Round 1
found that stated volts were used as the delivered field, that the camera's level
was left in F0, that bracketed thresholds leave groups of one and two neurons and
that using the whole 16 x 16 frame as the soma departs from the claims file; in
reply the shares of the voltage that would match were tabulated, every strobe
reading was run with and without the level, and the departure was declared.
Round 2 found a missing assumption flag, an incomplete table of outcomes that
hang on one choice and nine sentences the outputs did not support, which were
corrected, and doubted part of a critical finding, on neuron 5_1, which the
author withdrew after looking at the images. No question went to a reader. The
author's session ran from 08:38 to 10:14 UTC; the first full run stopped on a
cell-order error, and the images without a laser flash were found late, after
which all strobe results were recomputed. The notebook ran in 329 s at first and
453 s after the second revision.

001034, part 3 of the series, is a copy of 001032, part 1: all 178 recordings
have identical pixel values, start times and stimuli under other subject names,
so pooling the parts counts 14 neurons twice, and the recordings its title
announces are not in it (critical). In 001032, and so in its copy, the nine
20-kHz sessions of 13_1 from 23:34 on and the first session of 14_1 show one cell
(image correlation 0.99) that matches neither neuron's other sessions (critical).
The volts in 001032 to 001035 are not the delivered amplitude, which the files say
was somewhat smaller by frequency-dependent factors they do not give, so the
fields are upper bounds, and 001271 and 001272 do not say whether volts are
peak-to-peak (major). There are no 250-ms sessions in sodium gluconate, so the
experiments of Figures 3A and 3B are missing, and 001272 holds three Di-8-ANEPPS
neurons where the paper reports eight (major). 001273 and 001274 hold no ROIs, no
shape or orientation labels and nothing that names the cells of Figures 5 and S3,
and the pulse polarity is never given (major). Among the 245 strobe recordings
read, the first image was taken without a laser flash in 194 and 97 other images
were too, none of them marked (major). 001274 has three to five recordings of each
wave per cell, where the Figure 5 legend averages 12 sessions (major). The text of
every TTX session (71 in 001271, 112 in 001274) says TTX "caused sustained
depolarization", which the data show in none of the 71, and in 001271 the change
to vehicle is not marked (major). Seven 20-kHz sessions of 12_4 in 001035 show no
cell (major); this finding came in the last revision and no verifier has reviewed
it. 001030 and 001031 name C57BL/6 mice where the paper used Sprague-Dawley rats,
and make each combination of neuron and voltage a subject (major). Among the minor
findings, the first frame of every movie is 2 to 4 times brighter than the next,
the movies are 16 x 16 pixels where the Methods give 64 x 64, the electrode gap is
140 um against 120, half the recordings of 001273 store their images in backward
order, 001273 has 17 experiments against 19, 112 of the 136 recordings of the last
series of 001274 were made in TTX, and 001048, calcium imaging of HEK cells, names
this paper but is not in its list. In the paper, the parallel and perpendicular
cells are compared with a paired test in the Results and an unpaired one in the
legend of Figure 4, and the temperature rises follow from neither the peak nor the
RMS field. Six questions are put to the paper's authors: how APs were detected and
their duration measured, whether the camera's level was subtracted, which neurons
and AP count give 57.7 V/cm and whether the field was set or measured, the ROI
size, debris region and fit settings, how sustained depolarization was judged, and
which dataset and recordings belong to which figure.

The author's points on the protocol: the claims file asks for an Otsu outline of
the soma, but the stored movies are already cropped to it, and the whole frame was
used; the AP rule does not say how to read peaks from noise, and taken literally
it finds APs in 35% of the sessions with TTX or no stimulus; it is not said
whether a variant outside the criterion that changes the outcome makes it
`assumed`; cells C7 and C8 are blocked without labels although one cell behaves
like C7, since choosing it by its behaviour would be circular;
`figs1-eight-neurons` tests what was deposited and not the paper; `measured` takes
one number per expected value where some values cover several groups; finding
cells that can be copied and run would each have to reload the data, and they
reuse what the notebook has loaded; and no rule covers a dataset that is listed
for the paper but is not its data (001048), which was pinned and recorded as a
finding.

---

In this data, unmodulated kilohertz sine waves excited most neurons, not all as reported, and evoked more action potentials than waves modulated at 20 Hz; tetrodotoxin abolished both firing and sustained depolarization. The 2-kHz excitation threshold did not reproduce (93.6 V/cm against 57.7), and the files say the delivered field was lower than stated by an unspecified factor. Sine waves polarized the membrane less than brief pulses, but sensitivity to pulses was too low, probably because the paper mentions no subtraction of the camera's dark level. Charging times did not match in regions rebuilt from the images. Whether low conductivity halves thresholds, or cell orientation slows charging, could not be tested because recordings and labels are missing.
