# Singh, Richardson, Narayanan & Cavanagh (2018) from OpenNeuro ds003509

Tests the findings of [Singh et al. (2018)](https://doi.org/10.1016/j.neuropsychologia.2018.05.020) on
[ds003509](https://openneuro.org/datasets/ds003509/versions/1.1.0), version 1.1.0: EEG of 28 patients with
Parkinson's disease, ON and OFF medication, and 28 controls in a Simon conflict task. Resting EEG (50 of the 56
people) and demographics come from [ds003490](https://openneuro.org/datasets/ds003490/versions/1.1.0), version
1.1.0.

| Claim | Statement | Outcome |
|---|---|---|
| `link-rest-participants` | The participants of ds003490, which holds resting EEG and a table of demographics, are those of ds003509 with the same Original_ID. | Reproduced |
| `table1-groups-matched` | PD patients and controls did not differ in age, years of education, parents' education, MMSE or premorbid intelligence (NAART). | Reproduced |
| `table1-bdi-higher-in-pd` | Depression scores (BDI) were higher in PD patients than in controls (7.7 against 4.9), the only measure of Table 1 on which the groups differed. | Reproduced |
| `fig1b-rt-conflict` | Responses were slower on incongruent than on congruent trials in both groups, a main effect of conflict on reaction time. | Reproduced |
| `fig1b-rt-no-group-effect` | Reaction times did not differ between PD and controls, and the slowing on incongruent trials did not interact with group. | Reproduced |
| `fig1c-error-rates-similar` | Error rates were similar in controls and PD (5.6 ± 0.5% against 6.3 ± 0.8%). | Reproduced |
| `fig1d-post-error-slowing` | Both groups responded more slowly on correct trials after an error than on correct trials after a correct response. | Reproduced |
| `fig1d-post-error-no-group-effect` | Post-error slowing did not differ between PD and controls, and there was no group effect on these reaction times. | Reproduced |
| `rt-no-prior-congruency-effect` | The congruency of the previous trial had no effect on the reaction time of the current trial (the Gratton effect), and did not interact with PD. | Partially reproduced |
| `fig2a-rest-theta-no-difference` | At rest, theta power (4 to 8 Hz) at Cz did not differ between PD and controls. | Reproduced |
| `fig2a-rest-alpha-higher-in-pd` | At rest, alpha power (9 to 12 Hz) at Cz was higher in PD than in controls. | Not reproduced |
| `fig2b-baseline-theta-no-difference` | In the 500 ms before the cue, theta power at Cz did not differ between PD and controls. | Reproduced |
| `fig2b-baseline-alpha-differs` | In the 500 ms before the cue, alpha power at Cz differed between PD and controls, in the same direction as at rest (higher in PD). | Reproduced |
| `fig3c-cue-erp-no-effects` | The cue-locked ERP at Cz (P2 at 195 ms minus N2 at 315 ms) showed no effect of conflict, no effect of group and no interaction. | Reproduced |
| `fig3f-cue-theta-alpha-attenuated` | PD patients had less cue-triggered theta (4 to 8 Hz) and alpha (9 to 12 Hz) power at Cz than controls, over congruent and incongruent cues together. | Reproduced |
| `fig3gh-cue-conflict-theta-both-groups` | Within each group, theta power after the cue was higher on incongruent than on congruent trials. | Reproduced |
| `fig3j-cue-conflict-theta` | Theta power at Cz 400 to 500 ms after the cue was higher on incongruent than on congruent trials, a main effect of conflict. | Reproduced |
| `fig3j-cue-theta-lower-in-pd` | Theta power at Cz 400 to 500 ms after the cue was lower in PD than in controls on both trial types, a main effect of group. | Reproduced |
| `fig3ij-cue-conflict-no-interaction` | Conflict-related theta after the cue did not differ between PD and controls. | Reproduced |
| `fig3m-cue-conflict-topography` | The scalp topography of cue-related conflict theta was similar in the two groups, with few differences, over para-median leads. | Reproduced |
| `fig4c-response-erp-conflict` | The response-locked ERP at Cz (peak at -55 ms minus trough at 15 ms) on correct trials showed a main effect of conflict at the edge of significance (p = 0.051). | Not reproduced |
| `fig4c-response-erp-no-group-effect` | The response-locked ERP on correct trials did not differ between PD and controls, and its conflict effect did not interact with group. | Reproduced |
| `fig4f-response-theta-alpha-attenuated` | PD patients had less theta and alpha power around correct responses at Cz than controls. | Reproduced |
| `fig4gh-response-conflict-controls-only` | Conflict-related activity around the response, higher for incongruent than congruent trials in theta, was significant in controls but not in PD. | Partially reproduced |
| `fig4i-response-conflict-no-cluster` | In the full time-frequency map, the difference between groups in response conflict did not reach cluster-corrected significance. | Reproduced |
| `fig4j-response-conflict-theta` | Theta power at Cz from -200 to 50 ms around correct responses was higher on incongruent than on congruent trials, a main effect of conflict. | Reproduced |
| `fig4j-response-theta-lower-in-pd` | Theta power at Cz around correct responses was lower in PD than in controls, a main effect of group. | Reproduced |
| `fig4j-response-conflict-interaction` | The increase of theta with response conflict was smaller in PD than in controls, a significant interaction of conflict and group. | Reproduced |
| `fig4m-response-conflict-topography` | Response-conflict theta had a similar mid-frontal topography in both groups, more constrained in PD, and differed between groups over midline and right centro-frontal electrodes. | Not reproduced |
| `fig5c-error-erp` | The response-locked ERP at Cz (peak at -55 ms minus trough at 25 ms) differed between error and correct responses, with no other effect. | Partially reproduced |
| `fig5d-error-correct-theta-alpha-attenuated` | PD patients had less theta and alpha power than controls around responses, over correct and error responses together. | Reproduced |
| `fig5f-error-theta` | Theta power at Cz from -200 to 50 ms around the response differed between error and correct responses, a main effect of errors. | Reproduced |
| `fig5f-error-theta-lower-in-pd` | Theta power around error and correct responses was lower in PD than in controls, a main effect of group. | Reproduced |
| `fig5ef-error-no-interaction` | Error-specific activity (error minus correct) did not differ between PD and controls, in the theta region or in the full map. | Not reproduced |
| `fig5g-error-topography` | The scalp topography of error-related theta showed few consistent differences between controls and PD. | Reproduced |
| `fig6c-post-error-erp` | The response-locked ERP at Cz differed between post-error and post-correct trials, with no effect of group and no interaction. | Partially reproduced |
| `fig6e-post-error-theta` | Theta power at Cz from -200 to 50 ms around the response differed between post-error and post-correct trials, a main effect of post-error trials. | Reproduced |
| `fig6e-post-error-theta-lower-in-pd` | Theta power around the response on post-error and post-correct trials was lower in PD than in controls, a main effect of group. | Reproduced |
| `fig6e-post-error-interaction` | The change of theta on post-error against post-correct trials was attenuated in PD relative to controls, a significant interaction. | Reproduced |
| `fig6f-post-error-topography` | The difference between groups in post-error theta had a central scalp topography. | Partially reproduced |
| `fig6g-post-error-theta-disease-duration` | In PD patients ON medication, the difference in theta power between post-error and post-correct trials correlated positively with disease duration (rho = 0.4). | Not reproduced |
| `fig7-off-group-effects` | PD patients OFF medication also had different, attenuated theta power from controls in all four contrasts (cue conflict, response conflict, error, post-error). | Reproduced |
| `fig7-off-condition-effects` | With PD patients OFF medication and controls, theta power showed a main effect of condition for cue conflict, response conflict and errors, but not for post-error trials. | Partially reproduced |
| `fig7-off-interactions` | OFF medication, the group by condition interaction was significant for cue conflict and for response conflict, and not for errors or post-error trials. | Reproduced |
| `fig8abc-no-medication-effect` | Theta power in the cue conflict, response conflict and error contrasts did not differ between PD patients ON and OFF medication. | Reproduced |
| `fig8abc-condition-effects` | Across PD patients ON and OFF medication, theta power showed a main effect of condition for cue conflict and response conflict, but not for the error contrast. | Reproduced |
| `fig8d-post-error-on-against-off` | Post-error theta power was specifically lower in PD patients ON medication than OFF. | Reproduced |
| `off-no-correlation-disease-duration` | The correlation between post-error theta and disease duration was not present OFF medication. | Reproduced |
| `no-correlation-updrs` | The theta measures did not correlate with UPDRS motor scores or other symptom variables. | Reproduced |
| `visit-number-no-effect` | Whether patients were seen ON first or OFF first had no main effect and no interaction in any ANOVA. | Reproduced |
| `figs1-itpc-reduced-to-responses` | Inter-trial phase consistency showed no group by condition interactions, but was reduced around responses in PD in some comparisons. | Reproduced |
| `fig9-combined-classification` | A linear classifier using the four theta contrasts and relative resting alpha separated PD ON medication from controls with 69% sensitivity and 72% specificity. | Reproduced |
| `fig9-single-theta-classification` | Used alone, error-specific theta classified at chance, while the cue conflict, response conflict and post-error theta contrasts had near-chance sensitivity and specificities of 72 to 77%. | Reproduced |
| `fig9-alpha-classification` | Relative resting alpha power alone gave high sensitivity (85%) but poor specificity (22%). | Reproduced |
| `figs2-classification-robust` | The classification result was stable across algorithms, cross-validation methods, medication status and feature variations. | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Many outcomes rest on choices the paper leaves open, above all which ICA components are blinks and
how the unusable ON recording of participant 824 is replaced. Every reading is run. These outcomes rest on little:

- `fig4m-response-conflict-topography`: one bad electrode of one control, and one electrode at p = 0.0495.
- `fig4gh-response-conflict-controls-only`: the way labels are permuted.
- `fig5ef-error-no-interaction`: the set of epochs that is cleaned.
- `fig9-single-theta-classification`: a wide definition of chance, chosen after the results were seen. Even with it
  only 6 of 16 readings reproduce the claim.
- `fig9-combined-classification`: 4 of 16 readings reproduce it.
- `fig6g-post-error-theta-disease-duration`: which trial counts as the one before.
- `fig3j-cue-theta-lower-in-pd`: the blink rule.
- `fig5c-error-erp` and `fig6c-post-error-erp`: a group effect at p = 0.048 and 0.0498.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/singh-2018-01.yaml`](../../attempts/singh-2018-01.yaml).

Checks made on the data that passed: in 65 of 83 recordings the C3 minus C4 difference before the press
separates left from right presses and labels shifted by a trial do not, so the events share the EEG's clock. In
three more the shifted labels separate them too, and in 15 the contrast is too weak to tell; the notebook names both.
Region theta agrees with the authors' own values per person, which the dataset also holds. Group, sex, age and
medication agree between the two datasets.

- `reproduce_singh_2018.ipynb`: the analysis, about 30 minutes, most of it streaming and cleaning 84
  task and 75 resting recordings, and cleaning 55 of them again with other processor routines.
- `variant_script_epochs.ipynb`: the main tests again after cleaning with the script's wider set of
  epochs, about 15 minutes. It decides no outcome.
- `simon.py`: streaming, cleaning and condition averages of a recording. Other notebooks on these
  datasets can import it.
- `stats_simon.py`: the ANOVA, the cluster test and the classifiers.
- `study.py`: who was in which state, the open readings, and the tables of each measure.
