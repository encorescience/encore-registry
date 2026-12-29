I've revised the attempt for verifier round 1. The entry re-ran cleanly (13.7 min, 0 check errors) and the conclusions match the new numbers. Nothing is committed.

**Changes to outcomes**
- **Four DFA claims changed to blocked (`methods_underspecified`):** dfa-orders-converge, dfa-largest-during-count, dfa-g-stronger-theta-right and rest-low-correlation-most-areas. The verifier pointed out (problem 2) that these were tested on the same DFA pipeline that blocked the other seven. That pipeline gives about 2 for white noise, where the paper says 0.5 means uncorrelated activity. All eleven DFA claims are now treated the same way, and their values are still printed and in the notes.
- **Seven DFA level claims kept as blocked, with the disagreement recorded.** The verifier would give not_reproduced. I kept the block because the protocol says a claim is blocked when the procedure's chance level is far from the paper's, even though the analysis ran. The notes now say the criterion would give not_reproduced if this pipeline were taken as the paper's.
- **No other outcome changed.** The counts are now 2 reproduced, 6 partially reproduced, 7 not reproduced and 11 blocked.

**Added or corrected**
- **Best-of-many readings (problem 5):** the PSD claims no longer take the best result over the method readings. Where the readings differ, one is adopted on grounds that don't depend on the outcome: 10 s Hamming segments (the paper's band edges are given to 0.1 Hz, and theta has no bin at 256 samples) and raw power. The outcome under every reading is printed.
  - Only count-psd-g-beta1 depends on this. It stays partially reproduced and marked assumed, and the notes say the support is weak.
  - The coherence claims and count-psd-b-theta keep the best over readings, because their criteria name their readings ("under one reading").
- **`site_rule` fix (problem 6):** it now returns not_reproduced when more than half of the sites show the effect but one changes significantly the other way, as the claims file says. No outcome moved.
- **Other fixes:**
  - The finding cell now reads `subject-info.csv` with the SHA-256 check.
  - The choice of the last minute of rest and the first minute of the task is now stated as an assumption.
- **Outputs the verifier asked for:**
  - DFA values with half-length windows and with the dataset's own group labels.
  - The B rest against G rest Mann-Whitney test for rest-dfa-b-theta.
  - The theta-beta correlation per group and state.
  - The label-grouping detail for count-coh-b-beta.
- **Questions for a reader** in the new file `questions/seleznov-2019.yaml`: the claims file's reading of the DFA step, which cannot give 0.5 for white noise, and the gap in the count-psd-g-theta2 criterion.
- **Round 1 recorded under `verifications`:** for each claim, whether the verifier agreed, its outcome and reason, and my response. Problems 6 to 9 aren't tied to one claim, so their replies are in the round's `reviewed` text.
- **Also updated:** the README, the notebook summary, the methods finding on DFA, and the runtime in `entry.yaml` (14 min).

**Not done, and why**
- physionet.org timed out from this runner throughout. I added a fallback in `eegmat.py` to PhysioNet's own open-data bucket on S3 (`physionet-open`), which serves the same version path. Both runs read from it, and every file was still checked against the version's SHA-256 list.
- The verifier's problem 7, that the surrogate validity test is lenient, is the claims file's own reading, so I kept it.
- No finding is rated critical, so there was no severity review.
