# Dabbagh et al. (2024) on OpenNeuro ds004926

Tests the claims in `claims/dabbagh-2024.yaml` on snapshot 1.3.1 of ds004926: raw spinal cord EPI and T2w
images, and peripheral recordings, of 40 people on two days.

* `reproduce_reliability_run.ipynb`: the Reliability Run, all claims but three, and the problems found in the dataset.
* `reproduce_combined_runs.ipynb`: the three claims on all runs of a day together.
* `spinal_data.py`: reading the snapshot, peripheral measures, ICC.
* `spinal_bold.py`: the BOLD pipeline in Python, from MP-PCA to the group test.
* `spinal_report.py`: masks by segment, seeds, tables and plots.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

## How it differs from the paper

The paper used MATLAB, FSL 6.0.3 and the Spinal Cord Toolbox 5.5, which cannot be installed in a locked Python
environment. Each step is written again with the parameters of the Methods and the paper's code. The cord is
segmented with the toolbox's own networks. Two steps are substitutes: the vertebral levels, found by a search for
the discs along the spine, and the registration to the PAM50 template, which matches the centre, rotation and
outline of the cord at each level. The C6 mask is PAM50 slices 819 to 848, which gives the mask sizes the paper
prints; the slices of the paper's code (819 to 849) are shown beside it.

## Checks made on the data

* The heartbeats of every physiology file were compared with the EPI of its run. They explain the EPI far better as
  stored than shifted in time in all 80 Reliability Runs, which puts both on one clock. Two files of other runs
  fail this check, and are findings.
* Stimulus times were compared between events.tsv, the physiology files and the pupil files.
* Counts, durations, sampling rates, repetition time and ranges match the description, except where a finding says so.
* The same skin patch is given for both days in all 40 participants.
* Recordings stored twice were looked for by file checksum. One pair was found among the runs, and is a finding.
* The snapshot is the newest one published, so no later version could be checked for fixes.
