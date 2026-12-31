# Mascalchi et al. (2018) from OpenNeuro ds001378

Tests the findings of [Mascalchi et al. (2018)](https://doi.org/10.1371/journal.pone.0200258) on
[OPENNEURO:ds001378](https://openneuro.org/datasets/ds001378), snapshot 00003. It holds the T1 and
diffusion-weighted images of 9 patients with SCA2 and 16 controls, each examined twice.

| Claim | Outcome |
|---|---|
| Baseline medians of MD, AD and RD are higher in SCA2 (brainstem-cerebellum) | Partially reproduced |
| Baseline median of FA is lower in SCA2 | Reproduced |
| Baseline median of MO is lower in SCA2 | Reproduced |
| Baseline peak locations of MD, AD and RD are higher in SCA2 | Reproduced, on an assumption |
| Baseline peak location of FA is lower in SCA2 | Reproduced |
| Baseline peak height of FA is higher in SCA2 | Reproduced |
| Baseline peak heights of MD, AD, RD and MO are lower in SCA2 | Partially reproduced |
| Baseline peak location of MO does not differ | Reproduced |
| No baseline difference in the cerebrum | Reproduced |
| The MO histogram is higher at negative values in SCA2 | Reproduced |
| The same pattern is present at follow-up | Reproduced |
| The MD median rises faster in SCA2 | Partially reproduced, on an assumption, not robust |
| No other rate of change differs | Not reproduced, on an assumption |
| The SRM of the MD median is 1.2 | Reproduced, on an assumption, weak evidence |
| Rates of change do not correlate with clinical data | Blocked: data missing |
| The SRM of MD lies between those of ICARS and IACRS | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper segmented the T1 images with FreeSurfer 5.3 and edited brainstem and cerebellum by hand. That
cannot be repeated here, so the regions come from SynthSeg 2.0 robust, the network FreeSurfer ships, with no
editing. These regions hold cerebrospinal fluid that the paper's edits may have removed, and they decide the results on change over time. With
voxels that look like CSF left out, the MD rate no longer differs after correction in two of the three cuts tried, and the
extra differences in the rates of AD and RD mostly go. Those extra differences are not evidence against the paper.

Two outcomes, the peak locations and the SRM, depend on whether voxels with no diffusion value count as zeros. They are left
out here, as Figure 3b of the paper suggests. That choice was made after the results were seen, and the notebook gives every outcome
under both readings.

The processing amplifies rounding differences between processors, so the linear algebra kernel is fixed, and
the patients are processed a second time with another kernel to show the spread. It can move the MD rate and the SRM across the edge of their tolerances.

Checks made on the data: group sizes, ages and sex against the paper; grid, voxel size and number of
directions of every image; copies among the images; volumes of the same subject at the two visits; whether the
signal in CSF and tissue is comparable between visits; and how much of each region lies inside the diffusion image.

- `reproduce_mascalchi_2018.ipynb`: the analysis. It takes 35 to 55 minutes on 4 CPUs, depending on the processor, and 10 GB of memory. Most of it is
  the diffusion processing and the segmentation.
- `sca2.py`: reading the files, the diffusion processing, the segmentation, and the histogram metrics and tests.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/mascalchi-2018-01.yaml`](../../attempts/mascalchi-2018-01.yaml).
