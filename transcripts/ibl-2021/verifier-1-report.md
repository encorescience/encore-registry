**A. Outcomes** (39 claims in the claims file: the notebook tests 38 and treats 1 as blocked)

| Claim | Outcome | Reason |
|---|---|---|
| cohort-counts | not_reproduced | Cell 18 finds 178 mice started, 115 reached P1 and 79 reached P2. All three are outside tolerance (206±20.6, 140±14, 98±9.8). The dataset starts on 2019-06-11, so it holds only part of the cohort; the criterion still judges the claim on the counts. |
| fig2g-days-to-proficiency | partially_reproduced | Cell 21, main P1, reading B (n=84): mean 19.29, s.d. 11.95 and max 57 are in tolerance; min 4 is not (3±0.3). Under the pipeline variant (c) with reading B, all four are in tolerance (18.15, 11.53, 3, 54). |
| fig2g-days-differ-across-labs | not_reproduced | Cell 23: Kruskal-Wallis p=0.016 (needs <0.001). The Lab 6 IQR is 8.0 against 22±2.2. |
| fig2s1-trials-to-proficiency | partially_reproduced | Cell 25: the 7.4k figure gives 7338 (in tolerance). Reading B mean 11410 and s.d. 7941 are in tolerance. Min 1687 and max 36855 are out under every reading. |
| fig2h-proportion-learned-40-days | reproduced | Cell 27: 0.740 at day 40 (main), inside 0.8±0.08, and 1.0 at the last day. The variant gives 0.805. |
| fig2bc-threshold-bias-iqr | not_reproduced | Cell 30: no reading puts all eight bounds in tolerance. The bias bounds are clearly out (−10.0/6.7 early, about −8.9/7.8 late), and so is the early threshold 75th percentile (25.0 against 29±2.9). |
| fig2-abs-bias-threshold-during-training | reproduced | Cell 32, pooled reading: mean \|bias\| 9.54 and mean threshold 18.53 (or 18.18), both in tolerance. The criterion judges the means only. The s.d.s (7.5 against 12.1, 8.9 against 11.7) are far off. |
| fig2s2-variability-decreases | reproduced (fragile) | Cell 34, reading 2: means 80.89 → 85.45 and s.d. 17.33 → 9.11, all four in tolerance. The margin is thin (9.11 against a lower bound of 9.09) and only n=14 mice remain at day 40. Readings 1 and 3 fail on the s.d.s. |
| early-sessions-predict-slow-learners | blocked (methods_underspecified) | Cell 36: the readings disagree, as the criterion foresees. Bottom-quartile recall runs from 0.14–0.24 (two-class) to 0.43–0.52 (four-class, raw performances), and top-as-bottom from 0 to 0.19. |
| fig3c-easy-errors-basic | partially_reproduced | Cell 40: s.d. 3.82 is in tolerance. The mean 8.49 falls just outside 9.5±0.95 (the lower bound is 8.55). |
| fig3de-threshold-bias-basic | reproduced | Cell 42, reading 1 (over mice): threshold 14.05±3.90 and bias −0.33±8.11, all four in tolerance. |
| fig3cde-no-lab-difference-medians | reproduced | Cell 44: corrected p is 0.20 (performance), 0.53 (threshold) and 0.81 (bias), all ≥0.05. |
| fig3cde-no-lab-difference-variances | reproduced | Cell 46: corrected Levene p is 0.21, 0.32 and 0.21. |
| fig3s2a-trial-duration | not_reproduced | Cell 48: median 419 ms, just below 468±46.8 (lower bound 421.2). Kruskal-Wallis p=0.067 uncorrected and 0.13 corrected, so not <0.05 under either reading. |
| fig3s2b-trials-per-session | partially_reproduced | Cell 50: mean 707 is in tolerance; s.d. 195.7 is out (223±22.3). ANOVA p=1.05e-4 is not <1e-6. Every significant Tukey pair involves Lab 7, so the "one lab" part holds. |
| fig3f-classifier-chance-basic | reproduced | Cell 54: accuracy 0.144±0.065; the 2.5th percentile (0.029) is below the null mean (0.107). The notebook's chance level (0.107, 5 mice/lab) agrees with the paper's 0.11. |
| fig3f-positive-control | reproduced | Cell 58: the 2.5th percentile (0.257) is above the null (0.116). Off-diagonal confusion is 0.344 within a time zone and 0 across zones. |
| fig3s3-other-classifiers | blocked (too_large), but testable in part | Cell 60 times Logistic Regression at about 23 min for one seed and 2000 subsamples. It could have been run (see B2). |
| lab-link | reproduced | Cell 56: the 7 institutions map one to one onto Labs 1–7. The stored start hours do not show the time-zone offsets (NY minus Europe is −1 h), so they are local times labelled +00:00. This is reported, as the criterion asks. |
| fig3s1a-choice-consistency-basic | reproduced | Cell 64: p=0.45 (0.45–0.46 over seeds). The code variant gives p=0.39. |
| fig3s1bc-choice-consistency-full | not_reproduced | Cell 66: (b) p=0.024 fails; (c) p=0.14 passes. See B3. |
| fig3s4-looser-criterion | partially_reproduced | Cell 69: 92 mice (103 counting all) against 150±15. Trials per session differs (p_fdr 0.002), but so does trials per minute (0.002). The classifier is not above chance. |
| fig3s5-first-full-sessions | not_reproduced | Cell 72: uncorrected Kruskal-Wallis p<0.05 for all three thresholds (0.022, 0.045, 0.036) and for performance at 100% (0.0135). Under the code's Holm-Sidak variant all seven are ≥0.05. The classifier is not above chance under the claim's seed, but is under 1 of the 5 seeds. |
| fig3s5a-prior-used-from-first-sessions | reproduced | Cell 74: median paired difference (80:20 minus 20:80) 4.42 >0, Wilcoxon p=1.7e-13, 69 of 73 mice positive. |
| full-task-training-time | partially_reproduced | Cell 77 (n=61): mean days 29.89 and mean trials 19896 are in tolerance. Both s.d.s and all min/max values are out (max 64 days and 43500 trials against 81 and 61316). |
| fig4cd-biasshift-largest-at-zero | reproduced | Cell 79: mean shift at 0% is 28.50, and each of the 7 lab means is highest at 0%. |
| fig4de-biasshift-no-lab-difference | reproduced | Cell 81: F(6,54)=1.76, p=0.124. |
| fig4f-threshold-unchanged-by-block | reproduced | Cell 83: p=0.91. |
| fig4gh-lapses-change-with-block | partially_reproduced | Cell 85: both directions hold, but p=2.05e-6 (needs <1e-6) and p=2.07e-5 (needs <1e-7). |
| fig4i-bias-shifts-with-block | partially_reproduced | Cell 87: all 61 mice shift the expected way, p=1.1e-11. That is the smallest p this test can give with n=61, so the 1e-16 bound cannot be reached with this sample. |
| fig4fi-no-lab-difference | reproduced | Cell 89: all eight FDR-corrected p ≥0.097. |
| fig4j-classifier-chance-full | reproduced | Cell 91: 2.5th percentile 0.086, null mean 0.103. |
| fig5cf-glm-weights | reproduced | Cell 95, code sessions: rewarded 0.203/0.430 and unrewarded 0.299/0.441 are all in tolerance (0.299 barely). The 100% weight is >3 and the weights rise with contrast. Under sessions (b), full-task unrewarded (0.390) is out. |
| fig5dg-history-weights-higher-full | reproduced (code sessions) | Cell 97: t(70)=10.0 and 3.5, both p<0.001. Under the Methods reading (b), unrewarded gives t=1.0, p=0.31. |
| fig5s2-glm-accuracy | reproduced | Cell 99: accuracy 81.9 (basic) and 83.4 (full) under the legend reading; condition numbers 2.37 and 3.14, all in tolerance. |
| fig5s2-weights-similar-across-labs | not_reproduced | Cell 101: 6 of 19 tests have p<0.05 (10 of 19 under sessions b); more than two counts as not reproduced. |
| fig5s1b-win-stay-lose-switch | reproduced | Cell 105: both conditions hold in 0.59 of mice (basic) and 0.86 (full). |
| fig5s1c-updating-by-contrast | reproduced | Cell 107: after 0/6.25% against 100%, 9.91 > 5.42 (basic) and 9.29 > 6.59 (full). |
| session-end-criteria | not_reproduced | Cell 110: 6613 sessions against 10903±1090; median 15 and m.a.d. 13 extra trials are out of tolerance. Only the count of sessions meeting a criterion (5463) is in, and that is 83% of sessions against the paper's 51%. |

**B. Problems**

1. [does not affect a conclusion] Cells 3–18 and `ibl_behavior.py`: `PROJECT`, `CUTOFF_DATE` and `EXCLUDED_SESSION` are defined but never used. The 2 of 178 mice whose subject projects do not include ibl_neuropixel_brainwide_01 (cell 4) stay in every selection. The excluded session is not in the archive (I checked the asset paths), and the data already end on the cutoff date.
2. [affects a conclusion] Cell 60, fig3s3: "too_large" is overstated. Logistic Regression takes about 23 min for 2000 subsamples under the claim's own seed. Fewer subsamples, or `n_jobs` for the Random Forest, would also settle the 2.5th-percentile-versus-null rule. At least the Logistic Regression half was testable.
3. [affects a conclusion] Cell 66, fig3s1bc (b): the 50:50 block is dropped (`S2b` keeps prob_left 0.2 and 0.8 only) without saying so. The legend says "each stimulus and prior block", which allows including it, and p=0.024 is close enough to 0.05 that this choice could flip the outcome.
4. [affects a conclusion] Cell 34, fig2s2 reading 2: `perf_by_day(only_basic=True)` recounts training days over basic-only days. Cell 30 (fig2bc), which uses the same figure2af data, counts all days. The reproduction rests on this choice, on n=14 mice and on a 0.02 margin. The all-days count was not run.
5. [does not affect a conclusion] Cell 72, fig3s5: the variants the criterion asks to show were not run: the code's P1b (first biased session with status trained_1b), days 1–3 after P1b, and the classifier's days −1 to 3. The classifier's verdict also changes with the seed.
6. [does not affect a conclusion] `perf_by_day` and cell 30 use a pandas centred rolling median with `min_periods=1` and call it a "standard choice". The paper's code may filter differently at the series edges, which could move the per-day values near the ends of each series (fig2bc, fig2s2).
7. [does not affect a conclusion] Cell 103: the filter dropping signed contrasts with fewer than 100 trials pools both tasks; the criterion applies it after splitting by task.
8. [does not affect a conclusion] Cell 38: 2 complete-history mice with a P1 (84 in TT) drop out of S1 (82) without explanation, presumably because their P1 falls on a non-basic session.
9. [does not affect a conclusion] Cell 14: both copies of the duplicated CSHL_013/CSHL_015 recording are dropped. One of them belongs to a real mouse.
10. Checked and found correct: `gnb_loo_accuracy` matches scikit-learn's GaussianNB under leave-one-out exactly (0 mismatches over 20 synthetic sets). On random features, `lab_classifier` gives accuracy equal to the null (0.103 against 0.104). `psych_fit` recovers synthetic parameters (5, 15, .08, .12 → 5.2, 16.1, .07, .10). The choice sign (−1 = rightward) and the block sign conventions are consistent (cell 4, Figure 4 results).

**C. What I could not check**

- **Gaps in each mouse's history.** Whether the archive holds every session of a complete-history mouse (37 sessions per mouse here against about 53 in the paper) cannot be seen. An output of per-mouse date gaps between the first session and P1 would show it. This matters for all the days and trials claims and for fig2h.
- **Missing stimulus-onset times.** 257,021 trials (6%) have no stimOn time. They drop silently from trial durations and from the 1b reaction-time test. A table of missing stimOn by lab, within S1, would let me judge fig3s2a and the P1 1b level.
- **The P1 recomputation against the paper's status.** The paper's training-status labels are not in the dataset, so I could not check the recomputed P1 against them. The per-mouse P1 dates, and the count of mice whose recomputed P1 falls after their first biased session, would show the disagreement.
- **The 50:50 days in Figure 2 claims.** That basic-task days are the paper's 50:50 days rests on the claims-file answer. Every basic session has probabilityLeft values other than 0.5 (cell 13), and I could not check the answer against the paper's code.
- **Fitting details.** The paper's code is not available here, so I could not compare its random restarts and median-filter implementation. Showing the fig2bc and fig2s2 results under scipy's `medfilt` would have tested the second.
- **fig3s3.** Even a 200-subsample run of each classifier under the claim's seed would have given an outcome.
