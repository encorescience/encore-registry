# brezovec-2022, Brezovec et al. 2022, second attempt

Ten claims reproduced on the dataset, four partially and two not reproduced;
the 38 claims that also use outside data, the neuropil atlas or the hemibrain
connectome (`with_inputs`), are counted apart, with 23 reproduced, 11 partially
and four not reproduced. None is blocked. All outcomes but
`figs1e-walking-bouts` and `fig3-movement-threshold-sd` rest on an assumption,
most often that the imaging plane of each voxel, recovered by matching its
activity to the raw movie, gives its time. The first verification round agreed
with 52 of the 54 outcomes and gave `fig2c-lobula-bands` as not reproduced
where the record had partially, which the author took, and
`figs3c-width-grows-with-lag` as partially reproduced, where the author kept
reproduced; the runs it asked for also moved `fig6d-network-sizes` from not to
partially reproduced. The second round agreed with all 54 and nothing was
proposed after it, so there was no third round. The attempt was made blind to
the first (brezovec-2022-01), whose 20 claims came from the preprint and share
no claim id with these, so no outcome can be compared. It pins version
0.240106.0043. The paper, Brezovec, Berger, Hao, Chen, Druckmann and Clandinin,
"Mapping the neural dynamics of locomotion across the Drosophila brain"
(Current Biology, doi:10.1016/j.cub.2023.12.063), images the whole brain of
nine walking flies and reports that signals related to walking are widespread,
that forward velocity is mapped symmetrically and turning on the ipsilateral
side, that peak times run from before to after the change in velocity, and that
the maps, registered to the connectome, point to networks for turning and
forward velocity. The claims were written from the author manuscript in PubMed
Central, its supplement and the paper's code, without the images of the main
figures. Every claim could be tested, on every second plane of the registered
movie and with an affine-only alignment of the atlas and connectome, but the
0.2 threshold of `figs6a-turning-voxels-connected` leaves at most one cluster
per fly and was replaced by 0.1, and `fig6d-two-turning-subnetworks` and
`fig6f-three-dns-receive-network-input` rest on the paper's own Table S1, which
tests its list and not the imaging data. 37.3% of the brain volume is
correlated with walking on the voxel map, against 39%, though the supervoxel
map, the reading the text best supports, gives 53 to 62%. The forward map
correlates with its reflection at r = 0.75 and 0.78, the ipsilateral side peaks
first in 89% (mode) and 96% (median) of 28 paired regions, and the dorsal half
of the lateral horn leads forward velocity while the ventral half follows it.
Not reproduced are the share of voxels that respond to all three velocity
components (17 to 18% against 10%), peaks more than 1 s after the change in
velocity (the latest region is at 720 ms), the bands of the lobula, the two
layers of the fan-shaped body, the absence of a unique contribution of walking
state and the separation of the two networks, which share three cells. The
fan-shaped body outcome is a judgement against the letter of the criterion, as
the troughs between its peaks are 0.90 to 0.98 of the lower peak. Walking state
has a unique contribution in 4.5 to 5.9% of supervoxels with the code's
definition and in 0.4 to 0.8% with the movement threshold, under which the
claim would be reproduced. DNa02 ranks 18th of 25,144 neurons for overlap with
the turning map, against 6th of 24,691, and the networks have 64 and 45 cells
against 48 and 54, a fragile result. If exactly one of the camera and
microscope images is mirrored, ipsilateral and contralateral change places:
`fig1-turning-ipsilateral`, `fig3cd-ipsilateral-first` and
`fig4ij-optic-lobe-order` would fail, the turning network would have at most 12
cells, and the lobula claim would meet its criterion. Round 1 found that the
turn sign was assumed against the evidence in the files, that the notch filter
sat at 1.8 Hz and not at the files' volume rate of 1.8797 Hz, and that other
definitions of walking were not run downstream; the filter was moved and the
runs added. Round 2 found sentences the outputs did not support, among them a
wrong count of flies for `figs6a-turning-voxels-connected`, and that a script
comment in the paper's code labels positive turns as left, which the record had
left out; these were corrected. The author asked a reader no questions. The
first full run failed after 194 s on the wrong connectome table, which was
fixed; the notebook then ran in 2122 s with peak memory 10.4 GB, and in 39
minutes with 11.4 GB at the end. At the reconciliation the main notebook failed
twice, 90 s in, as Zenodo answered the download of the atlas registration with
a 403, so the full entry run did not pass there; the notebook was unchanged
since the author's last run, which passed.

The dataset was converted by CatalystNeuro
(catalystneuro/clandinin-lab-to-nwb). The files do not say which sign of
dRotLabZ is a right turn, nor which side of the registered brain is the fly's
right (major): in the camera videos a positive value goes with a leftward shift
of the ball's near surface (r = -0.55 to -0.98 in nine flies), a left turn if
the image is not mirrored, while the paper's Figure 1B calls positive
velocities clockwise, and in all nine flies the registered movie is a mirror
image of the raw stack, which the files do not mention. They hold no slice
times and no map from the registered GCaMP movie to the raw one, only one start
time and one rate (1.88 Hz) per movie, where the paper used a time stamp per
slice; a registered plane mixes 20 to 34 of the 49 imaging planes, recorded 172
to 292 ms apart (major). The FicTrac times are nominal and the files do not say
so: every series and video starts at 0 s at exactly 50 Hz, as the conversion
code made them, and its notes list the synchronization data as missing, so the
two streams are consistent with one clock only to within a few hundred
milliseconds, where the paper's filters have steps of 20 ms (major). The other
findings on the data are minor. All FicTrac series have the unit meters and the
conversion 0.0045 but hold radians, radians per frame or an error score, and
RotationDeltaError, described as radians, holds values between 1048 and 11130
(fly 087). The registered movie has a grid spacing of 1 in an unknown unit, and
its 314 x 146 x 91 voxels fit the common atlas at 2 um, which is stated
nowhere. The files hold no atlas image, mean brain, region labels or warp and
name no source for them, and no supervoxel labels, depth map or
motion-corrected tdTomato movie. The metadata link only the bioRxiv preprint,
not the published paper or its analysis code. Of the ten findings of the first
attempt seven are still present, two are partly fixed and one is fixed, the
last three because the published paper replaced the preprint and not through a
change in the files. The paper's code calls np.sqrt on two arguments, so its
walking variable ignores the rotational velocity, and it prunes networks by
synapses divided by each cell's total where the Methods use the average number.
The text gives 48 cells for the turning network and Table S1 lists 59, the
Introduction calls the two networks completely distinct while Table S1 lists
LHCENT3_R in both, and the Results cite for the Nodulus Figure 2G, which the
legend calls the Ellipsoid Body. The questions put to the paper's authors are
which width and frequency the notch filter had and whether Figure S3C shows
deconvolved filters, how the latest peak was measured, which sign is a right
turn and whether an image was mirrored, how walking was defined for Figure 5A,
which contours were used in the four network searches, and how the movement
threshold was applied to the temporal filters.

The author's points on the protocol: five seeds are impractical for a random
step inside a long pass over the data, and the supervoxel projection was drawn
under the claim's seed only; it is unclear whether an atlas or connectome
matched by space needs a link claim, and none was added but the fit of the
labels was shown; no rule covers a main threshold that selects nothing, and
`figs6a-turning-voxels-connected` was judged at the lower thresholds its
criterion names; none covers method details left open beyond the criterion's
readings when their results differ, and a match under any of them was counted
and marked as assumed; for a criterion with no partial outcome
(`fig2c-lobula-bands`) the protocol's general definition was used at first;
`seed_sensitive` does not cover a result that changes with tiny numerical
differences, which was described in the notes; the cell IDs of Table S1 sit
uneasily with the rule against embedded numbers, and were kept under the
200-number limit with their source cited; and the README places
`docs/design.md` in another repository, so it was not read.
