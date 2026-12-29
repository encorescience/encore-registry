The attempt on Hassall et al. (2022) is finished: of 35 claims, 20 are reproduced, 6 partially reproduced, 1 not reproduced and 8 blocked. The entry passes its checks, both notebooks run from a clean environment, and the handover files are in `executed/hassall-2022/handover/`. I have not verified, committed or pushed anything.

## 1. Outcomes

P1 and P2 are two readings of where the scaled regressor ends in the perception task: P1 at the probe (Methods), P2 at the target time (the paper's code). "Assumed" means the outcome rests on a choice the paper leaves open.

| Claim | Outcome | Main result (paper's value in brackets) |
|---|---|---|
| fig1-simulation-unmixing | reproduced | correlations 0.996, 0.998, 0.987; conventional average -0.06 |
| fig2a-production-intervals | reproduced | 0.807, 1.634, 2.319 s (identical) |
| fig2b-perception-judgements | reproduced | all 15 means within 0.005 points |
| fig2c-prediction-reaction-times | blocked, data_unreadable | |
| fig2d-decision-time | reproduced | 762.8 ms (763) |
| sifig3-erp-ramping | reproduced | short interval deepest in both tasks |
| sifig3c-prediction-erp-ramping | blocked, data_unreadable | |
| fig3a-scaled-component-production | reproduced | 39.1 to 86.7% (36 to 87) |
| fig3b-scaled-component-perception | partially reproduced, seed sensitive | 50.9 to 100% under P2 (42 to 100); no FC1 cluster under P1 |
| fig3c-scaled-component-prediction | blocked, data_unreadable | |
| fig3d-scaled-component-decision | reproduced | 37.9 to 53.6% (36 to 55), p = 0.0038 (< 0.001) |
| fig3ab-scaled-negative-central | reproduced, assumed (P2) | partial under P1 |
| fig3ab-topographies-distinct | partially reproduced, assumed (P2) | both measures hold for 1 of 4 fixed maps |
| fig3cd-scaled-negative-central, fig3cd-topographies-distinct | blocked, data_unreadable | they also need the prediction task |
| fig3-model-fit-production | reproduced | t = -3.06 (-3.97) |
| fig3-model-fit-perception | reproduced | t = -6.83 (P1), -4.31 (P2) (-5.09) |
| fig3-model-fit-prediction | blocked, data_unreadable | |
| fig3-model-fit-decision | reproduced | t = -8.29 (-7.77) |
| sifig5-6-single-subject | reproduced | negative in 17 of 20 (production), 14 or 16 of 20 (perception) |
| fig3-preprobe-fixed-vs-scaled | reproduced, assumed (P2) | not reproduced under P1 |
| fig4a-scaling-index-production | reproduced | t = 5.61 and 3.38 for the two formulas (2.95) |
| fig4b-scaling-index-perception | reproduced | t = 2.41 to 3.29 (2.63) |
| fig4c-scaling-index-prediction | blocked, data_unreadable | |
| fig4d-scaling-index-decision | reproduced | t = 5.94 and 8.48 (5.45) |
| fig4-original-is-mixture | reproduced, assumed (P2) | partial under P1 |
| fig4d-original-is-mixture-decision | partially reproduced | holds with one of two formulas |
| fig5-pc1-pc2-shapes | partially reproduced | PC1 in 18 of 18 cases, PC2 in 15 of 18 |
| sitable5-pca-variance-production | **not reproduced** | PC1 75 to 81% (89), PC2 9 to 13% (4 to 5) |
| sifig4-pc2-shifts-latency | partially reproduced, assumed (SI Fig. 4 legend), seed sensitive | fails in one interval by one 5 ms sample |
| fig5d-pc2-response-time | reproduced | F = 5.20 to 10.18 (6.18) |
| fig5e-pc2-decision-time | partially reproduced | p = 0.027 with the code's electrodes, 0.12 with those in the Methods |
| sitable5-pca-variance-decision | reproduced | 80.4 and 10.4% (78.6 and 9.8) |
| sifig9-vif-low | reproduced | largest mean VIF 7.6 |
| sifig9-vif-high-prediction | blocked, data_unreadable | |

## 2. Dataset, assumptions and questions

**Problems found in ds004200** (seven, each shown in its own notebook cell). Versions 1.0.0 and 1.0.1 hold the same data.
- **Event labels (major):** the descriptions do not match the recorded codes. For example, codes 43, 53 and 63 are labelled a participant response but mark the computer's second beep.
- **Minor:**
  - There are no `events.tsv` files.
  - `participantJudgement` is described as 1/2 but holds 1/0.
  - Ten of the 20 participants are aged 39 to 77. The paper's figures for its "university-aged" sample match sub-01 to sub-10 only.
  - sub-02 has two thirds of the trials of the others.
  - The recording metadata name a different amplifier and misplace five channels.
  - sub-12 has one stray event.

**Assumptions**
- **P2** is adopted where the two readings disagree, because the paper's SI Fig. 9 and its FC1 cluster fit only P2. Four outcomes rest on this.
- **SI Fig. 4 legend:** it is taken to describe what that figure shows. One outcome rests on this.

**Questions for the paper's authors**
1. Does the scaled regressor in perception end at the probe or at the target time?
2. Which electrodes and rows entered the PCA and SI Fig. 4, and what was done to the production epochs before it?
3. Which formula gives the scaling index? The function `myrsquare` is not in the repository.
4. For decision making, how and when were artifacts marked, and was the original EEG in Figure 4 re-referenced?
5. Why were 18 of the 22 participants with EEG in ds002734 used?

I have no questions for a reader.

## 3. Where the protocol was unclear, wrong or missing

1. **Version to pin.** The protocol says to pin the version the paper cites (1.0.0), but the task gave 1.0.1. I used 1.0.1 and showed that the data are identical.
2. **Public data behind a login.** No block reason names this case. I used `data_unreadable`, and the notebook shows the HTTP 401.
3. **Seeds for steps shared by many claims.** Seeds are defined per claim, but most claims share one ICA and cross-validation. I seeded those from `fig3a-scaled-component-production`, and sign flips from their own claim.
4. **"Under all readings" against adopting an assumption.** Some criteria require every reading to hold, while step 1.6 allows adopting one. I adopted a reading only where the claims file allows it (P1/P2) or, for SI Fig. 4, where the claim's own figure legend supports it.
5. **Seed sensitivity with several readings.** The protocol does not say how the two combine. For `fig3b`, three of five draws meet the criterion under P2 and none under P1. I kept the outcome of the claim's own seed and set the flag.
6. **Reused datasets.** It is unclear whether ds002734 belongs under `datasets` or `inputs`. I used `inputs`, as the paper is not listed on it.
7. **Findings about an input dataset have no place.** ds002734 does not name its channels. That is noted in the notebook and in the outcomes' deviations, not as a finding.
8. **Claims joining a blocked and a testable task.** The rule blocks the whole claim. I blocked both and showed the decision-making half without giving it an outcome.
9. **Kind for a paper that misdescribes its sample.** No kind fits files that look right when the paper's description does not. I used `other`, about the data.

## 4. Runtime and failures

- **Runtime:** the final run took 11.5 minutes for production and perception and 2.8 minutes for decision making. All work ended at 07:29 UTC, well before the 09:54 limit.
- **Repeatability:** the two full runs and my development run printed identical results.
- **Failed:** only the Dryad download. I did not try to get around the login.
- **Convergence:** 4 of 100 ICA runs (in sub-03 and sub-11) reached the 512-step limit without converging. They are kept and reported.

The record is `attempts/hassall-2022-01.yaml`, and the entry is `entries/hassall-2022/`.
