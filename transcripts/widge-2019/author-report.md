The Widge 2019 attempt is written, run from a clean environment and handed over for verification. Of 39 claims, 16 are reproduced, 6 partially reproduced, 10 not reproduced and 7 blocked for missing data. `entry.py check` gives 0 errors, and nothing was committed. I have not verified my own work.

The record is `attempts/widge-2019-01.yaml` and the entry is `entries/widge-2019/`.

## 1. Outcomes

| Claim | Outcome | Main result (paper's value in brackets) |
|---|---|---|
| fig1c-interference-slows-rt | Reproduced | 223.9 ms (224) |
| fig1d-dbs-speeds-rt | Reproduced | 36.9 ms faster (34); the size depends on the outlier rule |
| figs1d-no-dbs-interference-interaction | Reproduced | t = -1.68, p = 0.092 (0.093) |
| results-error-rate-unchanged | Reproduced | 1.74 and 1.69%, exact match |
| figs1a, figs1b, figs1c | Blocked, `data_missing` | the subjects' own ratings are absent |
| fig2b, fig2c, fig2d | Blocked, `data_missing` | the EEfRT effort task is absent |
| figs2a-no-practice-effect | Blocked, `data_missing` | the epilepsy patients' data are absent |
| fig3ab-task-theta-peak-fz | Partial | the peak is at AF1 and AFz, next to Fz |
| fig3cd-task-theta-aifg | Reproduced, assumed | holds over all trials together |
| fig3c-dbs-theta-aifg-stim | Partial | the DBS cluster covers 41% of the decision period (90% needed) |
| fig3d-dbs-theta-aifg-resp | Reproduced, seed sensitive | -179 to 91 ms (-199 to 120), corrected p 0.032 to 0.053 |
| fig3ef-dbs-specific-to-theta | Partial | 11 theta labels against 8 in alpha and beta (13 against 3) |
| figs3-dbs-theta-left-favored | Not reproduced, seed sensitive | left share 48.1%; the other four seeds give 51 to 58% |
| discussion-dbs-theta-medial-lateral | Reproduced | clusters in the cingulate, dorsolateral and ventrolateral groups |
| results-aifg-largest-theta-effects | Partial, assumed | first for DBS, 12th of 20 for the task |
| fig3g-theta-cluster-timing | Reproduced | 82.3 and 89.6% (79.93 and 87.73) |
| figs2b-source-oscillations | Reproduced | 13 zero crossings in each state |
| figs2cd-theta-non-phase-locked | Reproduced | 1.12 against 0.10 dB |
| figs4a-dbs-theta-fz | Partial | two of the three clusters, and one extra in alpha |
| figs4a-no-interference-theta-fz | Not reproduced | one cluster 1.0 to 0.84 s before the response |
| figs4b-resting-theta-unchanged | Reproduced | U = 7, one-sided p = 0.148 |
| figs4c-resting-theta-per-subject | Not reproduced, assumed | OFF higher in 4 and lower in 1 (2 and 0) |
| fig4c-dacc-erp-interference | Not reproduced | no cluster in left dACC |
| fig4ef-no-dbs-effect-on-erp | Not reproduced | six DBS clusters in four labels |
| fig4g-interference-arousal-only | Not reproduced | no interference cluster survives correction |
| figs5ab-interference-erp-fcz | Reproduced | two clusters, both before the response |
| figs5cd-dbs-erp-fcz | Reproduced | p = 0.022 in both analyses (0.024) |
| fig3g-dbs-separate-from-interference | Not reproduced | the evoked potential half is missing |
| figs1-no-eeg-dbs-interference-interaction | Reproduced, seed sensitive | two of five seeds give one cluster |
| figs7-interference-alpha-beta-timing | Partial | 12 of 14 clusters fall in the window |
| figs6-theta-rt-correlation | Not reproduced | all 10 labels above 0.25, all positive (5) |
| fig5c-theta-madrs-correlation | Not reproduced | r = -0.24 (0.76) |
| fig5d-theta-response-auc | Not reproduced | area 0.60 (0.87) |
| fig5ab-rt-change-not-clinical | Reproduced | r = 0.10, p = 0.74 |
| fig5eh-hypomania-weak-association | Reproduced | p = 0.070 and 0.89 |

A failure to reproduce here may be a failure of this attempt, not of the paper. The paper's head models are not deposited, so every claim on cortical labels rests on substitutes I made from the deposited MRI.

**The power normalization matters most.** The published code normalizes each trial in a way the Methods do not describe. The claims file makes the Methods version the main analysis and the code version a variant. With the code version:
- The responder area is 0.867, against 0.87 in the paper.
- The left aIFG cluster covers 82% of the decision period.
- Alpha and beta have no DBS clusters.
- The correlations with response time meet the criterion.
- The correlation with depression scores (r = 0.58, p = 0.14) is still not significant.

## 2. Dataset, assumptions and questions

**Major problems in the data**
- The subjects' own picture ratings are absent; the files hold only the published norms.
- The source time courses the paper says are deposited are absent, as are the head models and the EEfRT data.
- The digitized fiducials of sub-01 are wrong.
- In sub-06, 07, 08 and 10 the picture precedes the task by 0.716 s, not the stated 0.4 s. Three of them have response times above the stated 1.5 s limit.

**Minor problems in the data**
- Head points are marked as EEG electrodes in seven recordings.
- Missed trials are coded differently from the sidecar.
- One recording has 16 s of undocumented zeros.
- Most label files have no coordinates.
- Resting recordings last 61 to 106 s, where the paper says at least 2 minutes.

**Assumptions, each also a question for the authors**
- Does "above baseline for the entire period" (Figure 3c) mean all trials together? I assumed so.
- How were labels ranked to call anterior IFG the largest? I used 0 to 400 ms after the task onset.
- What counted as a change in resting theta for one subject? I used a test at p < 0.05.

**Other questions for the authors**
- Was the published code's normalization used for the figures?
- Which outlier rule gives 3785 trials? The code's rule gives 3821.
- On what scale are the 72 ms and 59 ms of Supplementary Figure 1?

I asked no questions of a reader.

One column of `participants.tsv` may be worth a private look for de-identification. I left it out of the record.

## 3. Where the protocol was unclear

1. **Seeds for shared tests.** It does not say which seed applies when several claims use one test. I first used one seed per test family, then gave each claim its own, as the text says. This changed fig3d from not reproduced to reproduced. I made the change before seeing the new result, and the notebook shows both. Claims defined on another claim's clusters use that claim's seeds.
2. **No files on disk.** Some readers need a file path. I used temporary files in memory.
3. **Missing head models.** It does not say when a substitute is acceptable and when to block. I substituted and recorded it as a deviation on each claim.
4. **Missing covariates.** It does not cover a missing input that is only a covariate. I blocked the claims about ratings and used the norms elsewhere.
5. **Assumption or criterion.** It is unclear whether `assumed` applies when the criterion itself makes the choice. I set it for the three claims above.
6. **Handover.** `handover` removes conclusions but not outcomes printed by code, so the verifier can see words such as "reproduced" in my outputs. I left them in.
7. **Development history.** It gives no place for corrections made after seeing early results. Three source steps were corrected this way, and I listed them as deviations.

## 4. Runtime and failures

- **Runtime:** the notebook took 21 minutes in the clean run, and its outputs matched my development run. `entry.yaml` says 30 and the README about half an hour; I left both, since an edit to the entry forces a new run. The work ran from 13:27 to about 15:40 UTC.
- **Failures:** nothing failed in the final run. No claim was blocked for time or size.
