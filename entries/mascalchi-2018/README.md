# Mascalchi et al. (2018) from OpenNeuro ds001378

Tests the findings of [Mascalchi et al. (2018)](https://doi.org/10.1371/journal.pone.0200258) on
[ds001378](https://openneuro.org/datasets/ds001378/versions/00003), which holds T1 and diffusion-weighted images of nine
SCA2 patients and sixteen controls, each examined twice.

| Claim | Outcome |
|---|---|
| Median MD, AD and RD of the brainstem-cerebellum are higher in SCA2 at baseline | Partially reproduced |
| Median FA is lower | Reproduced |
| Median MO is lower | Reproduced |
| Peak locations of MD, AD and RD are higher | Reproduced |
| Peak location of FA is lower | Reproduced |
| Peak height of FA is higher | Reproduced |
| Peak heights of MD, AD, RD and MO are lower | Partially reproduced |
| Peak location of MO does not differ | Reproduced |
| No metric differs in the cerebrum | Reproduced, resting on an assumption |
| The MO histogram is higher at negative values in SCA2 | Reproduced |
| The same pattern holds at follow-up | Reproduced |
| The MD median rises faster in SCA2 | Reproduced |
| No other metric changes at a different rate | Not reproduced |
| Rates do not correlate with clinical data | Blocked, no clinical data in the dataset |
| Standardised response mean of the MD median is 1.2 | Not reproduced |
| That value lies between those of ICARS and IACRS | Blocked, no clinical data in the dataset |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

SynthSeg 1.0 stands in for FreeSurfer 5.3 with manual edits, and the steps the paper ran in FSL and CAMINO are
re-implemented in `sca2dti.py`. The response mean and the cerebrum claim depend on the segmentation: the notebook shows both
with a second, cruder set of masks, under which each would have the other outcome.

Checks made: counts and sexes of the subjects, intervals between examinations, gradient tables against the images, the b-value
through the diffusivity of the ventricles, image checksums, the identity of each subject across sessions by brain volumes, the order
of the two sessions by ventricle size, the tensor fit against dipy, and the registration against a known movement.

The notebook reads 0.6 GB from OpenNeuro and 53 MB of network weights from GitHub, and takes about 45 minutes on four cores.

`earlier_findings.ipynb` was added after the attempt, by the step that compares it with `mascalchi-2018-01`. It checks the
findings of that attempt that this one does not report, and tests no claim.
