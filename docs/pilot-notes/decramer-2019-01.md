# decramer-2019, Decramer et al. 2019

Ten claims reproduced on the dataset, two partially, two not reproduced and 27
blocked, 25 for missing data and two for insufficient metadata. Four outcomes
rest on an assumption: `mua-selectivity-latency`, that the deposited standard
error is the one of the latency rule and is taken over channels;
`fig5-scrambled-no-tuning` and `fig6cd-scrambled-no-tuning`, that the paper's
regressions are on the 20 rank means; and `fig7-average-rf-bilateral`, that the
workbook's columns run from left to right. Both verification rounds agreed with
all 41 outcomes and no change was proposed after the second, so there was no
third round. It pins version 38603. The paper, Decramer, Premereur,
Uytterhoeven, Van Paesschen, van Loon, Janssen and Theys, "Single-cell
selectivity and functional architecture of human lateral occipital complex"
(PLoS Biology, doi:10.1371/journal.pbio.3000280), records single units,
multi-unit activity and LFP from one 96-channel Utah array in the lateral
occipital complex (LOC) of each of two patients with epilepsy, and reports
selectivity for intact over scrambled objects, for individual shapes and for 3D
structure, preferences that differ between electrodes 400 microns apart, and
large receptive fields. The claims were written from the version of record, with
figures viewed for axes and conventions only; the paper links no code. The
deposit holds the values behind the figures and not the recordings, so 14 claims
could be tested, and every count of responsive or selective units and channels,
the single-unit latencies, the ANOVAs and the behavior could not. High-gamma
power over 0 to 400 ms is higher for intact than for scrambled stimuli in all
four comparisons (1.93 against 1.57 for shapes in patient 1, 2.31 against 1.77
in patient 2), and the multi-unit selectivity latency is 125 ms with shapes and
lines pooled. The ranking slopes match Table 2 (0.0404 and 0.0443 for single
units), and the neighbors' slopes for shapes are 0.13 to 0.40 of the center
electrode's, but these claims show that the table follows from the deposited
curves, not that the curves follow from the recordings.
`fig6cd-high-gamma-range` is partial because patient 2 has a ratio of 2.63 where
the paper gives 3 to 4, and `fig8c-selectivity-across-depth` because the
direction holds at every depth but its significance could not be tested.
`fig6cd-scrambled-no-tuning` is not reproduced because patient 1's interval
(-0.0129 to -0.0025) excludes zero, as it does in the paper's own Table 2, and
`fig7a-rf-size` because the four example maps give 164 to 258 square degrees
against 473; the maps of the other units are not deposited. The average
single-unit receptive field reaches into the ipsilateral hemifield only, with 0
of 10 contralateral positions above half of the maximum. Round 1 found that
dividing each trial's power by its own baseline puts the average above 1 even
without a response, and that the side of the receptive field maps does bear on a
claim, where the notebook said it did not; in reply noise was simulated through
the paper's steps, which leaves the rise from 30 to 120 Hz well supported and
one below 30 Hz not established, and the receptive field outcome was marked as
assumed. Round 2 found seven sentences the outputs did not fully support, which
were corrected with no outcome changed, and that the statement of
`fig7-average-rf-bilateral` is broader than the paper's sentence, which went to
a reader in `questions/decramer-2019.yaml`. The author's work took about 30
minutes, and the notebook ran in about 105 s at first and 137 s at the end. No
run failed.

The deposit holds figure values only, though the README calls the files raw data
(major): there are no spike times, LFP traces, single trials, values per single
unit, reaction times or accuracy, no units of Figure 4, and no receptive field
maps beyond four examples and the averages, which blocks 25 of the 41 claims.
The arrays cannot be placed in the deposited images, as the CT scan and a
transformation to MNI space are missing and the paper gives MNI coordinates only
(major). The stereo T map of patient 1 is named "stereoVsmono_INTERACTION" in
its header and that of patient 2 "MainStereo", where the paper and the README
describe both as the main effect of stereo, and the contrast weights are not
deposited (major). The files do not describe their axes: the spectra have no
time or frequency axis and no electrode numbers, the receptive field maps do not
say which side is left, and the sign of d' in the Figure 9 workbook is not
defined (major). The high-gamma spectra of the 3D-selective sites have 14 and 11
rows, where the paper's numbers imply 16 and 34 sites (major). The other
findings on the data are minor. The LFP power of patient 1 is divided by its
mean over 200 ms before onset, where the Methods state 100 ms, and channels 182
to 268 of patient 2 were normalized to an interval the file does not show. Two
cells of the ranking workbook are mistyped (2006 for 2.006, and 2.42 at rank 12,
where 2.242 would give the slope of Table 2). The time vector of
`Pt2_spikerateMUA.mat` has 22 values for 14 bins, and the Figure 2 workbook and
the .mat files differ in every bin of the single-unit curves, by up to 0.056,
and in five multi-unit bins, by up to 0.172, where the workbook looks
mis-entered. The LFP files hold 163 and 268 channels, where the paper calls 164
and 269 responsive, 22 channels of patient 2 and 3 of patient 1 have power above
50 times the baseline at some point, up to 1,684 times, and example 3 of the
receptive fields has a maximum of 1.741 where the others have 1. In the paper,
three rows of Table 2 are misprinted, the high-gamma slope of patient 2's
neighbors for shapes is 0.0285 where the deposited means give 0.0296, which is
not explained, and the sentence that scrambled controls show no significant
tuning in high gamma disagrees with Table 2 for patient 1. Four questions are
put to the paper's authors: which units and which rule give 473 square degrees,
over what the standard error of the latency rule is taken and whether the 125 ms
is that of the average response, whether the regressions of Table 2 are on the
20 rank means, and how the half-maximum of high-gamma power was defined.

The author's points on the protocol: a claim that depends on a blocked claim
must be blocked, but the deposited averages already carry the authors'
selection, so such claims were tested and this was recorded as a deviation; the
Dryad guide tells notebooks to read `/tmp/dryad/...` but the entry check rejects
that path as a quoted string, so it was built from parts; one passage asks for
the SHA-256 and another accepts the MD5 for older files, and both were printed;
there is no outcome for a table that follows from the deposited curves, and the
normal outcomes were used with a note; a claim was blocked when a required part
could not be run, unless its criterion defines a partial outcome; two no-tuning
claims ask for a regression on every channel, and the 20 means were used and the
outcomes marked as assumed; the rules do not cover outside data that decides
nothing, and the MNI template used to show how uncertain the array position is
was listed under `inputs`; and it does not say whether blocked claims name a
cell, and each was pointed to the cell that shows what is missing.
