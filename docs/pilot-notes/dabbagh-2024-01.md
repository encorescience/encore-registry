# dabbagh-2024, Dabbagh et al. 2024

Twenty-one claims reproduced on the dataset, 13 partially and two not
reproduced, and two blocked (`other`). Three outcomes rest on an assumption:
`fig3-average-response` (also marked seed sensitive) and
`combined-runs-overlap` on how outlier volumes are defined, and
`mppca-raises-tsnr` on the series being detrended before smoothness is
estimated. The first verification round agreed with 37 of the 38 outcomes and
gave `fig3-day1-more-caudal` as not reproduced where the record had it blocked;
the author kept the block, and the second round accepted it and agreed with all
38. Two outcomes changed between the rounds, and nothing was proposed after the
second, so there was no third round. It pins version 1.3.1. The paper,
"Reliability of task-based fMRI in the dorsal horn of the human spinal cord"
(Imaging Neuroscience, doi:10.1162/imag_a_00273), gives 40 volunteers heat
stimuli on the left forearm on two consecutive days and reports a BOLD response
in the left dorsal horn of segment C6 whose amplitude is poorly reliable across
days and whose active voxels do not overlap, while ratings, skin conductance
and heart period responses have good-to-excellent reliability. The claims were
written from the full text, the supplement and the authors' code, without the
main figures. Every claim could be tested except the two that compare the
places of the active voxels of the two days, as Day 1 has no significant voxel
here (largest t 2.81, where the paper has 3.58 and 2 voxels). The paper's
MATLAB, FSL and SCT steps were written again in Python, with an automatic search
for the vertebral levels and a registration of its own, and no step was compared
with the original tools, which cannot be installed in the entry's environment.
The across-day average response reproduces (t 4.50, 63 voxels, against 4.51 and
61) but is fragile: one of five seeds gives 68 voxels, just outside tolerance,
and it would be partial with outliers at the 2 SD of the paper's code (82
voxels), with the C6 slices of the claims file (71) or without participant
sub-37 (91), in whom hardly any cord was found in two slices of C6 on Day 2.
Without sub-37 the two blocked claims would count as reproduced, on a single Day
1 voxel. Reliability in the left dorsal horn is poor in all six measures (-0.041
to 0.214), and ratings, skin conductance and heart period give 0.668, 0.775 and
0.658. `fig4-c6-c5-left-dorsal` is not reproduced, as the right dorsal quadrant
of C6 holds more active voxels than the left (53.1% against 43.7%, where the
paper has 38.4% and 61.3%) under all five seeds and all four variants, though
with 5000 permutations the left leads in one of five seeds.
`supp-table4-normalization-none` is not reproduced either (r = 0.461 and 0.336,
against -0.25 and -0.14), but its Dice coefficient measures the steadiness of
the attempt's own segmentation more than the alignment, and a second measure
without segmentation gives no significant correlation, as in the paper. With
four runs per day the response is stronger and the days share 80 voxels, below
the tolerance around 94, and the BOLD reliability stays poor, while that of the
pupil rises from 0.340 to 0.592. Round 1 found that the variant with outliers at
2 SD was run for too few claims, that counts at p < 0.001 were unstable with
5000 permutations, that the vertebral levels were not validated and that leaving
the built-in zeros out of the outlier threshold was the author's own choice; in
reply the zeros were kept, as in the paper's code, which took
`fig3-average-response` from partially reproduced to reproduced (99 to 63
voxels) and `combined-runs-overlap` from reproduced to partially reproduced (86
to 80), the counts were taken from a million permutations, and the levels were
checked. Reading the disc on which the scans were centred as C4/C5 in place of
C5/C6 would change 12 outcomes, but the agreement between days and the cord's
cross-section speak against it. Round 2 found sentences the outputs did not
fully support and plots that were hard to read, which were corrected, and asked
for a result without sub-37, which was added. Two questions went to a reader in
`questions/dabbagh-2024.yaml`, on the outlier limit and on the C6 slices. The
first full run took 18 minutes for the Reliability Run notebook and 44 for the
Combined Runs, and ended four minutes past the time to stop analysing; to fit
the time limit, denoising covers only voxels within 11 mm of the cord's centre.
A preview of the Combined Runs ran out of memory and hung until its one-hour
limit, and the memory use was then cut.

Stimulus onsets in `events.tsv` are wrong in two runs (critical): in sub-03
ses-01 te35 all are 6.8 s late, and in sub-08 ses-01 te50 they follow the order
of sub-06 ses-02 and differ by up to 3.8 s from the markers in the physiology
and pupil files. In sub-11 ses-01 te40ReliabilityRun the fault is in
`physio.tsv`, which has an extra stimulus marker after trial 12. One physiology
recording is stored under two runs of sub-18 ses-02 (critical); its heartbeats
explain 24.4% of EPI variance in the Reliability Run and 10.2% in te50, where
unrelated ones reach about 10%, so it belongs to the first and the recording of
te50 is missing. The physiology file of sub-13 ses-02 te30 fits none of that
participant's runs with a TR of 1800 ms (critical, raised from major in round
2), and where it belongs could not be found. `onset_scr` does not give the
stimulus times in all runs of sub-13 ses-01 and sub-15 ses-02, where the 20
values fall within about 20 s, and is wrong from trial 13 on in sub-11 ses-01
te40ReliabilityRun (major, lowered from critical in round 2). Five pupil files
of sub-18 and sub-22 in ses-01 follow another stimulus order than `events.tsv`
and `physio.tsv` (major), and which is right is not settled for sub-18's te55
run. Recordings are missing (major): all peripheral files of three runs, the
pupil files of sub-16 ses-01 te40ReliabilityRun and of sub-22 ses-02, the
stimulus markers of two runs of sub-11 and the ratings of sub-03 and sub-31. The
other findings on the data are minor. 17 participants have five runs with a TR
of 1800 ms on one day and three on the other, where the paper reports four on
each, and `physio.json` describes columns that `physio.tsv` does not have. Where
files disagree on stimulus times, the times most files support were used. The
T2w images of version 1.3.1 were uploaded again with the face masked, and those
of 1.3.0 are no longer served, so the two were not compared. In the paper's
code, the C6 masks (slices 819 to 849) do not have the sizes the Methods print,
which slices 819 to 848 give, and outliers are set at 2 SD where the Methods say
3 SD; 2 SD marks 1.92% of the volumes of a run and 3 SD 0.20%, where the Methods
print 2%. In the paper, the Dice coefficient of 0.80 for the Combined Runs
cannot follow from the printed voxel counts, which give 0.50, and the tSNR test
is printed as F(1,38) without a name, where 40 participants give 39 degrees of
freedom. The questions put to the paper's authors are which C6 slices were used,
which outlier limit gave the published maps and whether the zeros entered it,
which `3dFWHMx` options were used, whether the manual labels or warping fields
can be shared, which map gave the Dice of 0.80, and which test F(1,38) is and
whether a participant was left out.

The author's points on the protocol: no `blocked_by` value fits a claim that its
own criterion cannot decide, and `other` was used; the C6 slices of the claims
file do not give the mask sizes it offers as a check, and both were run; the
protocol blocks claims that depend on a blocked one but does not cover those
that depend on a partial one, and each was tested on its own criterion; any change to a
notebook's text forces a full rerun, so the results were previewed and the
conclusions written before the final run; it says to trust the data but not what
to do when two files disagree, and the majority was used, with the stored
version shown for most affected peripheral claims but not run for the Combined
Runs and Supplementary Table 3 claims; the C6 left and right dorsal counts are
close, and another claim's seed reversed them in the first version, which the
notes say; and the check for duplicates used file checksums and comparisons of
the peripheral signals, without comparing EPI runs for near-duplicates.
