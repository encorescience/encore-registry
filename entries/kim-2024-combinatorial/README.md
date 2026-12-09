# Kim, Daie & Li (2024) from dandiset 001188

Tests the findings of [Kim et al. (2024)](https://doi.org/10.1038/s41586-024-08193-3) on
[DANDI:001188](https://dandiarchive.org/dandiset/001188/0.240912.1925), at version 0.240912.1925,
the version the paper cites. The dandiset holds the longitudinal two-photon imaging of anterior
lateral motor cortex in 14 GP4.3 mice: 233 sessions from 76 fields of view, each with Suite2p
fluorescence and neuropil, ROI masks, mean images and a trial table.

| Claim | Outcome |
|---|---|
| 14 mice and 78 fields of view in the neuronal analyses | Partially reproduced (14 mice, 76 fields of view) |
| Home-cage learning speed, photoinhibition and orofacial movements (five claims) | Blocked: data missing |
| Performance similar in task contexts 1 and 2 | Blocked: metadata insufficient |
| Neurons matched across sessions and contexts, and the 26 imaging claims that use them | Blocked: metadata insufficient |
| Network models (two claims) | Blocked: methods underspecified |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

No file says which task context or experiment a session belongs to, and the dandiset holds no
co-registration of neurons across sessions, so none of the paper's analyses across sessions can be
repeated. In the cited version the trial outcome columns are also empty, and the fluorescence
matrices are stored transposed and reshaped; later versions fix both (0.251010.2006 and
0.260213.1642). The attempt record, with the reasons and the findings, is
[`attempts/kim-2024-combinatorial-01.yaml`](../../attempts/kim-2024-combinatorial-01.yaml).

Checks made in the notebook: counts of mice, fields of view, sessions, trials and ROIs; genotype,
stimulus field and contents of every file; the imaging rate and the layout of `frames per trial`
against the fluorescence length; sample and go-cue timing; that fluorescence and trial table share
a clock (lick direction decoded in time bins around sample onset, with shifted labels as control,
in four sessions of version 0.260213.1642, the only version with trial outcomes); and whether
sessions with the same FOV label image the same field (mean-image correlation).

- `reproduce_kim_2024_combinatorial.ipynb`: the analysis. It takes about 26 minutes, nearly all of
  it streaming metadata and arrays from the archive.
- `alm.py`: listing and opening the files, a survey of each file's metadata, cutting trials from
  the concatenated frames, undoing the fluorescence layout of the early versions, and the paper's
  coding-direction decoder. Other notebooks on this dandiset can import it.
