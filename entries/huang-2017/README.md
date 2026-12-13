# Huang, Liu et al. (2017) from CRCNS tes-1

Tests the findings of [Huang, Liu et al. (2017)](https://doi.org/10.7554/eLife.18834) that can be
tested on [CRCNS tes-1](https://doi.org/10.6080/K0XW4GQ1). The data set holds one fitted voltage
per intracranial electrode at 1 mA, the electrode coordinates, and the MRI and head segmentation
of each subject (one per montage for P014). The raw recordings, per-session values, DTI and the
alternative models are not in it.

| Claim | Outcome |
|---|---|
| 1205 of 1380 electrodes usable, per-subject counts | Reproduced |
| Depth fields as strong as cortical (SD 0.059 and 0.065 V/m) | Reproduced (current release) |
| Literature conductivities give close magnitudes (slopes) | Partially reproduced |
| Other subjects' models predict worse than the own model | Reproduced (two of three pair readings) |
| Figure 3: linearity, frequency, stability (three claims) | Blocked: data missing |
| Truncated FOV, CSF, three-layer skull, DTI (four claims) | Blocked: data missing |
| Claims on individually optimized conductivities (14 claims) | Blocked: too large |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper's head models were finite element meshes solved in Abaqus. This entry solves the same
problem with a finite-volume scheme on the data set's 1 mm segmentations, with the paper's
literature conductivities. The per-subject conductivity search (300 evaluations of a 30 min model
per subject in the paper) did not fit the run time, so the claims that need it are blocked.

Checks made in the notebook: counts per subject against the paper, the two releases against each
other (the current one holds exactly twice the earlier voltages), duplicate tables, segmentation
labels against the descriptor, pad positions, where the electrodes fall in the segmentation,
the voxel coordinate units, the depth electrode naming against the contact spacing, and the
solver tolerance. Problems found: the sign of the voltages relative to the pads differs between
subjects; the voxel coordinates are indices, not millimetres; the P014 montages are not
described; and much of the paper's data is not in the data set.

The record, with the reasons and the differences from the paper's method, is
[`attempts/huang-2017-01.yaml`](../../attempts/huang-2017-01.yaml).

- `reproduce_huang_2017.ipynb`: the analysis, about 15 minutes, most of it the 17 model solves.
- `tes.py`: streaming the tables and segmentations from the bucket, electrode pairs, projected
  fields, the voxel model and the readout at the nearest brain voxel. Other notebooks on this
  data set can import it.
