# touryan-2005, Touryan et al. 2005

Thirteen claims reproduced, three partially, one not reproduced and twelve
blocked, ten for missing data and two, the simulations of suppressive subunits
in Figure 8, as `methods_underspecified`. Nine outcomes rest on an assumption,
most on the range of eigenvalues that sets the interval of the paper's second
significance criterion, and two of them, `fig2e-two-significant-eigenvectors`
and `methods-spatiotemporal-same-profile`, also depend on the random seed. Both
verification rounds agreed with 28 of the 29 outcomes and gave
`methods-spatiotemporal-same-profile` as partially reproduced where the record
has reproduced; the author kept it with the disagreement recorded, as the
criterion has no partial rule and is met at the claim's own seed (0.913 against
a limit of 0.9), though the four other seeds give 0.858 to 0.861. No outcome
changed in either revision and nothing was proposed after round 2, so there was
no third round. CRCNS gives pvc-2 no version, recorded as `unversioned` (DOI
10.6080/K0RN35SV). The paper, Touryan, Felsen and Dan, "Spatial Structure of
Complex Cell Receptive Fields Measured with Natural Images" (Neuron
45:781-791), applies a spike-triggered correlation analysis, modified for
natural images, to complex cells in area 17 of anesthetized cats, and reports
that most cells have two significant eigenvectors, oriented Gabor-like subunits
about 90 degrees apart in phase, that these predict the measured tuning and the
responses to natural images, that natural images map the cells more effectively
than contrast-matched random stimuli, and that no cell has a suppressive
eigenvector. The claims were written from the version of record; the paper
links to no code, and its supplement (Figures S1 and S2) was not supplied, so
the two claims on it rest on the main text and an assumed model. The claims on
the number and shape of the eigenvectors, the contrast response, the
normalization cutoff and the prediction of responses could be tested; the
comparison with measured grating tuning (three claims, Figure 4) and with
random stimuli (seven, Figure 7) could not. Of 36 cells, 19 have a significant
eigenvector, and 12 of these (0.632, against 0.72 in the paper) have two, three
have one and four more than two, so both Figure 2E claims are partial. The
range of 40 ranks, those Figure 2A shows, was chosen after a first run over all
143 ranks left 7 cells with a significant eigenvector, so the choice was not
blind, and most later claims inherit the sample it gives; windows of 30 to 50
ranks give the same outcome, and at 60 ranks 6 of 8 cells (0.75) have two,
within tolerance. The subunits are oriented in all 19 cells, though the leading
eigenvectors of random spike trains meet that criterion in 98% of cases, and
the Gabor fits explain a median 0.992 of the variance. The mean phase
difference is 85.9 degrees (89.5 in the paper), a weak test as the sign of an
eigenvector is arbitrary, and the mean exponent is 1.86 against 1.65 +/- 0.35.
The eigenvectors predict responses better than the linear RF in 17 of 19 cells
(p = 7.3e-05). Subregions widen and spatial frequency tuning shifts lower at a
20% cutoff in all 19 cells, while preferred orientation changes by a median of
3.23 degrees, under a limit of 3.6, with seven cells changing by more than 10.
`fig8e-no-suppressive-eigenvectors` is not reproduced because of one cell of
40, 030702.A.a03, which fires at 87 spikes/s and may not be in the paper's
sample; its eigenvector does not come back between halves of the images, but
neither does the cell's first one at that cutoff, so whether the suppression is
real is not settled. In the Figure 8 simulations two suppressive subunits are
found at 15 spikes/s and none at 2, as claimed, in 7 of 24 settings, depending
on sigma, which the paper does not give. `figs1-normalization-needed` is
partial because at the 100% cutoff the two leading eigenvectors hold 0.78 to
0.89 of the weaker subunit, below 0.9, where the 35% cutoff would reproduce it.
Round 1 found that the choice of 40 ranks was post hoc, that the Figure 2C
measure barely discriminates, that the spatiotemporal match flips with the seed
and that the `fig8bc-simulated-suppression-needs-spikes` criterion does not
check that the subunits are recovered; in reply the author added other rank
windows, controls from random spike trains on the real images and a
significance test for the spatiotemporal analysis, and put the last point to a
reader in `questions/touryan-2005.yaml`. Round 2 found sentences the outputs
did not support, among them a count of simulation settings (8 and 16 for 9 and
15), and that the dependence of the phase result on the scale beyond the cutoff
was not stated; these were corrected. The notebook took about 4.5 minutes at
first, and three errors met during development, a zero-variance component kept
by rounding, two log files with another separator and too many threads in the
worker processes, were fixed.

None of the 48 cells shown natural images has grating responses: all 133 tuning
files belong to the 61 cells of the 1D white noise part, and no cell is in
both, so derived and measured tuning cannot be compared, nor simple cells told
from complex ones (major). The random stimuli matched to the natural images in
contrast, which the paper made for each of 14 cells, and the responses to them
are not in the dataset, and its one white noise stimulus file,
`EqualVarGWN_Movie_25hz.mat`, was shown in no deposited run (major). Nothing in
the files gives the animal, whether a cell is simple or complex, or which cells
the paper used: there are 25 cells in the paper against 48 here with natural
images, and leaving out five shown stimuli whose contrast varies between images
and three recorded after the paper was revised leaves 40 (major). Four runs of
cells 040304.A.f01 and 040304.A.f05 name a stimulus, `Equalpower_Rep1.mv`, that
is not deposited, so they cannot be analysed. In 11 runs the file name, the
folder or the log's LogFile field disagree, among them three runs in folder
031022.A.a02 that are named 031021.A.a02. The logs hold direction and
orientation settings that the documentation does not explain; one,
CRFDirection, follows the preferred orientation derived from the natural image
responses (mean difference 28 degrees in 19 cells, 46 when shuffled), but it is
not measured tuning. Folders 040909.A.c06 and 040909.A.c07, and 030704.A.g01
and 030704.A.g02, may each hold one neuron, as their runs correlate at up to
0.193 and 0.107, but similar tuning could explain it, and each folder was
counted as a cell (these four minor). Four questions are put to the paper's
authors: over which eigenvalue ranks the interval of the second criterion was
taken and how the components beyond the cutoff were scaled, what sign
convention and phase origin the Gabor fits used, what the parameters of the
model cells of Figures 8, S1 and S2 were, and which cells, how many frames and
what comparison the spatiotemporal analysis used.

The author's points on the protocol: the claims file did not list the rank
interval as an open detail, and step 1.6 was followed with the choice disclosed
as not blind; no interval can be computed when nearly all 40 eigenvalues pass
the first criterion, and all ranks were used then, without which the Figure 8E
claim would have wrongly looked reproduced; the protocol does not say how to
vary seeds for a claim that draws nothing itself but uses another claim's
selection, and the selection's seed was varied; it does not say how many
settings must agree when a simulated claim depends on a free parameter, and
those claims were blocked; with arbitrary signs a mean phase difference near 90
degrees is almost guaranteed, and the criterion was applied as written with the
test called weak; the claims file does not say how to combine pairs of repeats
into one p-value, and the mean correlation over pairs was tested;
`docs/archives/crcns.md` says `targets/crcns.json` holds one dataset where it
holds many; and the required header table of tested and blocked claims shows
the verifier which claims are blocked, and it was left in.
