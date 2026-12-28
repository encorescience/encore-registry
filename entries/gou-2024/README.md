# Gou, Matulis & Clark (2024) from dandiset 001205

Tests the findings of [Gou et al. (2024)](https://doi.org/10.1016/j.cub.2024.10.053) on
[DANDI:001205](https://dandiarchive.org/dandiset/001205/0.250602.0251), version 0.250602.0251, which
holds 282 two-photon image series of the fly optic lobe, one per subject.

| Claim | Outcome |
|---|---|
| A simple LN model gives filters that do not change with sparsity (simulation) | Reproduced, resting on an assumption |
| An LNL model reproduces the filter shape change, the baseline rise and the impulse responses (simulation) | Reproduced, resting on an assumption (the model's time unit is the millisecond) |
| Sparsity varies across natural scenes (outside database) | Blocked: the database host served neither the record nor its files to the notebook's requests (HTTP 403, a bot check page or a timeout, depending on the run), and the paper does not list its 44 images |
| The 39 claims on the recordings and the stimulus | Blocked: data missing |

The files hold one motion-corrected image series each, with the fly's genotype, cell type and
indicator. They hold no stimulus, no stimulus, epoch or laser times, no regions of interest and no
dF/F traces, so no finding on the recordings can be tested. The two model claims use no data from
the dandiset.

Checks made on the data: file, subject and frame counts; genotypes, cell types and indicators
against the paper's genotype table; species, sex, age and excitation wavelength; the unit and the
values of the image series; the two sampling rates in each file against the period of the flash
probe; the contents of every data group; duplicate recordings (session start times and a hash of one
central chunk per file). The image series is labelled dF/F but holds raw fluorescence, and its rate
(3 Hz) disagrees with the imaging plane's (13 Hz), which the data support.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/gou-2024-02.yaml`](../../attempts/gou-2024-02.yaml).

- `reproduce_gou_2024.ipynb`: the survey of the files and the two model claims. It took 4.9 minutes in
  its last run, 29 s of it reading the files' metadata.
- `earlier_findings.ipynb`: the check, on this version, of the two findings of the earlier attempt
  (`attempts/gou-2024-01.yaml`) that this attempt did not report, written when the two were
  reconciled.
- `sparsity.py`: listing and streaming the dandiset's files, and the paper's LN and LNL models with
  the filter, impulse response and shape index measures.
