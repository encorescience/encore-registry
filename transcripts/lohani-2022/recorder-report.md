I wrote both files and changed nothing else: `docs/pilot-notes/lohani-2022-02.md` and `summaries/lohani-2022-02.md` (118 words). Nothing is committed.

# lohani-2022, Lohani et al. 2022, second attempt

Ten claims reproduced on the dataset, eight partially, three not reproduced and
four blocked, all four for missing data; the link claim `allen-parcel-link`,
that the paper's Allen parcel masks can be laid on the files' pixels, is counted
apart and partially reproduced. Seven outcomes rest on an assumption, the link
claim among them. The first verification round agreed with 24 of the 26 outcomes
and gave `fig3c-ach-sustained-face` as partially reproduced where the record had
reproduced, and held that `s3-hemodynamic-correction`, which the record had
blocked, could be tested in part; the author took both, and the second is now
partially reproduced. The second round agreed with all 26 and nothing was
proposed after it, so there was no third round. The attempt pins `draft`,
modified on 2026-12-04. The paper, Lohani, Moberly et al., "Spatiotemporally
heterogeneous coordination of cholinergic and neocortical activity"
(doi:10.1038/s41593-022-01202-6), images acetylcholine (ACh3.0) and calcium
(jRCaMP1b) together across the neocortex of awake mice, and reports that
behavioral state is linked most strongly to ACh in frontal and to calcium in
posterior areas, that facial movement is the best predictor of both, and that
facial movement and locomotion change the correlations between areas and between
the two signals. The claims were written from the accepted manuscript in PubMed
Central, as the version of record is not open access. The imaging claims could
be tested on 4 of the paper's 6 mice; the ECoG, scopolamine, sensor validation
and cholinergic axon claims could not, and the hemodynamic correction only in
the ACh3.0 mice. The gradients of the regression are inverted as reported (rho
-0.716 for ACh and 0.575 for calcium, against -0.871 and 0.574), and face
movement predicts both signals best in 4 of 4 mice, though for calcium by 0.0001
in R2 in grabAM07. Locomotion lowers ACh correlations in 158 of 253 pairs, and
face movement raises calcium correlations in 104. `fig5-coupling-up-with-face`
is partial with 2 of 23 parcels where the criterion asks for 12, and
`fig5-coupling-down-frontal-with-locomotion` finds no parcel, the largest
decrease being in MOs (uncorrected p = 0.006, corrected 0.51). Four outcomes
turn on one session, grabAM07 11262019, which the claims file leaves out for
want of an air-puff table that the draft now has, and which gives that mouse its
only matched epoch: without it `fig3c-ach-sustained-face`,
`fig3d-ach-frontal-above-visual` and `fig4a-ach-correlations-up-with-face` would
be reproduced and `fig3c-calcium-sustained` partially reproduced. The record
calls the rise of ACh correlations with face movement undecided by these data:
0 of 253 pairs pass with 10,000 permutations, where 16 must reach the smallest
possible p before any does, and 10 to 12 pass with 100,000. The two claims of no
difference in ACh between face movement and locomotion reproduce with weak
support, and the tolerances are the paper's SEM over 6 mice applied to 4. The
link claim is partial under a mask rule relaxed after one of 32 movies failed
it; read strictly it would be not reproduced. Round 1 also found that the epochs
match the paper's Supplemental Table 1 only when the quiet period after the last
run is left out, which became the main analysis, and that the paper's code runs
paired t-tests where the criterion uses a pooled LSD, so both are now shown;
tables leaving out each mouse and a comparison with the published Figure 2
values were added. Round 2 found that the summary counted three outcomes
depending on that session where there are four, and that two findings named
cells that did not show all they state, which were corrected. Against the first
attempt five outcomes changed: `fig3c-calcium-sustained` from partially to not
reproduced, `fig3d-ach-frontal-above-visual` from reproduced to partially and
`fig4a-ach-correlations-up-with-face` from reproduced to not reproduced, all
three because the draft has the air-puff table of that session;
`fig3c-ach-sustained-face` from reproduced to partially, from the reading of the
last quiet period together with that session; and `s3-hemodynamic-correction`
from blocked to partially, as the signals were rebuilt from the raw movies. The
attempt was blind to the first. Five questions went to a reader in
`questions/lohani-2022.yaml`. The notebook ran in 225 s at first, 1,147 s after
round 1 and 1,025 s after round 2. No model fit or claim test failed, though a
few of the author's scripts crashed during development and were fixed;
Supplemental Table 3 could not be downloaded, so the significant pairs are not
compared with it.

The dataset was converted by CatalystNeuro (catalystneuro/higley-lab-to-nwb). It
holds 4 of the paper's 6 ACh3.0 and jRCaMP1b mice and none of the data behind
the ECoG, pharmacology, control mouse (GFP, mCherry), sensor validation and
cholinergic axon results, so four of the 26 claims cannot be tested and a fifth
only in the ACh3.0 mice (major). Three sessions of the four mice that the paper
analysed are also missing, one of grabAM06 and two of grabAM08 (major). The
other findings on the data are minor. The control dF/F (`DfOverFControl`) is
smoothed in time over five raw frames, a Gaussian with an SD of one frame, which
neither its description nor the paper's Methods or code says. In the calcium
dF/F of grabAM08 11232019-spont, 263 of the 401 pixels of right auditory cortex
are NaN in every frame read, which the files do not mention, so the stored R-AUD
trace averages the other 138. The files with visual stimuli do not say on which
side of the mouse the monitor stood, the sex of all four mice is U, and the age
is the same range, P60D/P100D, for all. Of the first attempt's eleven findings,
eight are fixed (the times of the dF/F movies and of the face, pupil, eye and
video series, the parcellated series, the dF/F descriptions and Allen parcels,
the visual stimulus columns, the missing air-puff table, the selection of puffs,
and the units and sign of wheel speed), one is partly fixed (the pixels without
calcium data, zeros before and NaN now) and two are still present (the side of
the monitor, the missing mice and data). In the paper's code, the script for
sustained states keeps the quiet period after the last run, while Supplemental
Table 1 fits only without it (24.20 s for grabAM05 11222019-spont, where the
script gives 29.20 s); paired t-tests are run where the paper names LSD, and a
pooled LSD on the paper's calcium numbers would give p = 0.249 for high against
low face where it reports 0.020; and the baseline filter has a length of 1000
where the Methods give 100, with the files' control dF/F matching the longer
one. The questions put to the paper's authors are whether the quiet period after
the last run was left out, whether epochs were averaged or the frames of a
session pooled, whether both hemispheres were used for Figure 3d, whether air
puffs with locomotion near them were left in the quiet periods, and for Figure
S3 whether the minimum was taken in each trial or on the mean of the trials (p =
0.037 and 0.193 for calcium here), how the pixel-wise regression was done and
whether the 395 nm signal was smoothed before it.

The author's points on the protocol: it does not say what to do when a new draft
removes the reason for a choice in the claims file, and the paper was followed
with both versions shown; the mask criterion does not say whether each movie
must match alone or a session's two movies together, and they were taken
together; it asks for non-zero pixels where those outside the brain are now NaN,
so finite, non-zero pixels were counted; with 10,000 permutations at least 16 of
253 pairs must reach the smallest possible p before any can pass, and the
criterion was kept; `s3-hemodynamic-correction` has no criterion, and it was
blocked at first; "averaged over epochs and sessions" can be read in more than
one way, and the alternatives were shown; and the handover removes the
conclusion cells but not the outcomes the cells print for each variant, which
the verifier therefore sees, and the protocol should say whether that is
allowed.

**Summary**

Several of the paper's main findings held up in this data, but others failed or held only in part. Behavioral state was linked most strongly to acetylcholine in frontal cortex and to calcium in posterior cortex, facial movement predicted both signals best, and locomotion reduced correlations between areas, as reported. Acetylcholine correlations did not rise significantly with facial movement, nor calcium consistently with locomotion, both decided by one mouse with a single usable epoch. Coupling between the signals rose with facial movement in only 2 of 23 areas and showed no significant frontal drop with locomotion, in four of the paper's six mice. The electrocorticogram and scopolamine findings could not be tested, as the dataset lacks those recordings.
