# Dabbagh et al. (2024) on OpenNeuro ds004926

Tests the claims in `claims/dabbagh-2024.yaml` on snapshot 1.3.1 of ds004926: raw spinal cord EPI and T2w
images, and peripheral recordings, of 40 people on two days.

* `reproduce_reliability_run.ipynb`: the Reliability Run, all claims but three, and the problems found in the dataset.
* `reproduce_combined_runs.ipynb`: the three claims on all runs of a day together.
* `spinal_data.py`: reading the snapshot, peripheral measures, ICC.
* `spinal_bold.py`: the BOLD pipeline in Python, from MP-PCA to the group test.
* `spinal_report.py`: masks by segment, seeds, tables and plots.
* `spinal_claims.py`: the criteria of the BOLD claims, applied to the main analysis and to four other readings.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

## How it differs from the paper

The paper used MATLAB, FSL 6.0.3 and the Spinal Cord Toolbox 5.5, which cannot be installed in a locked Python
environment. Each step is written again with the parameters of the Methods and the paper's code. The cord is
segmented with the toolbox's own networks. Two steps are substitutes: the vertebral levels, found by a search for
the discs along the spine, and the registration to the PAM50 template, which matches the centre, rotation and
outline of the cord at each level. The C6 mask is PAM50 slices 819 to 848, which gives the mask sizes the paper
prints to within one voxel.

Every BOLD claim is judged under the main reading and under four variants: the C6 slices of the paper's code
(819 to 849), outlier volumes at the 2 SD of the code in place of the 3 SD of the Methods, outlier volumes without
the zeros that the motion metrics hold by construction, and the 4th spinal disc read as C4/C5 in place of C5/C6.
The main reading decides. Each notebook ends with a table of the outcomes under all five. The table also shows a check
without sub-37, in whom hardly any cord was found in two slices of C6 on Day 2.

The outcome that depends most on these choices is that of the average response in Figure 3. It is reproduced with the
3 SD of the Methods. The paper's printed rate of outlier volumes is closer to that of 2 SD, with which the response would
be partially reproduced.

## Checks made on the data

* The heartbeats of every physiology file were compared with the EPI of its run. They explain the EPI far better as
  stored than shifted in time in all 80 Reliability Runs, which puts both on one clock. Two files of other runs
  fail this check, and are findings.
* Stimulus times were compared between events.tsv, the physiology files and the pupil files.
* Counts, durations, sampling rates, repetition time and ranges match the description, except where a finding says so.
* The same skin patch is given for both days in all 40 participants.
* Files with the same contents were looked for among all EPI, T2w, physiology, skin conductance and pupil files, by the
  checksums the archive keeps (cell `finding-physio-duplicate`). One pair of recordings was found among the runs, and is a
  finding. A physiology file of sub-28 that belongs to no run is a copy of another of its files. Two small files of pupil markers of sub-28 ses-01 are also
  the same, which the same order of stimuli in both runs can explain.
* The vertebral levels were checked by the agreement of the two days and by the cord's cross-section, and the left
  and right of the EPI by the axes in the file headers.
* The snapshot is the newest one published, so no later version could be checked for fixes. Its T2w images replace
  those of 1.3.0, which the archive no longer serves, and have the face masked.
