I finished steps 1 to 5 of the Author section and built the handover (step 6). The entry is `entries/ihmig-2020/` with `reproduce_ihmig_2020.ipynb` and `spider.py`, and the record is `attempts/ihmig-2020-01.yaml`. `entry.py all` passed: 0 check errors, and the notebook ran cleanly in 30 min (1807 s). Its outputs match my development run number for number. Nothing was committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| records-57 | reproduced |
| table1-clip-based-observations | reproduced (assumed rest) |
| table1-subject-based-observations | reproduced (assumed rest) |
| relevant-features | partially reproduced (3 of 5 settings) |
| table5-hr1-two-level | partially reproduced (accuracy 81.8%, kappa 0.636) |
| table5-eda2-two-level | not reproduced (72.4% against 85.3%) |
| table5-hr2-three-level | not reproduced (51.0% against 72.3%) |
| table3-hr1-60s-bagged | reproduced (85.5% against 90.9%) |
| table3-hr2-60s-bagged | reproduced, sensitive to the seed (83.0% against 89.5%) |
| table3-hr1-60s-svm | partially reproduced (THR 71.4% against 84.2%) |
| fig6-roc-eda2, fig7-roc-hr2 | not reproduced (AUC 0.70 to 0.82 against 0.86 to 0.93) |
| table1-sb-observations, the two SB claims of Table 5, the four SB claims of Table 4, sb-comparable-to-hr | blocked: data_missing (no arousal ratings) |
| kappa-bands, two-level-above-three-level, literature-comparison | blocked: data_missing (they depend on SB claims) |
| bagged-trees-most-suitable | blocked: data_missing (Bagged Trees is best in 1 of the 3 settings I could run; with the 2 SB settings the total could be 1, 2 or 3 of 5, so the criterion cannot be decided) |
| online-playback | blocked: not_runnable (the authors' application is not published) |

Every classification outcome is marked `assumed: true` because of the rest-phase assumption below.

## 2. Dataset, assumptions and questions

**What the dataset holds.** There are 57 records (groups 2, 3 and 4 with 20, 18 and 19 subjects), each with 16 clips and a demo clip. Record lengths have a median of 37.4 min. The sample rate is about 100 Hz and the value ranges match the documentation.

**Problems found, recorded as findings with their notebook cells:**
- **Arousal ratings missing (major).** The ratings the SB labels need are not in any file.
- **Wrong rest phase (major).** The paper takes its 'low' class and baselines from the rest of the biofeedback training session, a week before exposure. That session is not in the files. The trigger labelled `BIOFEEDBACK-REST` is the closing rest of the exposure session: it starts 83 to 235 s after the last clip, in the same continuous recording.
- **Rest missing or cut short (minor).** VP26 has no rest trigger. VP03 and VP08 end before their rest phase ends.
- **File lengths differ (minor).** The three files of a record have different row counts. VP70's ECG file has 7% fewer samples than its other two files, and VP41's GSR file has a 180 s gap.
- **Timestamp format (minor).** Milliseconds are not zero-padded, so read as decimals the times run backwards.
- **Undocumented triggers (minor).** `BIOFEEDBACK-OXYGEN-TRAININGS` and `BIOFEEDBACK-HRV-TRAININGS` are not described anywhere.

**Clock check.** Pooled over subjects, the skin-conductance response peaks 2 s after clip onset, which is consistent with a shared clock. It is not established per subject: only 18 of 57 subjects peak within 3 s.

**Assumption.** The low class and baselines come from the labelled rest, the only rest in the files. VP26 is left out, so 56 subjects are used.

**Questions for the paper's authors** (recorded as a `methods_unavailable` finding):
- Which rest gave the low class and the baselines?
- How were windows placed?
- Were folds drawn over windows or over subjects?
- What do "subspace dimension = 1" and the learning rate mean for the Bagged Trees?
- How is x-hat defined in NFD and NSD?
- Is the HR series beat-to-beat or resampled?

A separate `paper_inconsistency` finding covers the 0.1 to 24 Hz respiration band-pass, the NN50 equation against its wording, and the learning rate.

**Questions to a reader:** none. I found no misreading in the claims file.

## 3. Protocol gaps

1. **No rule for an undecided criterion when part of the data is missing.** bagged-trees-most-suitable and relevant-features count over five settings, and two need the missing ratings. I tested both on the three available settings. Where the result on three cannot decide the outcome (bagged-trees), I blocked it as data_missing and gave the numbers in the notes. Where part of the outcome is fixed anyway (relevant-features, whose respiration condition already fails), I recorded partially reproduced.
2. **Running every reading and five seeds can exceed the time limit.** Each feature selection takes 6 to 13 min. I ran it under the adopted reading and the claim's seed only, and recorded that as a deviation. Its sensitivity to the seed is unknown.
3. **A 24 to 48 way reading grid plus a "match under any combination" rule.** The claims file's rule lets a claim pass under any one combination. The protocol does not say how to weigh the chance of that happening when there are so many combinations. I applied the rule as written and also reported the adopted reading and the full ranges.
4. **"Blocked for the same reason" for dependent claims throws away partial numbers.** I blocked kappa-bands and two-level-above-three-level and put the available numbers in their notes.
5. **Wrong label or wrong paper?** The protocol does not say how to classify a finding when either the data's label or the paper's description could be the wrong one, as with the rest phase. I recorded it as data_missing (major) and also asked the authors.

## 4. Runtime and failures

The run took about 2 h 20 min (00:58 to 03:14 UTC). The notebook takes 30 min with a peak memory of 1.3 GB. One 30-minute development run was lost: QDA hit a singular covariance and nbconvert saved no output. I fixed it with a 1e-4 ridge and re-ran with `--allow-errors`. A second run found a bug where the feature readings were not passed through, so every combination was identical; I fixed and re-ran it. Nothing else failed.
