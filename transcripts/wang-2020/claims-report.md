I wrote `claims/wang-2020.yaml` with 61 claims, and the checker reports 0 problems (61 quotes and 56 statistical values checked). Nothing was committed.

**Text read:** the version of record (PMC7343391), including the Methods and the legends of all figures and figure supplements. No PDF was supplied, so I saw no figures. The paper links no code. On Dryad I read only the title, abstract and usage notes.

**Counts:** all 61 claims have a quote and a criterion, 37 have statistics, and 7 have expected values. Methods shared by several claims (S1 to S10) are in the opening comment, and the criteria cite them by label.

**Details the paper leaves open, with the readings named**

*Behavior*
- **Trials to reverse choice:** "first 60" counts all trials (Results) or reversing-stimulus trials (Methods); the two passages disagree.
- **Psychometric fit:** the x axis is log SF or SF.
- **Trials per block:** the session's last, unswitched block is counted or not.
- **Right choice bias:** the baseline comes from the same period or whole blocks, and the trials from the matching block type or both.
- **Response latency (Figure 4):** all or correct trials, averaged by mean or median. The ANOVA factors are not stated; I read them as treatment by period.
- **Non-reversing correct rate (Figure 4, figure supplement 3):** all trials pooled, or each period tested apart.
- **Low against high SF performance (Figure 3, figure supplement 3):** the psychometric-fit trials or all trials.

*Models*
- **Cross-validated likelihood:** mean log-likelihood per trial, or its exponential.
- **Decision criterion at session start (all-trial fits):** 0, or the value giving 70% correct.
- **Reinforcement learning model, starting values:** both 0, or set to match the criterion rule. The text is silent, so these readings are mine.
- **Decision criterion curves:** block types aligned by sign or kept apart. For the switching-period ANOVA, the effect judged is treatment or its interaction with trial.

*Neurons*
- **Decoder z-scoring:** over all four conditions, or only the condition decoded.
- **Previous-stimulus decoding after stimulus onset (Figure 6G and 6H):** the window ends at the Go signal or at the end of the analysis.

**Criteria that rest on my own rule:** the paper gives no measure or test for some findings, and those criteria say so. They are parameter recovery, "similar" strategies in the recorded mice, rising choice accuracy, "around" port entry, "mostly" and "most" bins, and the non-reversing stimulus effect.

**Missing from the paper as supplied**
- **Source data files:** these hold the "complete statistics" and were not supplied. Some claims therefore have no p-value, such as the control-mouse, hemisphere and decision criterion results.
- **Figure 2D:** it has no claim, because no sentence says which parameters differ between periods.
- **Hemisphere labels:** three claims need the recorded hemisphere, which the archive's usage notes do not mention.
- **CNO test on firing rates:** the usage notes do not mention these recordings either.
