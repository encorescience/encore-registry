# Reproduction attempt: valdebenito-oyarzo-2024

The attempt is recorded, `entry.py check` passes with 0 errors, and the handover package is written. Nothing is committed. **There was no single complete `entry.py all` run on the final files** (section 4).

Of the 59 claims (58 from the reader, plus one link claim I added), 14 are reproduced, 3 partially reproduced, 14 not reproduced and 28 blocked.

## 1. Outcomes

| Claim | Outcome | Key numbers (paper's value in brackets) |
|---|---|---|
| `osf-reward-link` (added) | reproduced | 38 of 38 participants match on all 40 trials |
| `fig2a-no-ambiguity-prefers-probability` | reproduced | rate 0.655 (0.65) |
| `fig2a-ambiguity-no-preference` | reproduced | rate 0.511 (0.51), p = 0.72 |
| `fig2a-ambiguity-lowers-probability-choice` | reproduced | coefficient -1.125 (-1.12) |
| `fig2b-ambiguity-degree` | reproduced | rho -0.249 (-0.25) |
| `logit-probability-and-reward-weights` | reproduced | mixed model 13.3 and 6.5 (12.8 and 6.2) |
| `fig2d-ambiguity-lowers-probability-weight` | reproduced | -16.0 (-15.5) |
| `fig2d-ambiguity-spares-reward-weight` | partially reproduced | mixed model p = 0.045 (0.06); Bayesian p = 0.199 |
| `fig2c-tau-i-model-fits-best` | reproduced | lead over the tau_b model only 3.4 in DIC |
| `fig2d-tau-i-above-one` | not reproduced | 1.21, p = 0.75; the deposited code's form gives 1.82, p = 0.001 (1.8, p = 0.001) |
| `fig2e-tau-i-predicts-shift` | reproduced | rho -0.745 (-0.76) |
| `fig2d-no-laterality-bias` | reproduced | p = 0.38 |
| `fig2d-no-reward-bias` | reproduced | p = 0.105 |
| `fig2d-prediction-error-lowers-tau-i` | not reproduced | no effect in any of four readings |
| `feedback-valency-no-effect-on-tau-i` | reproduced | p 0.79 to 0.91 |
| `tau-i-beats-discount-model` | not reproduced | the discount model fits better, by 21.9 in DIC |
| `figs2-tau-i-recovery` | partially reproduced, seed sensitive | 5 of 6 values recovered |
| `figs3-simulated-tau-i-consequences` | partially reproduced | 4 of 5 parts; no peak near 1 |
| `fig3a-reward-ventral-striatum` | reproduced | clusters on both sides, covering the paper's peaks |
| `mcc-bold-no-effect-on-shift` | reproduced | p 0.67 to 0.79 |
| The other 11 fMRI claims | not reproduced | two of them have the paper's effect in part or in some readings (below) |
| 22 stimulation and EEG claims | blocked, `data_missing` | choices not stored |
| 6 replication-sample claims | blocked, `dataset_missing` | OSF component is empty |

- **Objective uncertainty (`fig3a-objective-uncertainty-regions`):** two of the five regions are reached.
- **Reward prediction error (`no-reward-prediction-error-activity`):** the claimed absence holds in some readings but not in the adopted one.

## 2. Dataset, assumptions and questions

**Dataset problems**
- **Choices lost (major):** the EEG `response` column holds the reaction time in 23 of 24 participants, in both dataset versions.
- **Rewards missing (major):** no events file has them. I took them from the authors' R workspace on OSF, which covers the fMRI sample only.
- **Anatomical images unreadable (major):** all 104 return 404 in both versions.
- **Minor:**
  - The sub-40 scan ends eight decisions early.
  - Three EEG recordings are short of 240 trials.
  - Some event codes are undocumented.
  - Ages and voxel size differ from the paper.
- **Clock check:** events and scans agree in the group average, but I could not confirm this for each participant.

**Assumptions**
- FSL defaults, rewritten in Python, with registration straight to an EPI template.
- Decision models hold exactly the regressors in Eqs 20 and 21; feedback and decision regressors share one fit.
- The prediction error effect is added to tau_i, which is floored at zero.
- The discount model is the one in the paper's reference 28.
- Spheres at the paper's peaks replace regions where I found no cluster.

**Questions for the paper's authors**
- Were the published fits made with the deposited code, which differs from the Methods?
- What are the equations of the prediction error and discount models?
- What were the fMRI settings, the connectivity seed and the method for extracting trial signals?
- What is the correct PPI list for S2 Table?

**Question for a reader:** one, on `fig2d-tau-i-above-one`. The expected values come from the code's form, which the claims file treats as a variant. The participants' average tau_i is above 1 in both forms.

## 3. Protocol points

1. **Who sets `data:`** when an input comes from outside is unclear. I set `with_inputs` and a dependency on the link claim for the claims that use rewards, and left statements, expected values and criteria unchanged.
2. **Five seeds for Bayesian fits** are costly. The four extra seeds use one shorter chain each.
3. **Expected values from a variant:** the protocol doesn't say what to do. I applied the criterion as written and asked a reader.
4. **Criterion gap** in `prediction-error-mcc-both-conditions`: it doesn't cover both conditions lacking the cluster. I recorded not reproduced.
5. **No fallback region** is given when a claim's region depends on a map that came out empty. I used spheres at the paper's peaks.
6. **Unreadable files in a pinned snapshot** aren't covered. I did not look for other copies.
7. **"No files on disk"** conflicts with ANTs, which writes temporary transforms. I allowed those.
8. **Python version:** `lock` defaults to 3.13, but `antspyx` has no build for it. I pinned 3.12.
9. **Empty `elsewhere` archives:** the checker rejects `data_missing` there, so I used `dataset_missing`.
10. **Rerun cost:** any edit, even to text, forces a full rerun of about 90 minutes.
11. **Library seeds:** the seed rule doesn't say whether it covers seeds inside a library. ANTs uses a fixed seed of 1.

## 4. Runtime and failures

- **Runtime:** `behavior.ipynb` took 21 minutes, `models.ipynb` 35 and `fmri.ipynb` 30.
- **Interrupted run:** I left `entry.py all` on a one-hour command limit, which stopped it during `fmri.ipynb`. I ran that notebook alone with the same environment and command. No clean-run stamp exists, so the next `run` will execute everything.
- **Text edited after the run:** I then updated the imaging conclusions to the executed numbers and removed some bold text. All code cells are identical to the executed ones, but the executed copies hold the older text.
- **Imaging varies slightly between runs,** probably because ANTs runs on several threads. All 13 imaging outcomes were the same in two passes.
- **Finish time:** the last notebook ended at 02:52, past the 02:47 mark. Only the outstanding run, text updates and checks came after that mark.
