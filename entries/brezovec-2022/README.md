# Brezovec et al., whole-brain maps of walking velocity, on DANDI:000727

This entry tests 54 claims of [Brezovec et al.](https://doi.org/10.1016/j.cub.2023.12.063) (Current Biology) on version 0.240106.0043 of [DANDI:000727](https://dandiarchive.org/dandiset/000727/0.240106.0043), which holds calcium imaging of the whole brain and ball tracking of nine walking flies.

- `reproduce_brezovec_2022.ipynb`: the analysis, one section per claim or group of claims.
- `flywalk.py`: streams the registered movies once (about 80 GB) and keeps voxel sums, supervoxels, filters and projections.
- `atlas.py`: the neuropil atlas and the hemibrain connectome, brought to the common space.
- `nblast.py`: NBLAST scores between hemibrain skeletons.

Checks made on the data: the counts, rates and ranges of every series used, whether two flies share a recording, whether imaging and behavior share a clock in each half of each recording, the z-scoring of the registered movie, and the imaging plane of each registered voxel, recovered from the activity.

Problems found: no slice times and no map from the registered movie to the raw one, no voxel size for the registered movie, wrong units on the FicTrac series, no atlas or mean brain in the files, and neither the direction of a turn nor the side of the brain documented (the registered movie is a mirror image of the raw stack). Outcomes that depend on the side of the brain use the paper's pairing of turn and side, and the notebook shows the other one.

The notebook needs about 30 minutes, 4 CPUs and 13 GB of memory, and a fast connection.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.
