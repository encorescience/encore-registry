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
| A DMN component with lower connectivity in TLE | Not reproduced (p 0.07 over the whole matrix, significant within the DMN), rests on an assumption |
| A TPN component with lower connectivity in TLE | Not reproduced |
| DMN-TPN anticorrelation reduced in TLE | Not reproduced |
| Two edges pass FDR | Not reproduced |
| Nine edges differ whatever the covariates | Not reproduced, rests on an assumption |
| 53 associations between connectivity and scores | Not reproduced |
| Positive within networks, negative between them | Partially reproduced, rests on an assumption |
| Two example correlations | Partially reproduced, rests on an assumption |
| Inter-hippocampal connectivity and delayed memory | Partially reproduced, rests on assumptions |
| I.HIPP-I.PrG connectivity and four scores | Partially reproduced (two scores, one at the threshold), rests on assumptions |
| Most of these edges also differ between groups | Not reproduced |
| Eight interactions with group | Not reproduced |
| Correlations in TLE only | Not reproduced |
| PCC-C.POS connectivity and two scores in TLE | Partially reproduced, rests on an assumption |
| Two further edges and processing speed in TLE | Not reproduced |
| Seed maps of the insula | Not reproduced |
| Seed maps of the supramarginal gyrus and frontal pole | Not reproduced |
| Seed maps of the hippocampi | Partially reproduced, rests on an assumption |
| Ten regions active during retention | Reproduced, rests on an assumption |
| Ipsilateral precentral gyrus and insula less active in TLE | Partially reproduced (insula, FDR p 0.066 once head motion is in the model), rests on assumptions |
| Contralateral frontal operculum more active in TLE | Not reproduced |
| Controls higher in all nine regions | Reproduced, fragile, rests on assumptions |
| Retention activity and scores | Partially reproduced, rests on assumptions |
| This association differs between groups | Not reproduced, rests on an assumption |
| Positive in TLE only | Not reproduced |
| Accuracy and reaction time in the task (eight claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The authors' connectivity matrices, which are in the paper's repository, return the paper's network and score results when
they are joined to the dataset's scores and put through the tests used here. The matrices computed here from the raw images agree with them
in the group mean and only moderately subject by subject. The edge-level differences therefore come from the preprocessing. No outcome
is computed from the authors' files. The reasons and the differences from the paper's method are in
[`attempts/fajardo-valdez-2024-01.yaml`](../../attempts/fajardo-valdez-2024-01.yaml).

- `cognition_and_resting_state.ipynb`: the files, the scores, connectivity, and seed maps. About 45 minutes on four cores.
- `task_fmri.ipynb`: retention activity in the Sternberg task. About 25 minutes on four cores after the first
  notebook, and about 12 more when it runs alone.
- `tle_fmri.py`: loading, motion correction, registration, nuisance regression.
- `tle_stats.py`: NBS, first-level and mixed-effects models, cluster inference, TFCE and its permutation test in numpy and numba.
- `tle_rest.py`, `tle_task.py`: the measures and tests of each notebook.

In the pipeline called `joint`, one of three shown beside the main one, 11 of the 46 resting runs keep no degrees of freedom after filtering and scrubbing. Its results are shown
and carry no weight.

The images are read into memory one subject at a time, and no downloaded file is written to disk. The first notebook leaves the computed
registration of each T1 in the temporary directory (about 2 GB in all), and the second takes it from there and deletes what it used.

After the first round of verification the alignment of EPI to T1 got a second pass, because a new check showed the images too low in every run, by 1 to 3 mm in
most (both notebooks print the shifts). The same round corrected the contrast of the second load reading and an error in the TFCE code that had produced single "significant" voxels.

Checks made while preparing, not run in the notebooks:

- motion correction on a run with simulated motion: largest error 0.05 mm and 0.0013 rad;
- registration overlays looked at for three subjects; the notebooks print and draw the fit of every subject to the template and of every run to its T1;
- TFCE against a direct computation: largest relative difference 0.0003 over 12 maps, and 7e-7 between its fast and exact forms over 300 maxima;
- on simulated data without an effect: the mixed-effects z has a standard deviation of 1.02 and exceeds 1.645 in 5.3% of voxels, the cluster
  test has a family-wise error of 0.033, and the NBS gave no false component in 40 data sets;
- the AR(1) first level returns simulated effects without bias;
- registration gives identical transforms when repeated, which needs the `ANTS_RANDOM_SEED` that `tle_fmri.py` sets;
- the connectivity of all 46 runs is identical when computed twice with the same OpenBLAS kernels. With the kernels for AVX-512 processors it gives the slightly
  different numbers that an earlier version of the attempt record quoted. `tle_fmri.py` now fixes the kernels, and the first notebook shows what another set changes.
