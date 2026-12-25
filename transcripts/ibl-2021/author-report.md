I've finished the attempt; the record is `attempts/ibl-2021-02.yaml` and the entry is `entries/ibl-2021`. The entry passes `check` and a clean run (`all`, 1736 s), and the handover package is built. Of 39 claims, 18 were reproduced, 14 partially reproduced and 6 not reproduced; 1 is blocked as too large. Nothing is committed.

I saw no earlier attempt's results. The claims file does mention attempt ibl-2021-01 twice: the lab-link claim says that attempt's author added it, and the file cites "answers of 2026-10-22". That reveals the earlier attempt's existence and some method choices, but no results.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| cohort-counts | not reproduced (178 / 115 / 79 mice against 206 / 140 / 98) |
| fig2g-days-to-proficiency | partially reproduced (mean 19.3, s.d. 12.0 and max 57 match; min 4 against 3) |
| fig2g-days-differ-across-labs | partially reproduced (p = 0.016, not < 0.001) |
| fig2s1-trials-to-proficiency | partially reproduced |
| fig2h-proportion-learned-40-days | reproduced (0.74) |
| fig2bc-threshold-bias-iqr | partially reproduced (4 of 8 bounds) |
| fig2-abs-bias-threshold-during-training | reproduced |
| fig2s2-variability-decreases | reproduced |
| early-sessions-predict-slow-learners | not reproduced |
| fig3c-easy-errors-basic | partially reproduced |
| fig3de-threshold-bias-basic | reproduced (rests on an assumption) |
| fig3cde-no-lab-difference-medians, -variances | reproduced |
| fig3s2a-trial-duration, fig3s2b-trials-per-session | partially reproduced |
| fig3f-classifier-chance-basic, fig3f-positive-control, lab-link | reproduced |
| fig3s3-other-classifiers | blocked, too_large (about 2.4 h for Logistic Regression and 23 h for Random Forest, timed in the notebook) |
| fig3s1a-choice-consistency-basic | reproduced |
| fig3s1bc-choice-consistency-full | partially reproduced (choice consistency p = 0.024) |
| fig3s4-looser-criterion | partially reproduced |
| fig3s5-first-full-sessions | not reproduced (4 of 7 Kruskal-Wallis p < 0.05) |
| fig3s5a-prior-used-from-first-sessions | reproduced |
| full-task-training-time | partially reproduced (means match, spread does not) |
| fig4cd, fig4de, fig4f, fig4fi, fig4j | reproduced |
| fig4gh-lapses-change-with-block, fig4i-bias-shifts-with-block | partially reproduced (directions hold, p bounds not reached with 61 mice) |
| fig5cf, fig5dg, fig5s2-glm-accuracy, fig5s1b, fig5s1c | reproduced |
| fig5s2-weights-similar-across-labs | not reproduced (6 of 19 tests p < 0.05) |
| session-end-criteria | not reproduced (6613 sessions against 10,903) |

**2. The dataset, assumptions and questions**

- **Same session under two mice (critical).** CSHL_013 and CSHL_015 each hold the session of 2019-07-15 16:59:43, with the same rig timestamp and identical trials. I left out both copies. A verifier still has to confirm the critical rating.
- **Missing early sessions (major).** There are no sessions before 2019-06-11. 40 of the 178 mice start mid-training, and the dataset holds 6615 sessions where the paper counts 10,903.
- **No training status (major).** The files don't record which mice and sessions reached proficiency. I recomputed it from the trials using the paper's criteria (Appendix 1).
- **Minor problems:**
  - `session_start_time` holds each rig's local time labelled UTC.
  - `probabilityLeft` in basic-task sessions is not a block probability.
  - Nine sessions have trial stop times that are not in seconds.
  - In 16 sessions the rig's session-end trial number falls beyond the last trial.
- **Assumption.** I used only the 138 mice whose history starts at the first training stage, because only for them is the proficiency session found the real first one. fig3de is marked `assumed: true` because with all mice it would be partially reproduced.
- **Question for the paper's authors** (a `methods_unavailable` finding): how was the slow-learner Random Forest decoder built? The paper describes it in one sentence and its repository has no code for it.
- I asked a reader no questions.

**3. Protocol gaps**

1. The claims file of a blind repeat carries the earlier author's link claim and "answers". I did nothing about it beyond reporting it here.
2. A `too_large` estimate has to come from the notebook, yet the protocol says not to run the computation. I timed a few subsamples in a notebook cell and extrapolated.
3. Running five seeds multiplies the cost of heavy random analyses, which is what made fig3s3 too large. The protocol doesn't allow checking seed sensitivity on a reduced run. I blocked the claim.
4. "Count each recording once" doesn't say which copy to keep when the subject is unknown. I left out both.
5. `measured` is defined only for when several readings match. When none did, I recorded the best-matching reading for fig2g and fig2s1, and the first-listed reading for the slow-learner claim; the notes say which.
6. `assumed` covers method choices, not a selection forced by missing data. I recorded the complete-history selection as a deviation and marked `assumed` only where it changed an outcome.
7. Many criteria define only "reproduced". I chose between partially and not reproduced using the protocol's general definitions.
8. The entry's README is part of the run hash, so editing it after a run forces another 30-minute run. Writing it before the first run would avoid that.

**4. Runtime and failures**

The session ran from 00:43 to 03:56 UTC. The notebook takes about 29 minutes, ten of them streaming the 6615 files. Three full runs passed, the last after cosmetic edits, with identical outputs apart from timing and a hash column. Nothing failed in the final runs. I developed against a cached pickle in `$TMPDIR`; the entry itself only streams.
