# Hemmerling et al. (2023) from OpenNeuro ds004616

Tests the findings of [Hemmerling et al. (2023)](https://doi.org/10.1002/hbm.26458) on
[OPENNEURO:ds004616](https://openneuro.org/datasets/ds004616/versions/1.1.1), version 1.1.1, which holds
spinal cord fMRI of 26 adults during a hand-grasp task, in two sessions each.

| Claim | Outcome |
|---|---|
| `mvc-table-link` | Reproduced |
| `ideal-mvc-regressor-correlation` | Reproduced (assumption) |
| `time-to-target-delay` | Partially reproduced |
| `achieved-mvc` | Reproduced |
| `regressor-cross-correlation-lag` | Partially reproduced (assumption) |
| `mvc-decrease-after-aih` | Blocked: data missing |
| `group-activation-hand-grasp` | Reproduced |
| `no-deactivation` | Not reproduced (assumption) |
| `laterality-index-ideal` | Reproduced (assumption) |
| `laterality-index-mvc` | Reproduced (assumption) |
| `laterality-higher-direct-contrasts` | Reproduced |
| `tsnr-drop-c8` | Partially reproduced (assumption) |
| `ventral-dorsal-index-ideal` | Partially reproduced (assumption) |
| `ventral-dorsal-index-mvc` | Partially reproduced (assumption) |
| `c7-most-active-segment` | Partially reproduced (assumption) |
| `c8-increase-mvc` | Partially reproduced (assumption) |
| `rostrocaudal-peak-c7` | Partially reproduced (assumption) |
| `direct-contrasts-peak-c7` | Partially reproduced (assumption) |
| `active-voxels-gray-and-white` | Reproduced (assumption) |
| `sample-size-increases-activation` | Partially reproduced (assumption) |
| `smoothing-increases-activation` | Reproduced (assumption) |
| `beta-peak-decreases-with-n` | Partially reproduced (assumption, depends on the seed) |
| `second-run-increases-activation` | Partially reproduced (assumption) |
| `mvc-right-detectable-small-n` | Reproduced (assumption) |
| `two-runs-versus-more-subjects` | Not reproduced (assumption) |
| `lateralization-sustained-across-n` | Reproduced |
| `aih-minimal-effect` | Reproduced |
| `unit-mvc-dice` | Not reproduced |
| `unit-mvc-ventral-dorsal-equal` | Not reproduced |

"Assumption" marks an outcome that rests on a method detail the paper leaves open. The claims are stated in
[`claims/hemmerling-2023.yaml`](../../claims/hemmerling-2023.yaml), and the reasons and differences from the
paper's method are in [`attempts/hemmerling-2023-01.yaml`](../../attempts/hemmerling-2023-01.yaml).

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

Checks of the data that passed: 26 participants with the age and sex of the paper; 12 right and 12 left
grasps, 300 volumes and 600 s of physiology in each of the 52 scans; force traces on the clock of the events, with the right hand
labels; one participant without a belt signal; cord masks that lie on the cord and are the same in all versions;
pulse rates that are similar in the two sessions of each participant (median difference 3 per minute, largest 17).

The outcomes on the spinal segments depend on the height at which the slices are placed in the template. Here it is
taken from the discs of the T2 images, which fit. The paper's slices probably lay 4 to 5 mm higher. With slices 4 mm higher
four of the partial results (`c7-most-active-segment`, `direct-contrasts-peak-c7`, `c8-increase-mvc` and
`sample-size-increases-activation`) would be reproduced, so they may understate the agreement with the paper. The section
"Sensitivity of the maps" of the notebook shows how.

- `reproduce_hemmerling_2023.ipynb`: the analysis, 45 to 57 minutes on four processors.
- `cordfmri.py`: reading the files, the MVC table, regressors, motion correction and the subject model.
- `sct_t2.py`: cord and discs of the T2 images with the Spinal Cord Toolbox.
- `template.py`: the PAM50 template, the height of each slice, the mapping and the regions.
- `inference.py`: threshold-free cluster enhancement with sign flips, as in FSL's randomise.
- `pipeline.py`: runs these over all participants.
- `paper_figures.py`: reads the curves of Figures S3 and S4 from the paper's supplement.
