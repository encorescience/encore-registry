# Tso, Rutherford, Fang, Angstadt & Taylor (2018) from OpenNeuro ds001339

Tests the findings of [Tso et al. (2018)](https://doi.org/10.1371/journal.pone.0196503) on
[OpenNeuro ds001339](https://openneuro.org/datasets/ds001339/versions/00003), snapshot 00003, which holds fMRI
of people judging social and non-social pictures.

| Claim | Outcome |
|---|---|
| Ratings of social and non-social pictures do not differ | Blocked: data missing |
| Appraisal times do not differ | Blocked: data missing |
| NeuroSynth map of "social" has 135 clusters, 11 large | Reproduced |
| Peaks, sizes and centres of the 11 clusters (Table 1) | Reproduced, on an assumption |
| Nine regions more active for social pictures (Table 2) | Partially reproduced, on an assumption |
| Sizes and peaks of those clusters | Not reproduced |
| Overlap of the two maps (Figure 2) | Partially reproduced, on an assumption |
| Social above non-social in all 11 ROIs | Reproduced |
| Bayes factor above 3 in nine ROIs | Partially reproduced |
| No credible effect in right IFG and left temporal pole | Partially reproduced, on an assumption |
| Values of the 11 Bayes factors | Not reproduced |
| The TPJ is in neither map | Blocked: methods underspecified |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Anyone using this dataset should know that the images of sub-04 are copies of sub-14's, and that left
and right are reversed in the headers of the functional images, compared with the T1 images. That the T1 headers
are the right ones is an inference. In snapshots 00001 and 00002 the events files do not give the condition of a block, and
the sform of nearly all functional files is all zero. Snapshot 00003 repairs both.

Checks made: the design (blocks, pictures, durations) against the paper, the condition codes against S1
Table, the clock of the events against the task response in every run, movement against the paper's limit,
the orientation of the functional images in every participant, the headers of the functional images in all
three snapshots, the fit of every normalized T1 to the template, the coverage of the ROIs, and copies of images between participants.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/tso-2018-01.yaml`](../../attempts/tso-2018-01.yaml).

- `reproduce_tso_2018.ipynb`: the analysis. It takes about eight minutes, most of it preprocessing.
- `prep.py`: slice timing, realignment, coregistration and normalization in numpy and scipy.
- `tso.py`: loading, first and second level models, cluster inference, the NeuroSynth map, ROI values and
  Bayes factors. Other notebooks on this dataset can import both.
