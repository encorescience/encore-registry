`claims/wang-2020.yaml` is ready for an attempt. I checked every claim and the shared methods in the header against the full text, corrected what the paper contradicts, and added the `checks` entry with `ready: true`.

**Checker, after the edits:** `claims/wang-2020.yaml: 61 claims, 61 quotes, 52 statistical values, 0 problems`. There were 56 statistical values before; I removed four.

**Changes**
- **Header S7 (reinforcement learning model start):** the 0.5 midpoint in reading (b) is now marked as this file's choice. A correct rate for the reversing stimulus fixes only the difference between the two values.
- **Header S9 (neurons):** it now says that trials are pooled over a unit's tracked sessions, which the paper implies but does not state.
- **`fig1g-both-stimuli-influenced`:** "choices" is now "performance", the paper's word. The criterion says its direction comes from Figure 1H, because the quoted sentence gives none.
- **`fig3s4to6-parameter-recovery`:** the 75% and one-half cuts are marked as this file's, not the paper's.
- **`fig4s3-m2-no-general-deficit`:** the number of trials per block now uses the last-block readings of `fig1e-trials-per-block`.
- **`fig5s6ab-correlation-all-bins`, `fig6c-choice-switching-around-onset`, `fig6f-history-switching-entry-and-go`, `fig6gh-history-correct-over-wrong-late`:** I removed the recorded p < 0.05. The legends use it only to mark time bins, so it is a threshold, not a result. The criteria still use it.

No main finding lacks a claim, and no claim comes from outside this paper. No claim id changed.

**Still open**
- **Not supplied:** there were no figures or source data files. Results shown only there could not be checked, such as Figure 2D, the marked bins in Figure 6C to 6H, and several supplement p-values.
- **Methods the text leaves open:** these are the trial count in the reversal fit, the x scale of the psychometric fit, the likelihood scale, the reinforcement learning start values, the bias baseline, and the trials used for z-scoring. The file names readings for each.
- **Findings without a test in the paper:** `fig3s3`, `fig3s4to6`, `fig5s2`, `fig6ce` and `fig6fh` rest on measures or cuts chosen in this file. So do parts of `fig4h` and `fig6gh`.
- **`fig3s1g-model4-wins-all-trials`:** it is judged on the count of mice alone, while the paper also weighs a model comparison shown only in the figure. The criterion has that comparison reported beside it.

Nothing was committed or pushed.
