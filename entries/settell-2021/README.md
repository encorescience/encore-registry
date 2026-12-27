# Settell et al. (2021), ultrasound of the pig vagus nerve, from SPARC:252

Tests the findings of [Settell et al. (2021)](https://doi.org/10.3389/fnins.2021.676680) that can be
tested on [SPARC:252](https://sparc.science/datasets/252), version 1
([doi:10.26275/i6uj-vhx8](https://doi.org/10.26275/i6uj-vhx8)): ultrasound volumes of three live and
three cadaver pigs, the scanner's videos of the cadavers and four histology slides.

| Claim | Outcome |
|---|---|
| Two groupings of fascicles in ultrasound and in the paired slide (Figure 1) | Reproduced |
| Two groupings visible along the cervical nerve in all six subjects | Partially reproduced (3 of 6) |
| Sensory grouping traced from the nodose ganglion to the cuff | Partially reproduced (2 of 3 cadavers, 1 of 3 live in part) |
| 3-D reconstruction shows the ganglion, its branch and the trunks (Figure 1I, 1J) | Partially reproduced (sympathetic trunk followed only to the ganglion) |
| Nodose ganglion is a large round dark region (Figure 2) | Reproduced |
| That region holds the pseudo-unipolar cells in the slide (Figure 2) | Reproduced |
| Resolution does not depend on live or post-mortem state | Partially reproduced |
| Superior laryngeal nerve and its fascicles visible (Figure 4A) | Reproduced, on an assumption about the medial side |
| Best contact location 6:45, 5:00 and 10:15 (Table 1) | Reproduced, on an assumption about the rule |
| Undissected tissue at 10:15 and not at 7:00 in subject 3 (Figure 7) | Reproduced |
| Ultrasound groupings confirmed by the slides in three cadavers | Partially reproduced (2 of 3) |
| Distances from the laryngeal branch to the cuff wire | Blocked: metadata insufficient |
| Same animal live and post-mortem (Figure 3), recurrent laryngeal nerve (Figure 4B), fewer fascicles in the branches | Blocked: data missing |
| Volunteers' placements (seven claims, Table 1 and Figures 5 to 7) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

The paper judged its images by eye, and so does this attempt: the images are shown, and an AI agent
that had seen the paper's figures judged them. Numbers beside them do not decide an outcome, except
for the best contact location.

Checks made on the data: file sizes against the volume headers, the grey range and the channels of each
volume, the wire artifact near the cuff planes, the side of the laryngeal branch in each scan, the scale bars of the slides, the video frames against the volume planes, the subject numbers
and dates in the sheets against the files, and the handedness of the slides. What they found is in the
attempt record, [`attempts/settell-2021-01.yaml`](../../attempts/settell-2021-01.yaml).

- `reproduce_settell_2021.ipynb`: the analysis. It takes five to eight minutes, most of it streaming.
- `vagotopy.py`: reads the v3draw volumes, videos and slides by range from the archive, turns the slides
  to the paper's orientation, traces a patch from plane to plane, and segments the fascicles. Its
  docstring says where each parameter comes from. Other notebooks on this dataset can import it.
