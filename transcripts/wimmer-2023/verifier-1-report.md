**A. Outcomes** (34 claims in the claims file: 7 tested, 27 blocked)

| Claim | My outcome | Reason |
|---|---|---|
| beh-reward-stay | reproduced | Cell 17: raw-points reward coefficient 0.5315 [0.4205 0.6426], z = 9.38, against the paper's 0.536 ± 0.112. The z-scored variant is out of tolerance, but the criterion needs only one scaling. |
| beh-no-model-free-interaction | reproduced | Cell 21: interaction 0.0341, p = 0.308, which meets p ≥ 0.05. TOST reading (b) gives 0.0274, matching the paper's 0.027. |
| beh-rt-slower-different-start | reproduced | Cell 23: ±1 coding gives 0.0105 s [0.0032 0.0179], p = 0.005, inside 0.009 ± 0.0073. The log-RT variant is also positive (p = 0.028). |
| beh-option-regression | partially_reproduced | Cells 32–33: reward effect 0.5211, in tolerance; interaction p = 0.191. The correlation with w is r = 0.463, p = 0.023: positive and significant, but outside the stated tolerance of 0.663 ± 0.066. The criterion's conditions all pass, so I am applying the r tolerance on top of them. |
| beh-rl-model-comparison | reproduced | Cells 25–26, 28: model-based has the lowest summed BIC (3506.7). Its AIC (3221.6) is below the hybrid's (3229.6). Model-free fits worst. Fractions are 0.875, 0.792 and 0.792 (all > 0.75). All NLL, AIC and BIC values are in tolerance, and the result is unchanged with β bounded at 1000. |
| beh-memory-high | blocked (data_missing) | I confirmed it: the OSF `data/` folder holds only the 6 files read, and the trial table has no probe columns. The OpenNeuro 1.0.0 snapshot has no events files. |
| beh-world-change-cost | reproduced | Cell 35: reward × world change is −0.0471 (p = 0.020) under reading (a) and −0.0473 (p = 0.020) under (b). Both are negative and inside −0.0482 ± 0.0401. |
| beh-model-based-stable | partially_reproduced | Cell 37: the different-start reward × trial term has p = 0.666, so the absence holds. The same-start term is 0.0814, p = 0.0520, so the positive effect misses p < 0.05. One of the two holds, which the criterion calls partial. |
| dec-localizer-peak | blocked (data_missing) | Snapshot 1.0.0 (20 files, which I checked via the API) has one localizer `.meg4` of sub-231, 57.9% of its header size. The trigger channels (UPPT001/2) and ADC channels are cut, and there is no events file, so no onsets or labels exist. Even if they did, this is 1 of 24 participants and 63 sensors are missing. |
| dec-cross-task, dec-reactivation-vs-permuted, seq-planning-lags, seq-feedback-lags, plan-generalization, plan-generalization-other-world-null, plan-generalization-controls, plan-specific-to-forward, plan-not-memory-retrieval, plan-value, struct-backward-memory, fb-rarity-other-world, fb-rarity-current-world-null, fb-last-trial-control, fb-rarity-specificity, fb-rarity-vs-planning-replay, rl-replay-inverse-temperature, rl-replay-controls, double-dissociation, fb-no-reward-rpe, plan-chosen-vs-nonchosen, seq-across-period-correlation, beamforming-hippocampus, tf-replay-onset, rsa-position | blocked (data_missing) | The snapshot has no structure-learning or reward-learning MEG for anyone; I confirmed this via the API. The unpublished draft (modified 2023-03-28) adds only a `sub-207` directory, which is not in any snapshot. No part of these claims can be tested: every one needs planning, feedback, ITI or localizer MEG. The behavioural parts (rarity, value, RPE) are only regressors against sequenceness. |

No tested claim involves a decoding chance level.

**B. Problems**

1. [affects a conclusion] Cell 37, beh-model-based-stable. Trial number is z-scored across all trials pooled. Participants have 88, 100, 120 or 144 trials, and the SI says "All analyses were adjusted to account for the difference in total trials". The within-participant scaling reading was not run, and the deciding p is 0.0520. The same-start interaction (0.081) is also about a third of the paper's 0.234. The half-split β values the SI reports were not computed, so there is no check of scale.
2. [affects a conclusion] `bayesglm_logit`, used for the per-participant index in cell 33. As I recall arm's `bayesglm.fit` (I could not run arm here to confirm), it does not centre inputs. It divides the prior scale by the range for two-valued predictors, giving 2.5/2 = 1.25 for the ±1 codes. The helper keeps 2.5 for binary columns and centres all columns. That shrinkage difference feeds the r = 0.463 that falls outside tolerance.
3. [affects a conclusion] Cell 33. The sign of the "model-based index" was set by assumption to start-state change coding; same-start coding gives r = −0.463. The SI's own wording ("interaction between reward and start state change") supports the choice, but it is the only basis for a positive r.
4. [does not affect a conclusion] Cell 33. The option-interaction TOST uses only reading (a), giving 0.037, whereas cells 21 and 37 use (b). From the printed coefficient and SE, (b) gives about 0.05. The paper has 0.44, so neither matches. The TOST is not in the criterion.
5. [does not affect a conclusion] Cell 15. The deposited `ch1m`, `rew1m` and `shapechange` disagree with the recomputed history in 1.7–2.5% of trials, and the cause is never examined. Large effects are unaffected, but it could matter for the borderline p in item 1.
6. [does not affect a conclusion] Cells 25–28, `rl_fit`. Summed NLLs for all three models are about 6–8% below the paper's; this is unexplained but in tolerance. O6 start points use a single fixed grid; only the β bound was varied.
7. [does not affect a conclusion] Cell 35. The world-change models use uncorrelated random effects without first trying correlated ones (M5), and the notebook does not state this. Cell 32 does state it.
8. [does not affect a conclusion] `rl_negloglik`. Decaying the non-chosen start values of both shapes of the current world is an assumption about eq. 8; it is stated.

My synthetic checks passed:
- `build_trials` skips a missed trial correctly when setting `samestart`, `stay` and `prevrew`.
- `LogitGLMM` recovers simulated fixed effects within their standard errors.
- `tost_from_z` reproduces 0.0273.

I found no misreading of the paper in the claims file.

**C. What I could not check**

- Whether within-participant trial scaling changes the beh-model-based-stable p. Adding a fit with trial normalised per participant, plus the first-half and second-half reward β for each start condition, would settle it.
- Whether arm-faithful prior scaling changes r. Adding per-participant indices refit with prior scale 2.5/range on uncentred inputs, or arm itself via rpy2, and the resulting r would show it.
- The cause of the ~2% history mismatch. A table of mismatched trials showing whether a missed trial sits between them, and the cell 17 and 37 models refit on the deposited `rew1m` and `shapechange` columns, would show it.
- How sensitive r is to the notebook's own w. Printing r against the authors' OSF hybrid `weighting` as a reference would show this.
