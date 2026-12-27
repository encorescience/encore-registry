# Cano-Astorga, DeFelipe & Alonso-Nanclares (2021) from EBRAINS 5F04-N97

Tests the findings of [Cano-Astorga et al. (2021)](https://doi.org/10.1093/cercor/bhab120) that can be
tested on [EBRAINS 10.25493/5F04-N97](https://doi.org/10.25493/5F04-N97). The dataset holds EspINA
segmentations of 10 of the paper's 22 FIB/SEM stacks, from 5 of its 8 cases.

| Claim | Outcome |
|---|---|
| Mean density of about 0.60 synapses per cubic micrometre | Reproduced (0.51) |
| Density of each case | Not reproduced |
| Synapses counted in each case | Not reproduced |
| AS:SS ratio of 93:7 in autopsy and biopsy | Partially reproduced |
| Share of AS in each case | Partially reproduced |
| Synapses are placed at random in 21 of 22 stacks | Not reproduced |
| Distance to the nearest neighbour in each case | Partially reproduced |
| AS are larger than SS (means, case means, distributions) | Partially reproduced (three claims) |
| AS have the same size in autopsy and biopsy | Partially reproduced |
| Whole sample, and case values compared between autopsy and biopsy (three claims) | Blocked: data missing |
| Disector and size-frequency methods in case H47 (three claims) | Blocked: data missing |
| Synaptic shape (seven claims) | Blocked: data missing |
| Postsynaptic targets (eight claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Some of the files are not the finished segmentations behind the paper. Case AB1 has fewer segmented synapses than
the paper counted, and one of its stacks is segmented in half of its depth and sparse there. The two files of H38 still
hold the annotators' review notes. For the other three cases this is not shown. Symmetric synapses are few or absent in
most stacks. The random placement claim fails under a rule that also rejects 67 to 96% of
simulated random synapses, so that outcome says little about the paper. The tests that use symmetric
synapses rest on few of them, in autopsy mostly from case AB2. The size distributions of AS and SS
would be reproduced, not partially, if the other three faces of the counting frame exclude.

Checks made: the tables agree with the voxels in every row; the voxel size and the numbers of sections
agree with the paper; no row is copied from one stack to another; the area measure returns the area of flat disks and rings to within 2%, and is up to 15%
too small on strongly curved caps; the uncertain position of the image changes a stack's count by
at most 6 within its bounds, and moving the one stack whose bounds cross by up to
500 nm leaves the count and density of its case outside the paper's tolerance.

- `reproduce_cano_astorga_2021.ipynb`: the analysis. It takes about four minutes.
- `fibsem_synapses.py`: loading of the tables and `.seg` archives, the image position in registered
  stacks, the counting frame, the synaptic apposition surface and the spatial functions.

The attempt record, with the reasons and the assumptions, is
[`attempts/cano-astorga-2021-01.yaml`](../../attempts/cano-astorga-2021-01.yaml).
