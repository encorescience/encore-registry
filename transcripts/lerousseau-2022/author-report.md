The reproduction attempt is finished. Of 36 claims, **8 are reproduced, 13 partially reproduced, 11 not reproduced and 4 blocked**. The locked entry ran cleanly twice with identical results, the checks give 0 errors, and the handover is built. I haven't committed anything or verified my own work.

## 1. Outcomes

| Claim | Outcome | Main number (paper's value) |
|---|---|---|
| judgments-weakly-correlated | Reproduced | 0.267 (0.267) |
| fig2c-mcdlag-predicts-order | Reproduced | beta 0.994, R2 0.763 (1.02, 0.81) |
| suppfig2-rt-faster-causality | Reproduced | 0.111 s faster; not significant on log reaction times |
| epochs-kept | Reproduced | 99.9% (98.9%) |
| fig3b-no-mcdcorr-effect-order | Reproduced | p = 0.64 |
| fig3c-activity-predicts-causal-report | Reproduced | interaction p = 0.014 |
| fig3c-activity-not-predict-order-report | Reproduced, barely | p = 0.052 (0.90) |
| suppfig9-sensitivity | Reproduced | 22 of 22 combinations |
| fig2b-mcdcorr-predicts-causality | Partial | beta and R2 never both match |
| corr-better-predictor-than-lag | Partial | 0.169 (0.108), refitted time constants only |
| table1-time-constants | Partial | 98.7 / 69.5 / 991 ms (126 / 69 / 746) |
| fig3a-task-cluster | Partial | left 736–876, right 712–832 ms (260–1250, 540–1025) |
| suppfig5-cluster-without-removal | Partial | left 732–876, right 708–832 ms |
| fig3b-cluster-tracks-mcdcorr-causality | Partial | 1.82 fT, p = 0.049 (9.66) |
| cluster-no-mcdlag-effect | Partial | holds in causality blocks only |
| fig4b audio and visual localizers | Partial (2) | rho 0.26, 0.43 (0.15, 0.11) |
| fig4b-causality-mcda, -mcdv | Partial (2) | 0.19, 0.38 (0.14, 0.18) |
| fig4b-order-mcda, -mcdv | Partial (2) | 0.19, 0.39 (0.13, 0.16) |
| suppfig6-no-finger-effect | Not reproduced | finger p = 0.024, interaction p = 0.008 |
| fig3b-mcdcorr-by-task-interaction | Not reproduced | p = 0.23 |
| suppfig4-late-cluster | Not reproduced | present on both sides, but too short |
| suppfig4-late-cluster-no-behavior-link | Not reproduced | p = 0.047 and 0.009 |
| suppfig4-late-cluster-reaction-time | Not reproduced | p = 0.56 |
| fig4b-causality-mcdcorr, fig4b-order-mcdcorr | Not reproduced (2) | no significant cluster |
| fig4b-causality-no-mcdlag | Not reproduced | significant cluster, p = 0.003 |
| fig4b-order-mcdlag | Not reproduced | no significant cluster, p = 0.11 |
| suppfig7 (halves), suppfig8 (four sequences) | Not reproduced (2) | MCD_CORR not significant |
| fig3d-cluster-sources, suppfig4-late-cluster-sources, fig4c-unit-sources | Blocked, `not_runnable` (3) | need FreeSurfer |
| fig4c-mcdlag-no-source | Blocked, `methods_underspecified` | no test named |

**The MEG results depend on artifact cleaning.** My first full analysis trusted the dataset's EOG/ECG labels, which are wrong, so blinks stayed in the data. I fixed that before settling any outcome. Cluster lengths, the fig3c interaction and the significance of MCD_CORR all changed, so treat those outcomes as fragile. After the fix, Cb140229 still correlates 0.29 with the eye channel and Lb160367 0.25 with the heartbeat channel.

## 2. Dataset, assumptions and questions

**Critical dataset problems**
- **Mislabelled channels:** `EOG063` holds the heartbeat in all 11 participants who have these channels, `EOG062` holds the eye signal, and `ECG064` is never the clearest heartbeat.
- **Swapped names:** two of the six stimuli have exchanged names between the events files and the behavior file.
- **Duplicate recording:** `sub-Mp150285` run-05 is a byte-identical copy of run-03.

**Major**
- One temporal order block is missing for `sub-Jl150443`, and one block of behavior for `sub-Mm150194`.
- The analysis code the paper says is in the dataset isn't there.
- Sequence timings are not in the dataset.
- In `fig4.csv`, the MCD_LAG scores for causality blocks are copies of the localizer scores.

**Minor**
- Two participants have no EOG/ECG channels.
- Participant ages and sexes differ slightly from the paper.
- `fig3b.csv` does not give the printed slopes.

**Main assumptions**
- Time zero is the first sound or flash, with no baseline correction.
- Noisy sensors and ICA components are chosen automatically.
- Settings of the temporal response functions (TRFs), search bounds for the time constants, and the measure of cluster activity are my choices.

**Questions for the paper's authors**
- Was the 1 Hz high-pass applied to the evoked responses? Without it, the late clusters meet the paper's limits.
- Which sequence was each stimulus code in the model fit, and who is each row of Table 1? Swapping sequences 2 and 6 fits Table 1 much better.
- What were the TRF lags, penalty, scaling, unit of test and sensors?
- How was cluster activity measured, and which sensors and components were removed?
- Which tests were used for the late cluster against reaction time, and for the missing MCD_LAG source?

I asked a reader nothing.

## 3. Protocol points

1. **Auxiliary channels:** the protocol says to check metadata against the data but doesn't mention EOG/ECG channels. I added a check, and it changed results.
2. **Dependent claims:** it doesn't say what to do when a claim relies on a cluster that only partly reproduced. I used my own clusters and recorded that as a deviation.
3. **Many open settings:** running every reading (step 1.6) isn't feasible in combination for the TRFs. I varied one setting at a time from a stated base.
4. **Which outcome when readings differ:** some criteria accept a match under any reading, while step 1.6 wants one adopted reading. I followed the criterion where it was explicit, and otherwise used the base and marked it `assumed`.
5. **Preprocessing seeds:** five seeds are required, but rerunning ICA five times doesn't fit the time limit. ICA used one seed; the tests used five.
6. **Software outside PyPI:** there is no guidance for tools such as FreeSurfer. I used `not_runnable`.
7. **Mismatched names:** it's unclear whether names that differ between two files count as `critical` when neither can be shown wrong. I rated it critical.
8. **Abandoned analyses:** numbers from outside the notebook can't go in the record, so the effect of the first cleaning is described there without values.

## 4. Runtime and failures

- **Runtime:** the notebook takes 37 minutes, 16 of them streaming and cleaning, and needs about 10 GB of memory.
- **Failures:** one development run was killed, most likely for lack of memory, because I ran two heavy halves at once. The entry runs them one after the other and was not affected.
- **Time limit:** the final rerun, needed after small text and plot-title edits, ended at 04:30, past your 04:20 mark but before 05:05. No claim was left untested for lack of time.
