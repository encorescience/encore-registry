# A geometric shape regularity effect in the human brain, from ds006010 and ds006012

Tests the findings of [the eLife paper](https://doi.org/10.7554/elife.106464) on its two datasets,
[ds006010](https://openneuro.org/datasets/ds006010/versions/1.0.1) (fMRI, 22 children and 20 adults)
and [ds006012](https://openneuro.org/datasets/ds006012/versions/1.0.1) (MEG, 20 adults), both at
version 1.0.1. Behavioral tables and model matrices come from the authors' code repository.

| Claims | Outcome |
|---|---|
| Online similarity judgments follow geometric features more than CNNs (8 claims) | Reproduced |
| Intruder task in the scanner and after MEG: behavior (7 claims, with the link to the dataset) | Reproduced |
| Shapes reduce ventral activation, and raise it in the children's anterior IPS | Reproduced |
| Adults: only two clusters for shapes, right anterior IPS and posterior ITG | Partially reproduced |
| Number, word, face, tool and house regions (9 claims) | 3 reproduced, 4 partially, 2 not |
| Less regular shapes activate a wide network in adults | Reproduced |
| Regularity effects in children's brains (2 claims) | Not reproduced |
| Geometric model explains dorsal and prefrontal patterns in adults | Reproduced |
| CNN, overlap, cluster table, skeleton models in fMRI (4 claims) | Not reproduced under the main reading |
| MEG: oddball decoding, its relation to regularity, the later geometric model | Reproduced |
| MEG: CNN timing, unnamed shapes, skeleton, DINOv2, evoked responses (6 claims) | Partially reproduced |
| MEG: latency of decoding, one decoder per shape | Not reproduced |
| MEG sources (2 claims), ViT and ConvNeXT, localizer images | Blocked |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The preprocessing is this entry's own, in place of fMRIPrep and of the authors' MEG pipeline. Several
outcomes depend on choices the paper leaves open, such as the confounds of the fMRI model; the
notebooks show each reading. The outcome of every claim, with the reasons and the differences from
the paper's method, is in [`attempts/sable-meyer-2026-01.yaml`](../../attempts/sable-meyer-2026-01.yaml).

- `01_behavior_and_data.ipynb`: behavior, and a check of the files of both datasets (2 minutes).
- `02_fmri.ipynb`: localizer, intruder task and searchlight analyses (about 50 minutes).
- `03_meg.ipynb`: decoding, sensor similarity and evoked responses (about 40 minutes).
- `geombehav.py`, `geomfmri.py`, `geomgroup.py`, `geommeg.py`, `geomstats.py`: loading from the
  archive, preprocessing, single-participant models, group tests and statistics.
