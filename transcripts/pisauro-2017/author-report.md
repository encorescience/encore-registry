The Pisauro 2017 attempt is written, run and handed over. The behaviour, model fit and EEG results largely reproduce, but the main fMRI result does not: activity in the posterior-medial frontal cortex (pMFC) does not follow the EEG accumulation signal. Nothing is committed, and I did not verify my own work.

Of the 34 claims, 14 are reproduced, 6 partially reproduced, 10 not reproduced and 4 blocked. The clean-environment run passes and `check` gives 0 errors.

## 1. Outcomes

(A) means the outcome rests on a stated assumption. (S) means it changes with the random seed.

| Claim | Outcome | Key numbers (paper's in brackets) |
|---|---|---|
| fig1b-accuracy-increases-with-vd | reproduced | t = 15.66 (15.7) |
| fig1b-rt-decreases-with-vd | reproduced | t = -4.29 (-3.95) |
| suppfig2d-mean-rt-value-task | reproduced | 771.9 ms (772) |
| methods-lost-trials-rare | not reproduced | 2.42% (under 1%) |
| suppfig1-model-fits-behaviour | reproduced | r = 0.92 and 0.95 (0.96 and 0.91) |
| supptable2-model-parameters | partially | 3 of 4 means in tolerance |
| suppmethods-leaky-model-lowest-bic | partially | leaky model lowest, two BICs out of tolerance |
| fig1c-centroparietal-cluster | reproduced (A) | 9 electrodes, or 10 under the other alignment |
| fig1c-cluster-correlation | reproduced (A) | r = 0.65 (0.68) |
| suppfig1e-best-electrode-correlation | reproduced (A) | r = 0.905 (0.90) |
| fig2a-slower-accumulation-slow-trials | reproduced (A) | very small effect in one of the two windows |
| fig2b-slower-accumulation-difficult-trials | reproduced (A) | same direction in both windows |
| fig2ab-rt-modulation-larger-than-vd | reproduced (A) | only in the window adopted |
| fig2ab-common-boundary | reproduced (A, S) | narrow for difficulty |
| fig2c-slope-predicts-accuracy | reproduced (A, S) | r = 0.49 and 0.56 (0.53) |
| suppfig3a-slopes-weakly-predict-rt | partially (A, S) | r = -0.148 (-0.13) |
| suppfig3a-short-long-rt-slopes | partially (A) | r = -0.008 and -0.210 (-0.06 and -0.21) |
| suppfig3b-no-serial-autocorrelation | not reproduced (A, S) | R² = 0.0226, bound 0.0209 |
| suppfig3b-slopes-independent-of-alpha | reproduced (A) | R² = 0.0062 (0.008) |
| fig3c-pmfc-tracks-eeg-accumulation | not reproduced (A) | largest Z nearby 1.20 (3.71), no cluster |
| supptable1-other-eeg-clusters | not reproduced (A) | precentral cluster only in variants |
| results-pmfc-specific-to-eeg-regressor | not reproduced (A) | EEG coefficient not higher than the others |
| methods-pmfc-without-vd-rt-regressors | not reproduced (A) | no pMFC cluster |
| suppfig3cd-pmfc-short-and-long-rt | not reproduced (A) | no pMFC cluster |
| suppfig3e-eeg-better-than-boundary | not reproduced (A) | t = 0.13 (4.21) |
| fig3d-ppi-vmpfc-striatum | partially (A) | vmPFC cluster, no separate striatal one |
| results-vmpfc-striatum-modulated-by-vd | not reproduced (A) | no surviving cluster |
| supptable1-vd-map | not reproduced (A) | 4 of 13 peaks |
| supptable1-rt-map | partially (A) | 18 to 20 of 25 peaks |
| supptable1-vstim-map | reproduced (A) | 15 of 16 peaks |
| suppfig2b, suppfig2c, suppfig4b, suppfig4c | blocked, `data_missing` | reward task and control EEG not deposited |

The fMRI coupling result (fig3d) is fragile. In a development run with a different random registration, a separate striatal cluster did pass the threshold; the record says so.

## 2. Dataset, assumptions and questions

**Dataset problems**
- **Critical:** the first BOLD file of sub-05 is a copy of sub-04's (median voxel r = 0.998). I left it out.
- **Critical:** both BOLD runs of sub-14 follow the events at about 30 s, not the 25 s the files imply.
- **Major:**
  - The reward task, control EEG experiment, field maps and participants table are missing.
  - The EEG channels have no names.
  - There are 22 participants against the paper's 21, and nothing says which one was left out.
  - Run 2 of sub-20 is cut short, with 42 trials after its end.
  - 39 of 44 BOLD headers carry an identity sform.
- **Minor:** 172 responses after the 1.25 s limit are kept without a mark.
- For run 2 of sub-15, I could not establish that BOLD and events share a clock.

**Main assumptions**
- sub-14 is the participant the paper left out.
- The EEG channels follow the usual cap order.
- The main reading keeps slow simulated trials and places the model's decision 100 ms before the response.
- An 8 mm sphere at the printed peak stands in for the missing pMFC cluster.
- Coordinate boxes name the vmPFC and striatum.

**Questions for the paper's authors** (seven, recorded as findings)
1. How were slow simulated trials treated?
2. How was the model profile aligned and signed?
3. Which window gave the Figure 2 slopes?
4. How were trials combined for the slope and RT correlations?
5. Did late responses count as lost trials?
6. How was the EEG regressor scaled, were the other regressors demeaned, and which voxel size does the 76-voxel threshold use?
7. What was the form of the coupling (PPI) model, and which atlas named its clusters?

The question of which participant was left out is in the dataset findings. I asked nothing of a reader.

## 3. Protocol points

1. **Five seeds against the time limits.** Each fMRI repeat takes about 20 minutes, so I ran one seed plus two variants and said so.
2. **Random steps inside libraries.** The seed rule doesn't mention them. The ANTs registration silently ignored my seed argument; I fixed that and confirmed repeat runs match.
3. **Claims that depend on a result that was not reproduced.** The protocol covers only blocked parents. I tested them with a substitute region, marked as assumed.
4. **Extra participants in a dataset.** There is no guidance. I inferred the extra one and showed 22-participant variants where cheap.
5. **"Under one reading" against "adopt a reading".** It is unclear which applies when the open choice sits upstream. I used any reading the criterion names, and the adopted one otherwise.
6. **Seed sensitivity when a value sits exactly on the tolerance edge.** I marked it sensitive.
7. **Criteria with a bound but no partial outcome.** The autocorrelation claim fails narrowly, so I recorded it as not reproduced.
8. **One cluster covering two named regions.** The criterion does not say how to count it. I counted one region.
9. **"Do not download files to disk".** ANTs has to write temporary transform files. No data file was written.
10. **Templates shipped inside packages.** It is unclear whether they count as `inputs`. I did not list the MNI template.
11. **File ids in the notebook header.** With over 150 files I printed them in the first code cell instead.
12. **The 14:51 stop.** It doesn't say whether a final re-run may continue past it. Mine did, with no analysis after 14:51.

## 4. Runtime and failures

- The final notebook run took 44 minutes on 4 CPUs and ended at 15:08 UTC.
- An early full run failed in three cells because of an empty seed region in the coupling analysis; that is fixed.
- I ran the clean version twice because one figure panel scaled the model trace over the wrong window. No result changed between the two.
- FSL could not be installed, so its run-level and group models are rewritten in `vbd.py`, and ANTs replaces FNIRT. This, the missing field maps and the unknown EEG regressor scaling are the most likely ways the pMFC failure could be mine and not the paper's.
