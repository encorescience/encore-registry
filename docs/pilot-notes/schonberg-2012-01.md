# schonberg-2012, Schonberg et al. 2012

Nineteen claims reproduced on the dataset, two partially and one not
reproduced, and nine blocked for missing data; `neurosynth-vmpfc-terms`, on the
NeuroSynth database alone (`data: elsewhere`), is counted apart and reproduced.
Three outcomes rest on an assumption: `fig3a-temporal-decrease` and
`vmpfc-decrease-vs-baseline`, that the first-level model has no motion
regressors, the first also that cash-outs have their mean RT as fixed duration,
and `neurosynth-vmpfc-terms`, that the values were made with NeuroSynth's own
default method. Both verification rounds agreed with all 32 outcomes and nothing
was proposed after the second, so there was no third round. It pins version
1.0.0. The paper, "Decreasing Ventromedial Prefrontal Cortex Activity During
Sequential Risk-Taking: An fMRI Investigation of the Balloon Analog Risk Task"
(Frontiers in Neuroscience, doi:10.3389/fnins.2012.00080), scans 16 volunteers
while they pump red, green and blue reward balloons that may explode and a gray
control balloon, and reports that with successive pumps activity rises in
anterior insula, dorsal anterior cingulate and right dorsolateral prefrontal
cortex and falls in vmPFC. The claims were written from the version of record
without its figures; the paper links no analysis code. The imaging claims could
be tested, except the comparison between balloon colours, and so could the
effects of run on behaviour with the colours pooled; the eight other claims that
need the colour could not. The rise with pumps is found at all four peaks, and
the vmPFC decrease against the control balloon in a cluster of 1625 voxels (paper
1867) with z = 3.92 (paper 4.25), both in every model run. The same decrease
against baseline reproduces (431 voxels, p = 0.011) but is lost with motion
regressors, where the cluster shrinks to 282 voxels before correction while its
height stays, and without sub-08. The temporal decrease is marginal on the right
(318 voxels, p = 0.044) and partial under either alternative reading.
`cash-parametric` and `fig4b-cash-rt` would be partial without sub-15, whose
motion of 2.06 mm is just over the paper's 2 mm limit.
`fig5b-explosion-vmpfc-negative` is not reproduced: no cluster is significant
(smallest corrected p 0.93 in the main model), with z up to 3.22 near the peak
against 3.61. Signal loss is ruled out, and a separate pump event for the press
that explodes the balloon stays an untested cause, as the dataset has one event
for both. `table2-peak-z` is partial with 24 of 33 peaks within 10%, and
`no-run-effect` because the RT of all pumps changes over runs (F(2,30) = 4.14, p
= 0.026, against 1.925 and p = 0.16), which cannot be settled without the colour.
The NeuroSynth values (0.91, 0.80 and 0.73) are within tolerance on weak
evidence, as none of the 32 studies with "losses" reports a peak near the voxel.
Onsets are timed from the first acquired volume, which the paper does not say
and the data settle. Round 1 asked for the group result with onsets at 0 s, for
tests of pump RT without slow presses and for the signal coverage in vmPFC; they
were added, with fits leaving out sub-08 or sub-15, and at 0 s only 3 of the 33
peaks match. Round 2 found four sentences the outputs did not fully support,
among them that the test in the ventral striatum has limited power, which were
corrected. The author asked a reader no questions. The analysis uses FSL 4.1.6,
the paper's version, with `film_gls` and `flameo` rewritten in Python and
compared with the originals, as `flameo` was stopped after 25 minutes on one
contrast; FSL's own package server kept dropping connections, so the Debian
packages were used. The behaviour notebook took 1.5 minutes and the imaging
notebook 41 minutes on four processors at first, and the imaging notebook 45
minutes at the end.

The events do not say whether a reward balloon was red, green or blue, the
paper's main behavioural factor (major): all reward pumps, cash-outs and
explosions are pooled under one trial type each, in all five snapshots, and none
of the 1340 files of the original OpenfMRI deposit gives the colour either. Nine
claims are blocked for this, and the maximum number of pumps of a balloon cannot
be known. Over all colours, trials (72.38) and cash-outs (41.88) per participant
equal the sums of the Table 1 means. The other findings on the data are minor.
The events files have no JSON sidecar, so no column is described; that the press
that explodes a balloon is recorded only as the explosion, without a response
time, is not stated, and one control pump (sub-08, run 1, 469.166 s) has no
response time. The duration column is 0.772 s for every event, explosions
included, while mean response times are 0.730 s for reward pumps, 0.691 s for
control pumps and 0.922 s for cash-outs. The three functional runs of sub-01 have
33 slices, where the other 15 participants and the paper have 34. The sex of
sub-05 is written with a stray comma, so a count of M gives five men where the
paper has six. The model files on OpenfMRI define the contrast of reward against
control pumps, and its negative, with the same sign for both regressors, so they
are sums; the maps of Table 2 are reproduced with the difference, so the paper's
analysis probably did not use this file. In the paper, Table 2 labels the peak of
Cash Average as right occipital fusiform gyrus but prints x = -38, and the
largest value here is on the left; and the text reports bilateral medial temporal
lobe activation where Table 2 lists lateral orbitofrontal cortex and temporal
poles. Four questions are put to the paper's authors: whether the motion
parameters were in the first-level model, which fixed duration the cash-out
regressors had, whether the press that explodes the balloon was modelled as a
pump, as an explosion or as both, and when the NeuroSynth values were read and
with which radius.

The author's points on the protocol: it asks for streaming only, but FSL needs
files, so intermediates were written to a temporary directory that is deleted;
`lock` covers Python packages only, and FSL 4.1.6 came from the Debian archive
with each package's SHA256 checked in the helper; it does not say whether slow
original programs may be replaced, and the rewrites were recorded as a deviation;
it does not cover a main factor that is missing while its margin can be tested,
and the run effects were tested with colours pooled and the possible effect of
pooling shown; `measured` has no rule for a value with no match, and the largest
uncorrected Z was given for three Table 2 rows; the seed rule covers claims only,
and the software checks used the seed of `table2-peak-z`; the OpenfMRI bucket has
no version to pin, and it was used only to look for the colour and to describe a
sign error; and the protocol's example headings are bold where the prompt allows
bold only in the "Result" openers, and the prompt was followed.
