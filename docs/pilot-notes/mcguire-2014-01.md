# mcguire-2014, McGuire et al. 2014

Twenty-four claims reproduced on the dataset, 11 partially and four not
reproduced, and three blocked for missing data. Twenty outcomes rest on an
assumption about a detail the paper leaves open, most often the HRF of the GLM.
The first verification round agreed with all 42 outcomes. The author then
changed `fig6b-residual-in-common-rois` from partially reproduced to reproduced,
because a run on another type of processor gave p = 0.0070 for left parietal
cortex in place of 0.0078, against a threshold of 0.0071; the second round
agreed with the other 41 outcomes and gave that one as partially reproduced,
which the author took. Nothing was proposed after it, so there was no third
round. It pins version 1.0.1. The paper, McGuire, Nassar, Gold and Kable,
"Functionally Dissociable Influences on Learning Rate in a Dynamic Environment"
(Neuron, doi:10.1016/j.neuron.2014.10.013), scans 32 participants with fMRI
while they predict where a bag will drop, and reports that they learn more after
surprising outcomes (change-point probability, CPP), under uncertainty (relative
uncertainty, RU) and, though it is irrelevant, with reward, that each factor has
selective BOLD effects in its own regions, and that the three converge in seven
common regions, among them dorsomedial frontal cortex (DMFC), that relate to
individual differences in learning. The claims were written from the accepted
author manuscript, without the figure images or the contents of Table S1, and
the paper links no analysis code. The behavioural and imaging claims on the
scanning session could be tested, except the rates of invalid trials; the two
claims on the follow-up session could not. The behavioural coefficients come out
close to the paper (CPP 0.529 against 0.53, RU 0.310 against 0.32, fixed
learning rate 0.393 against 0.39), and the reward coefficient (0.021 against
0.03) reaches p < 0.001 only when updates that end in an invalid placement are
left out too, a rule the author added. The CPP-selective effects in visual and
posterior cingulate cortex and the reward-selective ones in ventral striatum are
found in all 36 readings, the RU-selective positive ones in 23 of 36, and the
responses after large change points peak at 5.0 and 10.0 s as printed. The maps
of RU and of reward are partial, as DMFC and the insula on one or both sides are
missing, and so is the RU-selective negative claim, which lacks the posterior
cingulate. No one HRF gives every printed result: with AFNI's BLOCK shape,
adopted for most imaging claims, the CPP map lacks the left insula, and its
outcome rests on GAM or the double gamma. The three-way conjunction keeps only
the two parietal regions, and the right insula in 8 of 36 readings. All three
effects are positive near every printed peak without cluster correction, but the
RU and reward clusters in DMFC have 20 voxels each and do not survive it.
Spheres of 6 mm at the printed peaks therefore stand in for the seven common
regions. In them the link with individual differences is not reproduced (r2 =
0.265, p = 0.32, against 0.44; DMFC r = 0.220 against 0.47), which is a result
about the spheres, as the paper's clusters were not tested, and the two DMFC
correlations are compatible at this sample size. Of the two DMFC clusters for
residual learning only the superior one is found, and it shows an effect of CPP
(p = 0.023 uncorrected, 0.14 corrected) where the paper reports none. Two
reproduced outcomes are fragile: `figs5b-ppi-by-region` holds by the count of
regions only, the fourth at p = 0.0498, and
`fig5c-individual-differences-reward`, a claim of absence, holds in the 6 mm
spheres with BLOCK only. Round 1 found that the results on the common regions
should be worded as being about the spheres, that the search for the inferior
DMFC peak was unstable and that the rule for dropping trials went beyond the
claims file; in reply 9 mm spheres, a narrower search and a comparison of the
dropping rules were added. Round 2 found that the text and the notebook came
from different runs. NumPy chose its instructions from the processor, and one
near tie in the fieldmap of participant tq315 then fell either way; the
instruction set is now fixed and the phase taken in 64 bit, a choice made after
both p values were known, and the record shows both. FSL and AFNI cannot be
installed in the locked environment, so their steps were replaced by other
software, never compared with the originals, which remains a possible reason for
the missing weak clusters. The author asked a reader no questions. During
development a wrong image alignment and a reversed fieldmap sign were fixed and
all 32 participants reprocessed before any reported result. The author's final
run took 25 minutes, and the clean runs of the two revisions 41 and 40 minutes.

The events files do not record whether the bucket was collected from the home
position, one of the paper's two rules for an invalid trial, so its first-level
model cannot be repeated exactly (major); by the other rule alone 20
participants have no invalid trial, where the paper has 18. The follow-up
session of 13 participants outside the scanner, with eye tracking in 10, is not
in the dataset and the paper names no other archive, so Figure S3 and the
saccade analysis of Figure S4 cannot be tested (major). The other findings on
the data are minor. Noise levels do not alternate between runs in hu2138 (SD 25,
25, 10, 10) and ll2026 (25, 25, 10, 25), where the paper says they do, though
the labels agree with the spread of the outcomes in every run. Two of 128 runs
have 119 trials in place of 120, bd484 run 1 and bh2044 run 3, with nothing in
the files to explain it. The functional images have 44 slices where the paper
says 42. `task-changepoint_events.json` does not describe onset, duration or
trial_type: the onset is the time of the bag drop, not the start of the trial 3
s before it, the duration is 1.6 s in every row and trial_type holds one value.
The questions put to the paper's authors are which HRF was used and with which
parameters; whether the residual update was multiplied by the sign of the
prediction error, divided by the error or used as it stands; whether
single-trial amplitudes came from one GLM per trial or one with a regressor per
trial; whether the amplitudes in the connectivity analysis of Figure S5 were
z-scored and its terms summed or averaged; which trials were dropped from the
behavioural regression; which other terms the Figure S1B model kept; and how
values were combined over the voxels of a region, which test was used for the
regions of Figure 6A and 6B, and how the inferior and superior DMFC peaks were
told apart.

The author's points on the protocol: it gives two rules for several readings, a
match under any reading or the reading the paper best supports, and the best
outcome was taken and marked as assumed where readings disagree, which favours
"reproduced"; it covers claims that depend on a blocked claim but not on one
that is not reproduced, and the printed peaks were used for the nine claims that
need the common regions; it does not say how to judge a claim of absence on a
region that is not found, and a sphere tested in its place did not decide the
outcome; `not_runnable` could have blocked every imaging claim, as FSL and AFNI
cannot be installed, and the software was replaced and recorded as a deviation;
it does not say how five seeds combine with many readings, and all 36 map
readings were run under the claim's seed and three main ones under the other
four; it asks for a DOI or a commit for outside files, which TemplateFlow
addresses lack, so they were pinned by MD5; several hundred file ids do not fit
in the notebook's header, so the first code cell prints them; and the severity
ratings have no place for a harmless mismatch with the paper such as the slice
count, which was rated minor.
