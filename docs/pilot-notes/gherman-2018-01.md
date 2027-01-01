# gherman-2018, Gherman et al. 2018

Twenty-eight claims reproduced on the dataset, four partially and twelve not
reproduced; none is blocked. The two link claims are counted apart:
`link-dryad-behaviour`, which also uses the authors' Dryad deposit
(`with_inputs`), reproduced, with all 24 deposited subjects matching the
dataset trial by trial over 7377 valid trials, and `link-design` is partial
because subject 1 has no EEG. Twenty-nine outcomes rest on an assumption,
mostly that the decoder trains on every sample of its window, that the peak
window ends at least 100 ms before each subject's mean response time, and that
ratings and amplitudes enter the fMRI model uncentred and without derivatives
(reading cba). Both verification rounds agreed with all 46 outcomes; after the
first the author corrected the decoder, which changed three of them, the second
agreed with the changed ones, and nothing was proposed after it, so there was
no third round. It pins version 1.0.0, the only snapshot. The paper, Gherman et
al., "Human VMPFC encodes early signatures of confidence in perceptual
decisions" (eLife, 2018, doi:10.7554/elife.38293), records EEG and fMRI
together in 24 people who judge the direction of moving dots and rate their
confidence, derives a single-trial confidence signal (y_CONF) from the EEG
before the response, and reports that it peaks 708 ms after the stimulus and
that activity in the ventromedial prefrontal cortex (VMPFC) rises with it over
and above reported confidence. The claims were written from the full text, the
supplementary tables and the authors' plotting script, without the figures; the
deposit holds no decoder, model fit or GLM code. Every claim could be tested,
but those that need the EEG on 23 subjects. The behavioural claims reproduce
(mean response time 994.3 ms, 75.97% correct, confidence with accuracy R
0.297), and y_CONF is graded over Low, Medium and High trials, also out of
sample, and predicts accuracy. Its peak is at 509 ms, and at 433 to 587 ms over
the other readings, outside 708 +/- 70.8; of the 202 ms between this attempt's
peaks and the windows the authors used, 88 come from different Az curves and
114 from the choice of window. The race model fits as reported (R 0.752 for
accuracy, 0.969 for response times), but the correlation of its confidence with
y_CONF (R 0.140 against .48) and the mediation do not reproduce, and with the
authors' own y ten new fits give R from 0.003 to 0.458. No VMPFC or precentral
cluster passes in any of the 12 readings of the fMRI model, and five further
claims on y_CONF maps fail with them. As a variant, the authors' windows with y
shifted so that its lowest value is 0 give a VMPFC cluster of 1736 voxels, 7 mm
from the paper's peak; with y as it is there is none, and with missed trials in
a regressor of their own it is weaker (963 voxels, Z 2.7). The maps of reported
confidence largely match, with 7 of 12 and 5 of 5 peaks in the decision phase
and 23 of 25 and 4 of 5 in the rating phase, but all four outcomes change with
demeaned ratings. `vmpfc-not-in-ratings` is reproduced at its edge (highest Z
2.538 against a threshold of 2.57) and is no evidence of an absence, and
`fig6-ppi` finds three of four regions from a sphere at the printed peak, as
the VMPFC cluster it should start from was not found.
`component-autocorrelation` misses its tolerance by 0.0002, and
`fig2a-topography` passes with three centroparietal sites where about six are
expected by chance. Round 1 found that the averaged-window decoders were not
validly computed, that four ratings-map outcomes depend on the reading and that
the VMPFC effect appears to depend on counting missed trials as lowest
confidence; in reply every fold was refitted, all 12 readings were shown and a
model with missed trials apart was added, and the author found that the EEG
channels are linearly dependent, which had moved some peaks. With that
corrected, `fig2a-topography` went from partial to reproduced,
`component-autocorrelation` from reproduced to not reproduced and
`fig2g-repeat-same-direction` from partial to not reproduced (ANOVA p = 0.063).
Round 2 found sentences the outputs did not support, among them that the failed
fMRI claims share one cause, which were corrected; two more registration seeds,
where the protocol asks for four, then left 13 of 14 map claims unchanged, and
`ratings-positive-rating-phase` was marked seed sensitive. FSL could not be
installed, so registration uses ANTs and FSL's statistics were rewritten. The
first full run failed after 92 minutes on an edited plot title, and the
coupling cell hung until the one-hour limit; the final run of the first session
took 863 s and 1653 s for the two notebooks. In round 2 a full run launched in
the background was lost after about 90 seconds and was repeated in the
foreground.

EEG files are filed under the wrong subjects (critical): both runs named sub-02
repeat those of sub-03, with the same size and the same bytes in all five
places compared, and both runs named sub-01 hold subject 2's recording, which
answers to the stimulus times of sub-02 (z 11.7 and 12.5) and not to those of
sub-01 (z -0.9 in both). Nothing in the files shows the error, and an analysis
that trusts the labels would come out wrong. Subject 1's own EEG is not in the
dataset (major). The other findings on the data are minor. The time of the
confidence prompt on the EEG clock, `tconf`, is the constant 10 in 38 of 48
event files, but can be rebuilt from the fMRI events. The README gives the dot
directions as 1 and 2 where the files hold 0 and 180, and there is no
participants file, no channel table and no unit for the EEG. In four runs
(sub-05 run 2, sub-14 runs 1 and 2, sub-15 run 2) the EEG clock lacks 10 or 20
s against the fMRI clock from one trial on, so one offset per run does not
align the two recordings. The channels of every EEG recording are linearly
dependent, with three empty combinations in 22 subjects and two in one, which
the files do not say and which a decoder without a penalty can turn into false
signal. In the paper, the fMRI results are said to be unchanged with
out-of-sample amplitudes, but in the deposited map of that analysis the
precentral cluster has 108 voxels, below the paper's limit of 162, and the
distance of the EEG window from the mean response time is 271 ms in the Figure
2 legend and 287 ms in the Methods, where the deposited windows give 287. Five
questions are put to the paper's authors: how each subject's EEG window was
chosen, as the stated rule on their own Az curves gives a mean of 598 ms and
the window they used in 10 of 24 subjects; whether a constant was added to
y_CONF before convolution, as the deposited regressors show a positive offset
in all 48 runs, and how missed trials and centring were handled; how many
voxels were kept as the coupling seed and by which correlation; whether the
race model was fitted once per subject, and with what seed; and how trials were
equalised and paired in the analysis of repeated choices. One question went to
a reader in `questions/gherman-2018.yaml`, on the rule for the peak window.

The author's points on the protocol: it does not say what to do when a subject
lacks one data type, and 23 subjects were used and recorded as a deviation; it
covers claims that depend on a blocked claim but not on one that was not
reproduced, and these were tested anyway; the coupling criterion gives no
fallback when the VMPFC cluster is not found, and the sphere that other
criteria name was used; some criteria accept any single matching reading while
the protocol wants all readings to agree; some criteria fix demeaned amplitudes
although the evidence favours uncentred ones, and both were shown; the seed
rules cover random draws only, and `seed_sensitive` does not fit registration
that varies between runs; registration belongs to no claim, so a fixed seed of
1 was used; the protocol treats an authors' deposit as one of the paper's
datasets while the claims file limits its use, and the claims file was
followed; and nothing says how to correct text after the last run, where only
text was changed and this was reported.
