# Panzeri et al. (2025) from dandiset 001635

Tests the findings of [Panzeri et al. (2025)](https://doi.org/10.1101/2025.11.24.690099) that can
be tested on [DANDI:001635](https://dandiarchive.org/dandiset/001635/0.251111.1144), which holds
the 163 widefield imaging sessions of the 21 mice, with their grasping behaviour, before and after
a photothrombotic stroke. The MRI lesion volumes, the axonal tracing of Figures 5 and 6 and the
pixel-wise imaging are not in it.

| Claim | Outcome |
|---|---|
| Both stroke groups lose reward rate early (Figure 1F) | Reproduced |
| Only Rehab recovers reward rate late (Figure 1F) | Reproduced |
| Rehab grasps more accurately late (Figure 1G) | Reproduced |
| Training increases rotation range (Figure 1H) | Reproduced |
| Hand aperture deficit in both stroke groups (Figure 1H) | Reproduced |
| Finger bend deficit (Figure 1H) | Reproduced |
| Early fine motor changes correlate with reward rate (Figure 1I) | Partially reproduced |
| Late, only rotation correlates (Figure 1I) | Reproduced |
| Support limb unchanged (Figure S1C, D) | Reproduced |
| Ipsilesional M1 responses lower early (Figure 2D) | Reproduced |
| Ipsilesional M1 responses lower late (Figure 2D) | Reproduced |
| Contralesional M1 increase late in Rehab (Figure 2D) | Reproduced |
| Rehab increase in contralesional sensorimotor areas (Figure 2E) | Reproduced |
| Contralesional M1 correlates with reward rate (Figure 2F) | Reproduced |
| Contralesional M1 correlates negatively with finger bend (Figure 2F) | Reproduced |
| Ipsilesional M1 only transiently correlated (Figure S2A, B) | Reproduced |
| Increase holds for matched grasps (Figure S3) | Reproduced |
| Pre-stroke model contributions (Figure 3B) | Reproduced |
| Unique explained variance localized (Figure 3D) | Not reproduced, on ROI traces |
| Full model reproduces the increase (Figure S4) | Reproduced |
| Task-limb prediction lower in ipsilesional M1 (Figure 4A) | Reproduced |
| Task-limb prediction unchanged in contralesional M1 (Figure 4A) | Reproduced |
| Support-limb prediction explains the increase (Figure 4B) | Reproduced |
| Task-variable prediction not significantly increased (Figure 4C) | Not reproduced |
| Support-limb prediction correlates with performance (Figure 4E) | Reproduced |
| Task-limb prediction correlates weakly (Figure 4D) | Partially reproduced |
| Task-variable prediction correlates weakly (Figure 4F) | Reproduced |
| Lesion volume claims (Figures 1D, S1E-F, S2C; three claims) | Blocked: data missing |
| Axonal tracing (Figures 5, 6, S5; 15 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The ridge model is fit to the dataset's 28 ROI traces in place of the 100 SVD components the paper
uses, which the dataset does not hold, so the unique explained variance of Figure 3D is per ROI
trace, and its auditory cue part cannot be tested. Figure 4 is also run with a penalty chosen per
ROI, with all grasps and without the "excluded" task-limb epochs; the fig4c outcome depends on
the penalty choice. The mixed models are fit with statsmodels in place of lme4
and emmeans, each with four optimizers, keeping the converged fit of highest likelihood. The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/panzeri-2025-01.yaml`](../../attempts/panzeri-2025-01.yaml).

Checks made on the data: counts of mice, groups and sessions per phase and day against the paper
(21 mice, 163 sessions, 61 before stroke, 14115 rewarded grasps, 5868 before stroke, of which
5772 have a full -5 to +5 s window), units and
ranges of the dF/F and the features, duplicated recordings (none), and the clocks of the imaging,
the features, the movement epochs and the trial table (the recordings end together, reward
follows the rewarded grasp by 0.1 to 1 s, and the cortical response is locked to the grasp onsets).

- `reproduce_panzeri_2025.ipynb`: the analysis. It takes about 31 minutes, 6 of them streaming
  the files, 2 fitting the ridge models, 12 the reduced models of the unique variance and 8 the
  Figure 4 variants.
- `stroke.py`: loading the files, the session and grasp measures, the mixed models, the ridge model
  and the matched-grasp selection. Other notebooks on this dandiset can import it.
