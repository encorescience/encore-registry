# grandjean-2019, Grandjean et al. 2019

On the dataset alone no claim reproduced, one is not reproduced and 12 are
blocked, all for missing data; the 21 claims that also use the Allen mouse brain
atlas or Allen projection and expression maps (`with_inputs`) are counted apart,
with 11 reproduced, eight partially and one not reproduced, and one,
`figs14-normalised-no-difference`, blocked as `other`. Twenty of the 21 tested
outcomes rest on an assumption, mostly the region masks, which were remade from
the Allen atlas, and the choice of sessions behind the paper's n = 10, and
`fig5b-fluoxetine-voxelwise` is seed sensitive. The first verification round
agreed with 32 of the 34 outcomes and gave `figs9e-no-response-without-chr2` as
partially reproduced and `fig5c-fluoxetine-regions` as reproduced where the
record had not reproduced for both; the second agreed with all 34, and no
outcome was changed after it, so there was no third round. It pins version
1.1.3. The paper, "A brain-wide functional map of the serotonergic responses to
acute stress and fluoxetine" (Nature Communications 10:350,
doi:10.1038/s41467-018-08256-w), stimulates serotonin neurons of the dorsal
raphe nucleus (DRN) with light in anaesthetised mice during cerebral blood
volume (CBV) fMRI, and reports a CBV increase in the DRN with decreases in much
of the brain, a response that follows serotonin receptor expression better than
DRN projections, suppressed cortical activity, a weaker response after acute
restraint and a stronger one after fluoxetine. The claims were written from the
full text, the supplement and the Reporting Summary, and the paper links no
analysis code of its own. The fMRI claims other than `figs14` could be tested,
with Python code and ANTs in place of AFNI, FSL and BROCCOLI; those on
histology, slice recordings and in vivo electrophysiology, among them all of
Figure 3, could not. The DRN and mPFC respond in opposite directions in both
protocols, but the short DRN response (+0.124 %) is no larger than in eYFP mice
(+0.196 %), and the trace, which rises by 1.56 % against 0.19 %, is the better
evidence, as it peaks 26 s after light onset, when the response model is past
its peak. The voxel-wise map has one negative cluster (p = 0.0014) and no
positive one, in the DRN or elsewhere. The response in mPFC shrinks over the six
blocks from 2.70 to 1.65 % (2.6 and 1.7 % in the paper), in 2 of 24 readings,
and the rebound overshoot rests on the long protocol and is not shown against
the level before stimulation (p = 0.684). The response does not correlate with
projection density (r = -0.018) and does with 5-HT1F, 5-HT2A and 5-HT2C
expression, but these explain 27.1, 41.5 and 36.1 % of the variance where the
paper has 52.6, 21.2 and 30.8 %. CBV is 3.03 to 3.65 times BOLD and not seven
times, and the mean frame-wise displacement is 0.0078 mm against 0.021 mm, with
a radius for rotations that the paper does not give. Restraint weakens the
response in one cluster of 8620 voxels (p = 0.0061) and in 25 of 39 regions, but
not significantly in the DRN, and without session 620-5 in none of the regions.
Fluoxetine strengthens it voxel-wise when scans are combined first, with a
single voxel in the peri-hippocampal cortex, and none under one of the five
registrations; by region none of the four areas named is significant with one
value per session (adjusted p 0.069 to 0.127), while all four are with scans as
units. Much of that contrast is the controls' response fading. `figs14` divides
by a DRN response that cannot be told from zero with the adopted mask; read
literally it gives "not reproduced" (37 of 38 areas differ), two other masks
give 0 and 30 of 38, and the block was decided after the result was seen. Round
1 doubted the position of the DRN mask, and in reply the optic fibre, visible in
the anatomical scans, showed that the affine fit had stretched the scans front
to back; a linear fit that keeps the group's size replaced it and every regional
and voxel-wise result was computed again. This changed
`figs9e-no-response-without-chr2` from not reproduced to reproduced and
`figs12e-htr2c-correlation` from reproduced to partially reproduced, while the
author kept `fig5c-fluoxetine-regions`, as the one reading that passes counts
two differences from the same scan as independent. Round 2 accepted the new fit
and that choice, and found unsupported sentences, which were corrected, and one
scan wrongly included in a critical finding, which was taken out. Two questions
went to a reader in `questions/grandjean-2019.yaml`, whether the short protocol
should count for the rebound and whether scans as rows fit the paper's
fluoxetine test. Two early full runs disagreed, as the `random_seed` argument of
the ANTs package has no effect, and the seed is now set through an environment
variable. The author's final run took 39 minutes, and the last clean run, after
round 2, 30 minutes.

The BOLD scans of sub-603 session 5 and session 6 (run 4 in both) are the same
recording, equal in every value, with different listed light onsets (152 and 150
s); the copy in session 5 seems to be the wrong one, in which case that
session's BOLD scan is missing (critical). The light onsets listed for three CBV
scans do not fit the signal: 150 s for sub-562 session 2 runs 2 and 3, where the
response fits best from 178 and 176 s, and 134 s against 122 s for sub-620
session 3 run 3, and nothing in the files says so (critical). The first scan of
sub-620 session 2 is filed as CBV but looks like a BOLD scan, as its mean image
correlates at 0.601 with the session's next CBV scan within the brain of the
template, where the next lowest session gives 0.931, and its response has the
opposite sign (major); this is an inference from the images, and no verifier
reviewed it. The laser-power session of sub-562 is listed in `participants.tsv`
but missing, which leaves 5 of the paper's 6 mice for that comparison and 9 of
the 10 sessions that seem to form Figure 2 (major). The sidecars of all 27 BOLD
scans repeat the echo time (0.0056 s) and the description "CBV iron contrast" of
the CBV scans (major). The condition codes g100, o100 and ul100, on 6, 12 and 1
CBV scans, are not described, so these scans cannot be used (major). The
histology, the electrophysiology and the paper's region masks and template are
not in the dataset, and the paper names no other place for them (major). The
other findings on the data are minor: the images of sub-573 session 1 miss about
a third of the DRN mask, `CHANGES` of 1.1.3 reports a corrected
`participants.tsv` that is the same as in 1.1.2, and the mice weigh 21.2 to 34.5
g where `participants.json` gives between 20 and 23 g. In the paper, the sample
sizes seem to count sessions as animals, as the 10 mice of Figure 2 are sessions
of 6 mice and the 9 fluoxetine mice are 9 sessions of 6 mice, and the gain of
CBV over BOLD is seven-fold in the Results, nearly ten-fold in the legend of
Supplementary Figure 9g and about 4.5-fold in the traces drawn there. The
questions put to the paper's authors are whether the region masks and template
can be shared; which test compared the regions in Figures 4c and 5c, and on what
unit; whether scans were averaged before the voxel-wise tests; which mice and
sessions form the n = 10, 8 and 7; how frame-wise displacement was computed; how
the 2.6 and 1.7% were measured; which Allen expression measure was used and
whether the values for 5-HT1F and 5-HT2A are in the right order; and what rule
excluded non-responders.

The author's points on the protocol: the prompt pins 1.1.3 where the protocol
says to pin the version the paper cites (1.1.2), and 1.1.3 was used, with only
`CHANGES` and `dataset_description.json` shown to differ; there is no seed rule
for a random step shared by all claims, and the registration was seeded with the
checksum of `grandjean-2019/registration`, with four more seeds; an outcome must
follow the first seed even when the other four disagree, which decided
`figs9e-no-response-without-chr2` at first; no block reason fits a criterion
that divides by a response near zero, and `other` was used; some criteria define
no partial outcome and were applied as written; it is unclear whether `assumed`
applies when the claims file itself calls a choice an assumption, and it was set
for the region masks; the ten-minute target does not fit 7.5 GB of scans with
five registrations, and the run stayed under the 60-minute limit; AFNI, FSL and
BROCCOLI cannot be locked in a Python environment, and their steps were repeated
in Python and with ANTs as a deviation; a major `data_missing` finding needs a
cell that shows it, and it was pointed to the `sanity` cell; and the run stamp
covers the README, so a wording fix there would force a full rerun.
