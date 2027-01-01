The attempt is finished: 46 claims tested, none blocked, with 29 reproduced, 7 partially reproduced and 10 not reproduced. The final `check` gives 0 errors and the handover package is built. Nothing is committed, and I did not verify my own work.

**Text changed after the run:** both notebooks passed the full clean run. I then corrected the result and summary text in `fmri.ipynb` to match that run's numbers. The code cells are identical to the executed ones, but the executed copy still has the old text, and there was no time for another 28-minute run.

## 1. Outcomes

| Claim | Outcome | Measured (paper) |
|---|---|---|
| link-design | partial | 24 subjects; subject 1 has no EEG |
| link-dryad-behaviour | reproduced | 24 of 24 subjects match |
| behaviour-rt-accuracy | reproduced | 994.3 ms, 75.97% (994, 75) |
| fig1b-full-scale | reproduced | 22 of 24 subjects |
| fig1c-confidence-accuracy | reproduced | R 0.297 (0.30) |
| fig1d-confidence-rt | reproduced | R -0.268 (-0.27) |
| ratings-autocorrelation | reproduced | R2 0.072 (0.07) |
| ratings-identical-blocks | reproduced | p 0.247 (0.44) |
| fig2a-peak-time | **not reproduced** | 488 ms (708) |
| fig2a-topography | partial | 2 sites, 3 needed |
| fig2s1-rating-locked | reproduced | 0.536 and 0.541, below 0.554 |
| fig2b-medium-between | reproduced | p 2.4e-9, 2.3e-10 |
| fig2s2-medium-between-out-of-sample | reproduced | p 6e-5, 2.5e-4 |
| out-of-sample-agreement | reproduced | R 0.872 (.93) |
| fig2c-component-predicts-accuracy | reproduced | t 6.65 (8.6) |
| fig2d-correct-above-error | reproduced | t 7.47 (7.58) |
| fig2e-correct-trials-only | reproduced | p 3e-8, 4e-10 |
| error-trials-only | reproduced | p 3e-8, 1e-8 |
| component-stimulus-duration | partial | R -0.121 (-.15) |
| component-autocorrelation | reproduced | R2 0.027 (0.03) |
| fig2f-alpha-no-effect | reproduced | p 0.294 (0.19) |
| component-identical-blocks | reproduced | p 0.213 (0.39) |
| fig2g-repeat-same-direction | partial | ANOVA p 0.002; low against high p 0.157 (.015) |
| repeat-no-overall-effect | reproduced | p 0.147 |
| repeat-no-effect-opposite-direction | reproduced | p 0.421 |
| fig3b-model-accuracy | reproduced | R 0.752 (0.76) |
| fig3c-model-rt | reproduced | R 0.969 (0.965) |
| fig3d-model-neural-confidence | **not reproduced** | R 0.176 (.48) |
| mediation | **not reproduced** | p 0.244 (.004) |
| yconf-rating-correlation | reproduced | R 0.391 (.39) |
| fig4a-ratings-positive-decision | partial | 7 of 12 peaks |
| ratings-negative-decision | reproduced | 5 of 5 |
| fig4b-ratings-negative-rating-phase | reproduced | 24 of 25 |
| ratings-positive-rating-phase | reproduced | 4 of 5 |
| fig5-vmpfc | **not reproduced** | no cluster in any reading |
| fig5-precentral | **not reproduced** | no cluster in any reading |
| vmpfc-not-in-ratings | reproduced, barely | highest Z 2.56, threshold 2.57 |
| fig5s1-pcc-without-ratings | **not reproduced** | no cluster |
| rating-phase-no-vmpfc | reproduced | highest absolute Z 0.98 |
| fig5s2-rating-phase-clusters | **not reproduced** | 0 of 5 regions |
| fig5s3-regressor-correlation | reproduced | R -0.129 (-.13) |
| regressor-vif | partial | 1.82 (3.57) |
| fig5s4-separate-phase-glms | **not reproduced** | VMPFC part fails; ratings 8 of 12 and 21 of 25 |
| fig5s5-out-of-sample-regressor | **not reproduced** | no cluster |
| response-regressor-control | **not reproduced** | no cluster; adding the regressor changes little (map r 0.993) |
| fig6-ppi | partial | 3 of 4 regions |

- **Main pattern:** the effects of reported confidence largely come out as in the paper. The fMRI effects of the EEG signal do not when each subject's window follows the paper's stated rule.
- **What recovers the VMPFC result:** as a variant, using the authors' own windows and shifting y to be positive gives a cluster of 1311 voxels, 7 mm from the paper's peak.
- **Fragile outcomes:** `vmpfc-not-in-ratings` and `fig6-ppi` sit at the threshold. An earlier pass with slightly different registration had 3 overlapping voxels in the first, which would have made it not reproduced, and found 2 of 4 regions in the second.

## 2. Dataset, assumptions and questions

**Dataset problems**
- **Critical:** the EEG files named sub-02 repeat those of sub-03. The files named sub-01 hold subject 2's recording.
- **Major:** subject 1's EEG is missing, so the EEG-based analyses use 23 subjects.
- **Minor:**
  - `tconf` is the constant 10 in 38 of 48 files.
  - The README's direction codes do not match the files, and there is no participants file, channel table or EEG unit.
  - The EEG clock lacks 10 or 20 s in four runs.

**Main assumptions**
- The decoder trains on every sample of the window.
- The window ends at least 100 ms before the mean response time.
- Ratings and amplitudes enter the GLM uncentred, without derivatives, and the rating boxcar runs from first to last button press.
- The coupling seed is an 8 mm sphere at the printed peak, using the voxels that best follow its mean time course.

**Questions for the paper's authors**
1. How was each subject's EEG window chosen? The stated rule picks the window they used in only 10 of 24 subjects, on their own deposited curves.
2. Was a constant added to y before convolution? Their deposited regressors show one in all 48 runs. How were missed trials and centring handled?
3. Were temporal derivatives in the GLM?
4. How many seed voxels were kept for the coupling analysis, and by which correlation?
5. Was the race model fitted once? With their own y, ten new fits give R from 0.003 to 0.458.
6. How were trials equalised and paired in the repeated-choice analysis?

There are no questions for a reader.

## 3. Protocol points

1. **Missing subjects:** the protocol does not say what to do when a subject lacks one data type. I used 23 and recorded it as a deviation.
2. **Failed dependencies:** it covers claims that depend on a blocked claim, not on one that was not reproduced. I tested them anyway.
3. **Coupling seed:** the criterion gives no fallback if the VMPFC cluster is not found. I used the sphere that other criteria name.
4. **"Under one reading":** some criteria accept any single matching reading, while the protocol wants all readings to agree. For `component-stimulus-duration`, only the alternative window limit with Spearman R fits, so I kept partial.
5. **Fixed readings:** some criteria fix demeaned amplitudes, although the evidence favours uncentred ones. I followed the criteria and showed both.
6. **Run-to-run variation:** the seed rules cover random draws only, and `seed_sensitive` does not fit registration that varies between runs. I described it in the notes.
7. **Seeds outside a claim:** registration belongs to no claim, so I used a fixed seed of 1.
8. **Dryad deposit:** the protocol treats an authors' deposit as one of the paper's datasets, while the claims file limits its use. I followed the claims file. The paper should also be listed on Dryad doi:10.5061/dryad.3dn0045.
9. **Late text fixes:** nothing says how to correct text after the last run. I changed only text and am reporting it here.

## 4. Runtime and failures

- **Final run:** `behaviour_eeg.ipynb` took 863 s and `fmri.ipynb` 1653 s, about 42 minutes in total.
- **First full run failed after 92 minutes:** a plot title I had edited without retesting broke the first notebook. In the second, the coupling cell hung until the one-hour cell limit. I did not find the cause, but moving that step into the per-subject workers avoided it.
- **Method substitution:** FSL could not be installed in the locked environment, so registration uses ANTs and FSL's statistics are rewritten in `conffmri.py`.
