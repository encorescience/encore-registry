# Fajardo-Valdez et al. (2024) from ds004469

Tests the findings of [Fajardo-Valdez et al. (2024)](https://doi.org/10.1371/journal.pone.0295142) on
[OPENNEURO:ds004469](https://openneuro.org/datasets/ds004469/versions/1.2.0), snapshot 1.2.0, which holds T1,
resting-state and Sternberg-task fMRI and nine cognitive scores of temporal lobe epilepsy (TLE) patients and controls.
The analysis starts from the raw images.

| Claim | Outcome |
|---|---|
| All nine scores are lower in TLE, all but VWMI after Bonferroni correction | Partially reproduced |
| Group means as in Figure 2 | Reproduced |
| The four memory indexes are the lowest in TLE | Reproduced |
| The same differences in both imaging subsamples | Partially reproduced |
| A DMN component with lower connectivity in TLE | Partially reproduced, rests on an assumption |
| A TPN component with lower connectivity in TLE | Not reproduced |
| DMN-TPN anticorrelation reduced in TLE | Not reproduced |
| Two edges pass FDR | Not reproduced |
| Nine edges differ whatever the covariates | Not reproduced |
| 53 associations between connectivity and scores | Not reproduced |
| Positive within networks, negative between them | Reproduced, rests on an assumption |
| Two example correlations | Partially reproduced |
| Inter-hippocampal connectivity and delayed memory | Reproduced, rests on an assumption |
| I.HIPP-I.PrG connectivity and four scores | Partially reproduced, rests on an assumption |
| Most of these edges also differ between groups | Not reproduced |
| Eight interactions with group | Not reproduced |
| Correlations in TLE only | Not reproduced |
| PCC-C.POS connectivity and two scores in TLE | Not reproduced |
| Two further edges and processing speed in TLE | Not reproduced |
| Seed maps of the insula | Partially reproduced (one voxel), rests on an assumption and on the random seed |
| Seed maps of the supramarginal gyrus and frontal pole, and of the hippocampi (two claims) | Not reproduced |
| Retention activity in the Sternberg task (seven claims) | Blocked: the notebook was not executed in the time of the attempt |
| Accuracy and reaction time in the task (eight claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The authors' connectivity matrices, which are in the paper's repository, return the paper's network and score results when
they are joined to the dataset's scores and put through the tests used here. The matrices computed here from the raw images agree with them
in the group mean and only moderately subject by subject. The edge-level differences therefore come from the preprocessing. No outcome
is computed from the authors' files. The reasons and the differences from the paper's method are in
[`attempts/fajardo-valdez-2024-01.yaml`](../../attempts/fajardo-valdez-2024-01.yaml).

- `cognition_and_resting_state.ipynb`: the files, the scores, connectivity, and seed maps. About 75 minutes on four cores.
- `task_fmri.ipynb`: retention activity in the Sternberg task. About 45 minutes on four cores.
  Its result cells describe a development run, and no outcome is recorded from them.
- `tle_fmri.py`: loading, motion correction, registration, nuisance regression.
- `tle_stats.py`: NBS, first-level and mixed-effects models, cluster inference, TFCE and randomise in numpy and numba.
- `tle_rest.py`, `tle_task.py`: the measures and tests of each notebook.

The images are read into memory one subject at a time, and none is written to disk.

Checks made while preparing, not run in the notebooks:

- motion correction on a run with simulated motion: largest error 0.05 mm and 0.0013 rad;
- registration overlays looked at for three subjects; the notebooks print the fit of every subject to the template;
- TFCE against a direct computation: largest relative difference 0.0004;
- on simulated data without an effect: the mixed-effects z has a standard deviation of 1.02 and exceeds 1.645 in 5.3% of voxels, the cluster
  test has a family-wise error of 0.033, and the NBS gave no false component in 40 data sets;
- the AR(1) first level returns simulated effects without bias;
- registration gives identical transforms when repeated, which needs the `ANTS_RANDOM_SEED` that `tle_fmri.py` sets.
