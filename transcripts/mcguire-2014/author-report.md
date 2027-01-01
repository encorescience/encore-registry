The attempt on `mcguire-2014` is finished and handed over for verification, with nothing committed. Of 42 claims, 24 are reproduced, 11 partially reproduced, 4 not reproduced and 3 blocked. I haven't verified my own work, as instructed.

## 1. Outcomes

"(A)" marks the 20 outcomes that rest on an assumption about a detail the paper leaves open.

| Claim | Outcome | Main numbers (paper in brackets) |
|---|---|---|
| fig2c-cpp-learning | Reproduced | 0.529 (0.53) |
| fig2c-ru-learning | Reproduced | 0.310 (0.32) |
| fig2c-fixed-learning-rate | Reproduced | 0.393 (0.39) |
| fig2c-reward-learning | Reproduced (A) | 0.021 (0.03); partial if invalid trials are kept |
| behavior-regression-fit | Reproduced | r2 0.969 (0.967) |
| behavior-bias-and-edge | Reproduced | intercept 0.305 (0.32) |
| behavior-variants-equivalent | Reproduced | all 16 readings |
| figs1a-trialwise-learning-rate | Reproduced | 0.52, 0.93, 0.48 (0.55, 0.94, 0.51) |
| figs1a-learning-rate-decays | Reproduced | rho -0.12 (-0.11) |
| figs1b-noise-sensitivity | Reproduced (A) | 0.46, 0.12, -0.20 (0.48, 0.11, -0.20) |
| behavior-cpp-ru-correlated | Reproduced (A) | r2 0.653 (0.64) |
| motor-amplitude-decoupled | Reproduced | r 0.014 (0.00) |
| invalid-trial-rates | Blocked, data_missing | home-position flag not in the files |
| hazard-rate-robust | Partial | 3 of 4 correlations; the fourth is 0.974 |
| cpp-ru-bold-predictors-uncorrelated | Reproduced (A) | r 0.107 (0.10) |
| fig3-cpp-bold | Reproduced (A) | partial with the HRF used for the other imaging claims |
| fig3-ru-bold | Partial | DMFC and left insula missing |
| fig3-reward-bold | Partial | DMFC and insula missing |
| fig4a-cpp-selective-positive | Reproduced | all 36 readings |
| fig4a-cpp-selective-negative | Reproduced | all 36 readings |
| fig4b-ru-selective-positive | Reproduced (A) | 23 of 36 readings |
| fig4b-ru-selective-negative | Partial | posterior cingulate missing |
| fig4e-reward-selective | Reproduced | all 36 readings |
| fig4cd-timecourses | Reproduced | peaks at 5 s and 10 s (5 and 10) |
| fig5a-three-way-conjunction | Not reproduced | only the parietal regions survive, plus right insula in 8 of 36 readings |
| fig5a-negative-conjunction | Reproduced | all 36 readings |
| figs5-ppi-matched | Reproduced (A) | 0.017, p 0.009 (0.031, p 0.002); p 0.071 with a double-gamma HRF |
| figs5-ppi-other-ru-regions | Reproduced (A) | p 0.26 and 0.084 (0.184 and 0.067) |
| figs5b-ppi-by-region | Reproduced (A), fragile | 2 of 16 readings |
| fig5b-individual-differences-normative | Not reproduced (A) | r2 0.265, p 0.32 (0.44, p < 0.030) |
| fig5b-dmfc-correlation | Not reproduced (A) | r 0.22 (0.47) |
| fig5c-individual-differences-reward | Reproduced (A) | p 0.11 (0.060); significant with the other two HRFs |
| fig6a-residual-update-dmfc | Partial (A) | superior cluster only |
| fig6a-residual-clusters-not-model-factors | Not reproduced (A) | CPP effect in the superior cluster, p 0.023 uncorrected |
| fig6b-residual-in-common-rois | Partial (A) | 6 of 7 positive, none survives correction |
| fig6c-dmfc-bold-model-fit | Partial (A) | right pattern, smaller values |
| fig6c-dmfc-bold-coefficients | Partial (A) | superior region only |
| common-rois-bold-model-fit | Partial (A) | 4 of 7 regions (6 of 7) |
| common-rois-bold-coefficients | Partial (A) | left parietal and PCC; right parietal missing |
| figs4-common-rois-beyond-error-size | Partial (A) | both terms in 4 of 7 regions |
| figs3-followup-behavior | Blocked, data_missing | follow-up session not in the dataset |
| figs4-saccades-track-error-size | Blocked, data_missing | no eye tracking in the dataset |

In the failed three-way conjunction, all three effects are positive near every printed peak before cluster correction (smallest t 3.09). The RU and reward clusters in DMFC have about 20 voxels and don't survive it. The overlap is weaker here than in the paper, not absent.

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Major:** the files don't record whether the bucket was collected from the home position.
- **Major:** the follow-up session, including eye tracking, is not in the dataset.
- **Minor:** noise levels don't alternate between runs in hu2138 and ll2026, although their labels agree with their data.
- **Minor:** two runs have 119 trials, not 120 (bd484 run 1 and bh2044 run 3).
- **Minor:** the images have 44 slices; the paper says 42.
- **Minor:** `onset`, `duration` and `trial_type` are undocumented. The onset is the bag drop, not the trial start.

**Main assumptions**
- FSL and AFNI are replaced by other software, listed in `prep.py`. This could change which weak clusters survive.
- The HRF is AFNI's BLOCK shape.
- The residual update is multiplied by the sign of the prediction error.
- Single-trial amplitudes come from one GLM per trial.
- The seven common regions are 33-voxel spheres at the Table 2 peaks.
- Invalid trials are left out of the behavioural regression.

**Questions for the paper's authors** (recorded as findings)
1. Which HRF was used?
2. In what form did the residual update enter the GLM?
3. Which single-trial estimator was used?
4. How were the PPI amplitudes and contrast scaled?
5. Were invalid trials left out of the behavioural regression?
6. Which other terms did the Figure S1B model keep?
7. How were voxels combined within a region, which tests were used, and how were the two DMFC peaks told apart?

I asked a reader nothing, because I found no misreading in the claims file.

## 3. Where the protocol was unclear

1. **Several readings.** The protocol gives two rules: a match under any reading, or the reading the paper best supports. Most criteria say "under one reading", so I took the best outcome, marked it as assumed where readings disagree, and reported the counts. This favours "reproduced", most clearly for `fig3-cpp-bold` and `figs5b-ppi-by-region`.
2. **Failed dependencies.** It covers claims that depend on a blocked claim, but not on one that is not reproduced. Nine claims need the seven common regions, so I used the printed peaks.
3. **Absence claims on a missing region.** The inferior DMFC cluster doesn't survive here. I tested a sphere in its place and didn't let it decide the outcome.
4. **Uninstallable software.** `not_runnable` could have blocked every imaging claim. I replaced the software and recorded it as a deviation.
5. **Seeds.** It doesn't say how five seeds combine with many readings. I ran all 36 map readings under the claim's seed, and three main ones under the other four.
6. **Unversioned outside files.** It asks for a DOI or a commit, but TemplateFlow addresses have neither. I pinned the files by MD5.
7. **File ids in the header.** There are several hundred, so the first code cell prints them instead.
8. **Severity of paper mismatches.** Nothing in the ratings fits a harmless difference such as the slice count. I rated these minor.

## 4. Runtime and failures

- The final run from raw data took 25 minutes, 19 of them preprocessing. Memory peaked at 10.5 GB for the whole machine in the previous run.
- Three full runs gave identical results, and `check` reports 0 errors.
- No claim was blocked for time.
- During development, the first image alignment was wrong in at least one participant and the fieldmap sign was reversed. I fixed both and reprocessed all 32 participants before any result reported here.

The record is `attempts/mcguire-2014-01.yaml`, the entry is `entries/mcguire-2014/`, and the verifier's files are in `executed/mcguire-2014/handover/`.
