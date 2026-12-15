# Erb, Armendariz, De Martino, Goebel, Vanduffel & Formisano (2019) from EBRAINS 10.25493/1CC5-0BE

Tests the findings of [Erb et al. (2019)](https://doi.org/10.1093/cercor/bhy243) on the EBRAINS
dataset [10.25493/1CC5-0BE](https://doi.org/10.25493/1CC5-0BE) (v1, the only version), which holds
the functional MRI runs of three macaques (M1 to M3) listening to 168 natural sounds.

| Claims | Outcome |
|---|---|
| Macaque encoding, preferred-feature maps, decoding profiles, and the cross-species comparisons (28 claims) | Blocked: metadata insufficient |
| Myelin map (Fig. S4) | Blocked: data missing |
| Human-only results, on the Santoro et al. 2017 data (5 claims) | Blocked: other (no access to Dryad in this run) |

No claim could be tested. The dataset holds 187 functional runs (53, 77 and 57 per monkey), each
named by the stimulus sequence it used, but no stimulation protocol: nothing says when each sound
was played or which sound it was, so no response to a sound can be estimated. The anatomy the paper
describes is not deposited either. The sounds, and the human protocols and data, are on Dryad
([doi:10.5061/dryad.np4hs](https://doi.org/10.5061/dryad.np4hs)), which this run could not download,
so whether the Dryad protocols fit the macaque runs was not checked. The paper's second EBRAINS
dataset, [10.25493/9BGG-8QU](https://doi.org/10.25493/9BGG-8QU), is controlled access, and what it
holds could not be seen.

The attempt record, with the reasons and the findings about the data, is
[`attempts/erb-2018-01.yaml`](../../attempts/erb-2018-01.yaml).

Checks made in the notebook: the archive's file list against the zips' contents; every run's header
(matrix, voxel size, TR, data type, extensions) and the volume count in its name; runs per monkey,
day and sequence against the paper; recordings deposited twice (CRC-32 and first volumes); one whole
run per monkey read, with its value range, temporal SNR and the centre-of-mass trace of its bright
voxels (consistent with motion left in the data); the echo time in the headers; the Dryad file list
and its downloads; the public metadata of 10.25493/9BGG-8QU. The clock shared by stimuli and volumes could not be checked, as there are no stimulus
events.

- `reproduce_erb_2018.ipynb`: the data check. It takes about two to three minutes, most of it
  streaming headers and three whole runs.
- `monkeyaud.py`: listing and streaming the dataset's zips from the EBRAINS data proxy, parsing the
  run names, and reading headers, first volumes and whole runs in memory.
