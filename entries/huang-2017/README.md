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
| Other subjects' models predict worse than the own model | Reproduced (pairs in MNI coordinates, not in voxel coordinates) |
| Figure 3: linearity, frequency, stability (three claims) | Blocked: data missing |
| Truncated FOV, CSF, three-layer skull, DTI (four claims) | Blocked: data missing (a truncated-FOV variant on 9 montages is shown) |
| Claims on individually optimized conductivities (14 claims) | Blocked: too large |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper's head models were finite element meshes solved in Abaqus. This entry solves the same
problem with a finite-volume scheme on the data set's 1 mm segmentations, with the paper's
literature conductivities. The per-subject conductivity search (300 evaluations per montage in
the paper; more than 30 hours with this model at 1 mm, about 3 hours at 2 mm) does not fit the run time,
so the claims that need it are blocked. The claims are judged on the current release of the
voltages, which holds the values after the paper's published correction (voltages and fields
multiplied by 2) and whose field SDs match the paper's; the earlier release, with half the
voltages, is shown as a variant.

The two reproduced claims that depend on how electrodes are paired rest on opposite readings: the
depth and cortical field SDs match only with pairs chosen in voxel coordinates, and the own model
beats other subjects' models significantly only with pairs chosen in MNI coordinates. Each meets
its criterion under one reading, but no single reading reproduces both.

Checks made in the notebook: counts per subject against the paper, the two releases against each
other (the current one holds exactly twice the earlier voltages), duplicate tables, segmentation
labels against the descriptor, pad positions, where the electrodes fall in the segmentation,
the voxel coordinate units, the depth electrode naming against the contact spacing, the solver
tolerance, the original MRI field of view, and how well a fitted affine places one subject's
electrodes in another's head. Problems found: the sign of the voltages relative to the pads differs between
subjects; the voxel coordinates are indices, not millimetres; the P014 montages are not
described; the earlier release holds half the voltages of the current one, and the descriptor does not
give the factor (the paper's correction does); the voxels pasted from a standard head below each
MRI are not marked; and much of the paper's data is not in the data set.

The record, with the reasons and the differences from the paper's method, is
[`attempts/huang-2017-01.yaml`](../../attempts/huang-2017-01.yaml).

- `reproduce_huang_2017.ipynb`: the analysis, about 20 minutes, most of it the model solves.
- `tes.py`: streaming the tables, segmentations and MRI masks from the bucket, electrode pairs,
  projected fields, the voxel model, the readout at the nearest brain voxel, the field-of-view
  truncation and the affine between voxel and MNI coordinates. Other notebooks on this
  data set can import it.
