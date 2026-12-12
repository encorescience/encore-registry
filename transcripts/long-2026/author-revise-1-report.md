I've worked through all twelve points in the round-1 report. Five outcomes changed. Counts are now 30 reproduced, 9 partially reproduced, 10 not reproduced and 1 blocked; before they were 31, 10, 8 and 1. The entry re-ran cleanly with `tools/entry.py all` (0 errors, 1341 s, about 22 minutes), and every conclusion was checked against the new outputs. The handover package is rebuilt and nothing is committed.

**Outcome changes**

| Claim | Before | Now | Why |
|---|---|---|---|
| `survival-auc-predicts-latency-wt-males` | blocked | not reproduced | I implemented the paper's mixed-effects Cox model the way R's coxme fits it, and checked it on simulated data. The sex × genotype × AUC term has p = 0.20 to 0.89 across all four readings; the paper reports z = −3.03, p = 0.0024. |
| `supp11y-bb-…` | partially reproduced | not reproduced | The verifier was right: some WT regressions are significant (p = 0.034 and 0.0098), and the criterion has no partial clause. |
| `supp12a-e-rest-activity-decrease` | not reproduced | blocked (other) | The criterion says to block if the dataset marks rest otherwise. The paper's legend defines rest as side-by-side bouts of 30 s or more, which the dataset does mark. |
| `supp12f-m-assay-start-increase` | reproduced | not reproduced | Testing every sample, with the pre-start mean taken over every sample (0.0252), the last significant point is 73.0 s, outside 100 ± 10. Against the paper's 0.0237 it is 87.8 s. The old 100 s came from a 10-point constant. |
| `supp12o-r-tdtomato-…` | partially reproduced (assumed) | partially reproduced | Same outcome, no longer resting on an assumption (see below). |

`supp6g-l` stays reproduced, against the verifier's partial. One split rule matches the paper's trace counts exactly: a mount directly followed by an intromission and not directly preceded by one. It gives 26/3 and 16/3, and 237 and 247 without, against the legend's 233 and 244. Under that split the claim holds over both windows (p = 0.0072 and 2.4e-08). It is still marked as an assumption.

**Added or corrected**
- **tdTomato demodulation:** I fetched the paper's preprocessing code and replaced my lock-in with its exact method. A Delta F/F rebuilt from the two raw channels gives AG sniff peaks that correlate r = 0.993 with the stored dFF's. I also added stranger-rejection strikes, the legend's event set, as a variant: ratio 0.455 against the legend's counts.
- **Rest under the paper's definition:** PPT side-by-side bouts give 563 traces from 37 voles (paper: 560 from 37). The mixed-model decrease is p = 1e-21. The per-animal t test gives p = 0.054 on medians and 0.032 on AUC.
- **Count tests in `supp6` and `supp8`:** I added negative-binomial and permutation versions. Both outcomes stay not reproduced under the criterion's generalized Poisson GLM, and the notes say how fragile that is. The `supp8` count differences disappear in both added tests (p = 0.25 to 0.81). For `supp6`, the negative binomial GLM agrees (p = 0.031) and the permutation test does not (p = 0.083).
- **Smaller fixes:** the strike GLM is now labelled degenerate; the unused `pa_all` table is removed; the header table only says which claims are tested or blocked, and outcomes appear only in the summary.
- **Records:**
  - Three questions for a reader added to `questions/long-2026.yaml`: the chamber-transition filter (fig2i-k, with fig2l-n and supp9c-f), the definition of rest, and the tdTomato event set.
  - The round-1 verification is recorded in the attempt record.
  - The README, the record notes and deviations, the inputs and the `methods_unavailable` finding are updated.

**Not done**
- **Pooled-error post hocs and Markov intervention states (problems 8 and 9):** I left these unchanged. The verifier marked neither as affecting a conclusion, and the deviation already states the post hoc choice.
- **fig2i-k:** this stays not reproduced on the criterion's filter. The verifier agreed with that outcome; the question about the filter is now with a reader.
- **The coxme check:** it was not run against R, which isn't available here; this is stated in the notes.
- **Stray files:** the working tree has untracked dotfiles and directories (`.bashrc`, `.idea`, `scripts` and others) that I didn't create. I left them alone.
