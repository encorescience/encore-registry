# Grandjean et al. (2019) from OPENNEURO:ds001541

Tests the findings of [Grandjean et al. (2019)](https://doi.org/10.1038/s41467-018-08256-w) that can be tested
on [OPENNEURO:ds001541](https://openneuro.org/datasets/ds001541/versions/1.1.3), snapshot 1.1.3, which
holds CBV and BOLD fMRI of 16 mice during light stimulation of the dorsal raphe nucleus (DRN). The histology
and electrophysiology are not in it.

| Claim | Outcome |
|---|---|
| Mean frame-wise displacement of 0.021 mm | Not reproduced |
| CBV response about seven times the BOLD response | Partially reproduced |
| BOLD shows the same pattern as CBV | Partially reproduced |
| CBV rises in the DRN and falls in the mPFC, in both protocols | Reproduced |
| Return to baseline and overshoot after the decrease | Reproduced |
| Response in projection areas shrinks from 2.6 to 1.7% over six blocks, not in the DRN | Reproduced |
| Positive response in the DRN, mostly negative elsewhere | Reproduced |
| Voxel-wise map against eYFP controls | Partially reproduced |
| No response without ChR2 | Reproduced |
| No difference between laser powers | Reproduced |
| No correlation with the density of DRN projections | Reproduced |
| Correlation with 5-HT1F expression, 52.6% of the variance | Partially reproduced |
| Correlation with 5-HT2A expression, 21.2% of the variance | Partially reproduced |
| Correlation with 5-HT2C expression, 30.8% of the variance | Partially reproduced |
| No correlation with 5-HT1A or 5-HT1B expression | Reproduced |
| Receptor expression correlates better than projections | Reproduced |
| Restraint weakens the response, voxel-wise | Reproduced |
| Restraint weakens the response in most regions and the DRN | Partially reproduced |
| The weakening lasts over three scans | Partially reproduced |
| No difference after division by the DRN response | Blocked: DRN response to divide by not measurable with the adopted mask, and other masks disagree (read literally, not reproduced) |
| Fluoxetine strengthens the response, voxel-wise | Reproduced, but it depends on the seed: the peri-hippocampal part is one voxel, and none under one of five registrations |
| Fluoxetine strengthens the response in mPFC, Cg, amygdala and striatum | Not reproduced |
| Histology, slice and in vivo electrophysiology (12 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

Checks made on the data: snapshot 1.1.3 against 1.1.2, the version the paper cites, repeated recordings (by their values and by
their motion parameters), the contrast of each scan (by its mean image), the listed light onsets against the signal of every scan, the table of sessions against the files, the
sidecars, the position of the optic fibre against the atlas DRN in every session, and the recovery of a known displacement by the realignment. The attempt record, with the problems found,
the reasons and the differences from the paper's method, is
[`attempts/grandjean-2019-01.yaml`](../../attempts/grandjean-2019-01.yaml).

- `reproduce_grandjean_2019.ipynb`: the analysis. It takes about 40 minutes, most of it five
  registrations and the realignment of the 162 scans.
- `drn_ofmri.py`: reading the files, the template and atlas registration, realignment, the first-level model, and the
  cluster and region tests. Other notebooks on this dataset can import it.
