**A. Outcomes**

| Claim | Outcome | Reason |
|---|---|---|
| behavior-reaction-times | reproduced | Cell 15: the medians are 334.6 ms (auditory) and 437.8 ms (visual) under reading (a), and 330.1 and 443.2 ms under (b). All are within tolerance. The data cover only the 83 recording sessions of 16 MST mice. |
| behavior-lateralized-licks | not_reproduced | Cell 17: no reading gets both values within tolerance. The visual spout error is 16.0 to 28.4% against 10.5 ± 1.05, and the auditory spout error is 11.9 to 22.5% against 14.9 ± 1.49. Reading (c) cannot be run because there are no psychometric sessions. |
| fig1a-performance-increases-with-change | blocked (data_missing) | Cell 9 finds no MST session with more than two levels of change. The archive confirms this: the authors' deposited `PsychometricCurves_V1PPC_Inhibition.m` loads a `BehaviorConflict` experiment, and that folder is not in the archive. |
| fig1e-more-responsive-in-trained | partially_reproduced | Cell 19, reading (a) with r = 1: visual MST 29.7%, auditory NE 31.3% and auditory MST 39.5% are within tolerance. Visual NE is 5.6% against 5 ± 0.5, just outside. The visual increase holds, which is the criterion's partial clause. |
| fig1e-chi2-tests | reproduced | Cell 21, reading (a) with r = 1: visual increase p < 0.001, visual decrease p = 0.002, auditory increase p = 0.028, all with MST higher; auditory decrease p = 0.93. This holds only at r = 1. At r = 0.707 the auditory increase has p = 0.16. |
| fig1f-modulation-amplitude | reproduced | Cell 23: in all four sets, under every reading, MST is further from zero than NE. The NE visual-decrease sets hold only 2 to 4 neurons. |
| fig2-no-laterality | partially_reproduced | Cell 25: the laterality test holds, with BF 0.37 to 0.55 (paired, r = 1: 0.368, within 0.35 ± 0.035). Only 5 of the 6 required chi-square results hold: auditory increase in the auditory-contralateral group has p = 0.63 (r = 0.707) or 0.23 (r = 1), where the paper has 0.018. The criterion defines no partial outcome; I chose partial over not reproduced. |
| fig3-encoding-model-fit, fig3d-variance-by-predictor, fig3e-mixed-selectivity, fig3h-joint-encoding-above-chance | blocked (too_large) | Cell 35 estimates 51 min for one seed and 4.2 h for five. |
| fig4-decoding-sessions, fig4i-decision-before-response | blocked (too_large) | Cell 35 estimates 21 h, dominated by 300 permutations. |
| table1-decoding-accuracy | blocked (too_large), partly testable | The observed medians need no permutations (see B10). |
| fig5-tca-components | not_reproduced | Cell 33: at the claim's seed, no decomposition × "expressed" reading meets the criterion. Visual components appear in only 25 to 33% of sessions. The nonnegative fit passes on 1 or 2 of 5 seeds, so the result is unstable and near the threshold. |
| fig6-ppc-silencing-effective | blocked (data_missing), partly testable | Cell 35: the 4 PPC photostimulation sessions hold 40 good PPC units and 76 good V1 units. The paper's counts (95/39) cannot be matched. The waveform, depth and V1 parts could be tested on these units. |
| fig7a-v1-inactivation-impairs-vision | partially_reproduced | Cell 27: visual d' falls under every reading (BF 303 to 33,000). The auditory BFs stay below 3 only with ML fitting at r = 1 (2.63 and 0.23); they are 3.13 with ML at r = 0.707 and 4.67/3.99 with least squares. Threshold Cohen's d is 1.232 (in 1.162 ± 0.116), but maximal is 0.942 against 1.251 ± 0.125. The notebook used 25 sessions; the paper used 19. |
| fig7a-ppc-inactivation-no-effect, fig7d-reaction-times-unchanged, fig7f-no-relation-to-criterion, fig8-psychometric-unaffected, fig9d-h-history-not-ppc-dependent, fig10-conflict-choice-unchanged | blocked (data_missing) | The archive has 4 PPC photostimulation sessions with 128 photostimulated trials, against the paper's 15 sessions (1650 photostimulated hits in Fig 7D alone) and 9 psychometric sessions. The deposited script draws these sessions from `BehaviorConflict`, which is absent. With n = 4 sessions, a claim of absence would pass trivially. |
| fig9b-history-predicts-choice | not_reproduced | Cell 29: the sensory-history model has BF 0.26 to 0.99 on every seed and reading. All five Cohen's d values are outside tolerance (sensory evidence 2.57 to 3.03 against 4.25; choice history 0.53 to 0.88 against 3.51). The run used 18,016 trials from 16 animals against the paper's 58,652 from 17, and the fit itself is unverified (B3). |
| fig9c-choice-weights | reproduced | Cell 31: all six sign checks pass, and the sensory-history weights are all negative (−0.007 to −0.047). The caveat in B3 applies. |

**B. Problems**

1. [affects a conclusion] Cell 27, V1 session selection. It uses `PhotostimArea=="V1"`, light onset under 50 ms, and drops sessions that fail the performance criteria. The authors' deposited `PsychometricCurves_V1PPC_Inhibition.m` selects differently:
   - `UseOpto==1` and `Photostimpower >= 2` mW;
   - drops trials with `PostChangeOptoStart > 0`;
   - keeps sessions with `PostChangeOptoStart==0` trials;
   - needs more than 30 trials per condition;
   - applies no performance exclusion at this step;
   - sets 0 or 1 response rates to 1/50 before fitting.
   
   The notebook gets 25 sessions against the paper's 19. The auditory-threshold BF sits on either side of 3 depending on the reading, so the selection can change this claim's outcome.
2. [affects a conclusion] Cell 27, unexamined fits. Some fitted auditory d' values reach 8.21. These are outlier fits that widen the auditory differences and so lower the BFs, and they are not inspected.
3. [affects a conclusion] Cells 1, 29 and 31, the choice model may not be the stated model. Cell 1 sets `warnings.filterwarnings("ignore")`, which hides any convergence warnings from saga (`max_iter=300`, `tol=1e-3`). The scikit-learn version is never printed. In scikit-learn before 1.8, `l1_ratio` is ignored unless `penalty="elasticnet"` is set, so the model may be a plain L2 fit and not the stated elastic net.
4. [affects a conclusion] Cells 0 and 29, data subset not stated. The archive holds about 31% of the paper's choice-model trials. The notebook never states this next to the fig9b result, and the shortfall alone could account for the smaller Cohen's d values.
5. [affects a conclusion] Cell 29, penalty selection. Under reading (a), several animals fall back to null-level accuracy: for 2003, 2011 and 2013, models 2 to 5 match model 1 exactly. With only 3 folds, the standard errors that drive the choice are very noisy.
6. [does not affect a conclusion] Cell 0 says the dataset "holds no behaviour-only sessions". In fact 92 of 186 sessions have no spike data, and these are loaded. What is missing is the `BehaviorConflict` experiment.
7. [does not affect a conclusion] Cell 11, unit counts. 428 MST and 214 NE units, against 453 and 218. The session and mouse counts match the paper exactly (22 + 10 = 32 sessions, 11 + 3 = 14 mice), but the unit shortfall is not explained. It may also explain why TCA has 12 sessions where Fig 4 has 14.
8. [does not affect a conclusion] `lohuis.bf_ttest_t` with `alternative="less"` returns exactly 0 at t = 2.5, n = 300 (underflow). Only "greater" is used, through `t_crit_one_sided`. I checked the function on synthetic inputs: the two-sided and one-sided factors match direct noncentral-t integration (for example 1.2059 at t = 2, n = 20). `adc2_probs` rows sum to 1, and `fit_adc2` recovers its parameters from simulated counts.
9. [does not affect a conclusion] Cell 15, reaction times. The minimum reaction time over responses is 0.0 ms, and these trials are not examined. The medians are robust to them.
10. [affects a conclusion] Cells 34 and 35, blocks. The blocks of table1-decoding-accuracy and part of fig6 are broader than needed. Observed 5 × 5 cross-validated accuracies cost about 3.5 s per session and contrast, roughly 4 min in total. The fig6 waveform, depth and V1 parts could run on the 40 PPC and 76 V1 units.
11. [does not affect a conclusion] Cell 33, rank of labels. A component's label comes from its highest AUC of three, and only that one is tested at p < 0.05. This follows the paper's Methods.

**C. What I could not check**

- **Choice-model fit (fig9b, fig9c):** whether the elastic net was in effect and whether saga converged. Printing `sklearn.__version__` and the convergence-warning count would settle it.
- **V1 light timing (fig7a-v1):** whether the early V1 trials last until the choice, as the paper's protocol requires. Two additions would settle it:
  - `optoEnd − optoStart` for the selected trials;
  - `Photostimpower` and `PostChangeOptoStart` per session.
  Rerunning the fits under the deposited script's filter would show whether the 19-session set comes out.
- **Outlier fits (fig7a-v1):** the per-session d' table for ML and least squares, with the `fit_adc2` convergence status.
- **Undocumented sessions (fig1a):** which mice the 24 "other" sessions with 4 levels belong to (cell 3). Printing a crosstab of mouse against number of levels would show whether any trained-mouse psychometric data exist.
- **Unit shortfall:** the cause of 428 against 453 units. The per-session unit counts, and the count when presence bins span `t_start`–`t_stop` instead of the trial span, would show it.
- **Runtime:** the notebook's total runtime, to judge whether one seed of the encoding model (about 51 min) would have fitted the time limit.
