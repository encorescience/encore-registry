## Verifier report, round 1: isbell-2024 on ds005863 2.0.0

**Tally:** the claims file has 26 claims. My outcomes are 21 reproduced, 4 partially reproduced, 1 not reproduced and none blocked. They match the outcome table in cell 73.

### A. Outcomes

Cell numbers refer to `reproduce_isbell_2024.ipynb`. "Adopted" is a1, b1, S1.

| Claim | My outcome | Reason |
|---|---|---|
| osf-participants-link | partially_reproduced | All 86 are matched. Gender and age agree for all; education and SES agree for at least 96%. Only 74 of 75 usable visual recordings exist (cell 17), so one part of the criterion fails. |
| sample-characteristics | reproduced | n = 86, age 21.67, parent education 12.64, SES 4.86, all within tolerance (cell 19). |
| one-task-vs-both-tasks | reproduced | 24 vs 62; p = .145, .325, .513 and .342, none significant (cell 21). |
| mmn-amplitude | reproduced | -2.247 uV against -2.18 ± 0.22. Every reading and variant agrees (cell 25). |
| mmn-condition-amplitudes | reproduced | 0.699 and -1.547 uV, both within tolerance. S2 alone gives partial (cell 27). |
| p3b-amplitude | reproduced | 5.921 uV against 5.94 ± 0.59, n = 74. Every reading agrees (cell 29). |
| p3b-condition-amplitudes | reproduced | 6.126 and 12.046 uV, both within tolerance (cell 31). |
| artifact-free-trial-counts | reproduced | 189.0, 67.9, 148.7 and 33.3, all within tolerance. The a2 readings give partial (cell 33). |
| erp-data-quality | partially_reproduced | Four of six values are within tolerance. Visual aSMEs of 0.705 and 1.414 miss 0.87 and 1.75 (cell 35). Both score readings give partial. |
| dprime-performance | reproduced | 3.408. All eight d' readings lie between 3.41 and 3.67 (cell 37). |
| ses-measures-correlated | reproduced | r = .385, p = .0003; the tolerance band is .369 to .451 (cell 41). |
| p3b-parent-education-correlation | reproduced | r = .250, p = .032 (cell 43). S2 gives r = .181, p = .095, not reproduced; the claims file says S1 decides. |
| p3b-parent-education-step1 | reproduced | B = .210, p = .032 (cell 45). S2 gives partial. |
| p3b-parent-education-step2 | reproduced | B = .249, p = .022 (cell 47). S2 gives not reproduced. |
| p3b-subjective-ses-null | reproduced | B = -.177, p = .39 (cell 49). |
| mmn-parent-education-null | reproduced | p = .34 in Step 1 and .18 in Step 2 (cell 51). |
| mmn-subjective-ses-null | reproduced | B = .102, p = .28 (cell 53). |
| subjective-ses-erp-zero-order-null | reproduced | r = .063 and .019, neither significant (cell 55). |
| mmn-p3b-correlation | not_reproduced | r = -.229, p = .075, n = 61: outside tolerance and not significant (cell 57). See problem 1. |
| mmn-p3b-data-quality-correlation | partially_reproduced | r = .345, p = .006: significant, but just above the .341 upper bound (cell 59). The four extra seeds give .361 to .391. |
| ses-data-quality-null | reproduced | All four p values are at least .27 under both score readings (cell 61). |
| age-gender-null | reproduced | None is significant; the closest is age with P3b, p = .059 (cell 63). S2 gives partial (p = .029). |
| participant-education-null | reproduced | p = .97 and .21 (cell 65). |
| p3b-dprime-null | reproduced | r = -.020, p = .87 (cell 67). |
| ses-dprime-null | reproduced | p = .27 and .72 (cell 69). |
| robust-to-dprime-outlier | partially_reproduced | The lowest z is -2.1, so no participant is below -3.29. Effects are unchanged without the lowest scorer (cell 71). |

**Archive check.** No claim is treated as blocked. The API lists 2149 files, 114 auditory and 98 visual oddball recordings. sub-072 has auditory, flanker and visual search files but no visual oddball, as cell 8 says.

### B. Problems

1. **[affects a conclusion]** Cell 57, `mmn-p3b-correlation`. The outcome is right by the criterion, but it is weak evidence against the paper.
   - The critical |r| at n = 61 is about .252, so power to detect r = .26 is only about 53% (my calculation).
   - The paper's own amplitudes without the missing participant give r = -.2516, p = .0505, which also fails.
   - The `code` variant gives r = -.255, p = .047, which is reproduced.
   - The conclusion should call this a borderline miss with one recording missing, not a contradiction.

2. **[affects a conclusion]** Cells 43, 45 and 47, the headline P3b and parent education result. It holds in the paper's sample but not in the wider S2 sample (n = 86, p = .095 and .107). The adopted outcome stands, but this dependence on the sample must be stated.

3. **[affects a conclusion]** Cell 35, `erp-data-quality`. The visual aSMEs are about 16% low per participant (median ratios .845 and .842 in cell 23), and no cause is established.
   - The OSF scripts I read use the same window and the correct-trial bins.
   - In the paper's own table, P3b bSME over combined aSME is .88 where about 1 is expected, so its columns may not share one scoring.
   - The passband-edge filter closes part of the gap. The `code` variant with single-channel scoring is reproduced.

4. **[affects a conclusion]** Cells 59 and 71. Two other outcomes change under the scripts' own pipeline (`code`). `mmn-p3b-data-quality-correlation` becomes reproduced, and `robust-to-dprime-outlier` becomes not reproduced. The claims file makes the Methods version decide, so the outcomes stand, but the sensitivity should be reported.

5. **[does not affect a conclusion]** `claims_tests.table`, S2 rules. The comment says the paper states them, but two are the author's own.
   - `hit > 0.5` as "at or below chance" is not in the paper, which says only "participant performance".
   - Every aSME outlier is dropped, while the paper also required no discernible evoked potential.
   - S2 in cell 19 (n = 122) does not require a recording of the task.
   - These should be labelled as assumptions. S2 does not decide.

6. **[does not affect a conclusion]** `trial_mask`, cell 15. The rule excludes O1 for COCOA_072 in the visual task, although the Methods and the criterion say no visual channel of interest was excluded. In the auditory task it finds three channels (C4, O1, FC1), not the Methods' four. The `code4` and b2 results give the same amplitude outcomes.

7. **[does not affect a conclusion]** Cell 33. sub-114 keeps 93 auditory frequent trials, while the paper's minimum is 170. The SD is 14.7 against 5.19. Rejection differs for at least this participant, and the cause is not examined.

8. **[does not affect a conclusion]** `fit_ica` says "as pop_runica", but `fast_infomax` uses mne's learning rate and annealing step, as its own docstring admits. It is compared with mne on four recordings only and never with runica. All 588 seed fits converged, and no seed changed an outcome.

9. **[does not affect a conclusion]** Cell 5. The lag check is weak: the 5th to 95th percentile is about ±100 ms, and 13 recordings are not established. The per-participant amplitude correlations with the paper's table (r = .95 to .99, cell 23) are much better evidence of correct timing.

10. **[does not affect a conclusion]** Cell 71. The with/without comparison is run only under the adopted d' reading. The lowest z is reported for all eight readings, and none is below -3.29.

11. **[does not affect a conclusion]** Cell 15. The `filter` variant has 73 P3b participants instead of 74, with no explanation.

12. **[does not affect a conclusion]** Cell 63. Gender correlates with MMN bSME (r = -.262, p = .025). The paper reports -.15, not significant. The claims file excludes bSME from the outcome, but this should be mentioned beside "any outcomes of interest".

**Claims file.** I found no misreading of the paper that changes an outcome. The values I compared with Tables 1 to 3 and A to C agree, and the inconsistencies it lists for the .87 beta, the d' outlier and the t sign in Table B are real.

**Code checks that passed**
- **Synthetic inputs:** filter cutoffs, tone selection, practice removal, response times after the 20 ms shift, d' limits, the P3b window, artifact flags, component removal, pre-ICA cleaning, ICA separation, OLS, the R² change test and bSME all behaved as intended.
- **OSF scripts:** filter settings, artifact thresholds, P3b bins and the eye-component rule match.
- **Leakage and hard-coding:** there is no train/test split. The paper's amplitudes, SMEs and d' enter no outcome.

### C. What I could not check

- **EEG-derived numbers.** I did not download EEG or re-run the notebook. A saved per-participant table (amplitudes, trial counts, SMEs, d', SES) would let me recompute every test.
- **The missing P3b participant under `filter`.** Printing the ID and accepted trial counts would settle problem 11.
- **sub-114's lost trials.** Rejection counts by criterion and channel for each recording would show the cause.
- **The low visual aSME.** Single-channel aSMEs for Pz, P3 and P4 beside the paper's column would show whether the paper scored one channel.
- **The outlier change under `code`.** Printing the with/without table for that variant would show which effect crosses p = .05.
- **Tone selection and artifact channels.** The bin files and channel sheet are not on OSF, so a1 and b1 remain inferences, though the trial counts support a1.
- **ICA equivalence with EEGLAB.** A runica fit on a few recordings would be needed.
