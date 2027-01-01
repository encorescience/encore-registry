## A. Outcomes

The claims file has 55 claims, and the notebook tests all of them. My outcomes are 43 reproduced, 8 partially_reproduced, 4 not_reproduced and 0 blocked.

"Adopted" means the reading `veog, fill, tsv`. For post-error claims it also means reading (a), the previous kept response.

| Claim | Outcome | Reason |
|---|---|---|
| link-rest-participants | reproduced | All 50 of 50 participants match, and group, sex, age and medication order all agree (cell 20). |
| table1-groups-matched | reproduced | All five measures have p ≥ 0.41 and the means match Table 1 (cell 23). |
| table1-bdi-higher-in-pd | reproduced | 7.64 against 4.93, p=0.046, both means within tolerance (cell 25). |
| fig1b-rt-conflict | reproduced | F=88.7 to 126.3 and both groups are slower on incongruent trials, in 8 of 8 readings (cell 28). |
| fig1b-rt-no-group-effect | reproduced | Group p ≥ 0.507 and interaction p ≥ 0.700 in every reading (cell 30). |
| fig1c-error-rates-similar | reproduced | p ≥ 0.287 throughout. Both means are within tolerance in 6 of 8 readings, and one is enough (cell 32). |
| fig1d-post-error-slowing | reproduced | F=64 to 77, both groups slower, 8 of 8 readings (cell 34). |
| fig1d-post-error-no-group-effect | reproduced | Group p ≥ 0.565 and interaction p ≥ 0.392 (cell 36). |
| rt-no-prior-congruency-effect | partially_reproduced | Interactions with group are absent. The prior effect (F=8.68, p=0.005) and the Gratton interaction (F=253) are clearly present (cell 38). |
| fig2a-rest-theta-no-difference | reproduced | t(48)=-0.98, p=0.33, with only 25 and 25 participants (cell 42). |
| fig2a-rest-alpha-higher-in-pd | not_reproduced | t(48)=-1.88, p=0.066, 0 of 4 readings. The direction is right but the test is inconclusive: the authors' own values also lose significance on this subset (p=0.081, cell 44). |
| fig2b-baseline-theta-no-difference | reproduced | p=0.83, 8 of 8 readings (cell 46). |
| fig2b-baseline-alpha-differs | reproduced | PD higher, t=-2.39, p=0.021, 8 of 8 readings (cell 48). |
| fig3c-cue-erp-no-effects | reproduced | p=0.31, 0.18 and 0.76, 8 of 8 readings (cell 57). |
| fig3f-cue-theta-alpha-attenuated | reproduced | One cluster (p=0.021) covers both theta and alpha, in all readings and seeds (cell 59). |
| fig3gh-cue-conflict-theta-both-groups | reproduced | Both groups have a significant theta cluster under both permutation schemes (cell 61). |
| fig3j-cue-conflict-theta | reproduced | F=50.99 (paper 49.6), 8 of 8 readings (cell 53). |
| fig3j-cue-theta-lower-in-pd | reproduced | F=4.35, p=0.042. Fragile: 3 of 8 readings fail, all with the template blink rule (p=0.056 to 0.063, cell 55). |
| fig3ij-cue-conflict-no-interaction | reproduced | Interaction p=0.32 and no significant cluster (cell 63). |
| fig3m-cue-conflict-topography | reproduced | Maps correlate at r=0.36 and 6 of 60 electrodes differ. This is exactly at the "at most 6" limit and rests on the reader's readings (cell 65). |
| fig4c-response-erp-conflict | not_reproduced | F=1.46, p=0.23. The smallest p over readings is 0.083 (cell 68). |
| fig4c-response-erp-no-group-effect | reproduced | p=0.50 and 0.71, 8 of 8 readings (cell 70). |
| fig4f-response-theta-alpha-attenuated | reproduced | Cluster p=0.002 covers both bands, in all readings (cell 72). |
| fig4gh-response-conflict-controls-only | partially_reproduced | With swapped conditions both groups are significant and controls have the larger mass (16190 against 9215). With the script's shuffle it is reproduced in 7 of 8 readings (cell 74). |
| fig4i-response-conflict-no-cluster | reproduced | The largest cluster has p=0.33 (cell 76). |
| fig4j-response-conflict-theta | reproduced | F=41.3, 8 of 8 readings (cell 78). |
| fig4j-response-theta-lower-in-pd | reproduced | F=6.37, p=0.015, 8 of 8 readings (cell 80). |
| fig4j-response-conflict-interaction | reproduced | F=4.25, p=0.044, 8 of 8 readings. Fragile: p=0.057 with 3 to 10 cycles, and p ≥ 0.05 in 21 of 56 leave-one-out runs (cell 82). |
| fig4m-response-conflict-topography | partially_reproduced | Parts 2 and 3 hold. Part 1 fails because the control maximum is at AFz, which comes from control 895 (cell 84). |
| fig5c-error-erp | partially_reproduced | Errors F=13.5, but the group effect has p=0.0499 (cell 91). |
| fig5d-error-correct-theta-alpha-attenuated | reproduced | Cluster p=0.003 covers both bands, 8 of 8 readings (cell 93). |
| fig5f-error-theta | reproduced | F=11.27, p=0.0015 (cell 87). |
| fig5f-error-theta-lower-in-pd | reproduced | F=4.91, p=0.031, 8 of 8 readings (cell 89). |
| fig5ef-error-no-interaction | not_reproduced | The region interaction is absent (p=0.95), but a 1.0 to 7.5 Hz cluster from 38 to 1000 ms is significant (p=0.003) in 8 of 8 readings (cell 95). It is not significant with the script's epochs (p=0.091, variant notebook). |
| fig5g-error-topography | reproduced | 0 of 60 electrodes differ. Rests on the reader's reading of "few" (cell 97). |
| fig6c-post-error-erp | partially_reproduced | At -25 and 25 ms the main effect has p=0.023, but the group effect has p=0.0506. That counts as found under the claims file's header rule. At -55 and 15 ms there is no effect (cell 106). Rests on a p between 0.05 and 0.055. |
| fig6e-post-error-theta | reproduced | F=6.25, p=0.016 (paper 6.37), 13 of 16 readings (cell 100). |
| fig6e-post-error-theta-lower-in-pd | reproduced | F=13.75, 16 of 16 readings (cell 102). |
| fig6e-post-error-interaction | reproduced | F=7.53, p=0.008, 16 of 16 readings (cell 104). |
| fig6f-post-error-topography | partially_reproduced | 6 of 9 central electrodes are significant, but the maximum is at AFz (cell 108). |
| fig6g-post-error-theta-disease-duration | not_reproduced | rho=0.344, p=0.073. Under reading (b) rho=0.54, p=0.003, which would be partial (cell 110). |
| fig7-off-group-effects | reproduced | All four p ≤ 0.0086 with PD lower (cell 113). |
| fig7-off-condition-effects | partially_reproduced | Three of four agree. The error contrast has p=0.085 (cell 115). |
| fig7-off-interactions | reproduced | p=0.008, 0.003, 0.16 and 0.59, as the legend says (cell 117). |
| fig8abc-no-medication-effect | reproduced | Smallest p is 0.142 with the paper's test. The within-participant variant finds a cue interaction (p=0.032, cell 120). |
| fig8abc-condition-effects | reproduced | Cue and response p < 0.001, error p=0.089 (cell 122). |
| fig8d-post-error-on-against-off | reproduced | Interaction p=0.015 and paired p=0.017, both lower ON (cell 124). |
| off-no-correlation-disease-duration | reproduced | rho=-0.26, p=0.19 (cell 127). |
| no-correlation-updrs | reproduced | Post-error p=0.165 ON and 0.247 OFF. With four contrasts, OFF response conflict has p=0.030, but the criterion adopts (a) (cell 129). |
| visit-number-no-effect | reproduced | All p ≥ 0.065 over all readings. The response ERP, reported only, has visit by condition p=0.045 (cell 131). |
| figs1-itpc-reduced-to-responses | reproduced | No difference map is significant. Correct and post-correct are reduced in PD (cell 133). |
| fig9-combined-classification | reproduced | 67.8% and 76.2%, reading (a), five of five seeds. Only 4 of 16 readings reproduce it, and n is 25 and 25 (cell 136). |
| fig9-single-theta-classification | reproduced | Holds only with the binomial definition of chance and sensitivity read as the controls' accuracy. With 45 to 55% it is not reproduced (cell 138). |
| fig9-alpha-classification | reproduced | 88.2% and 23.0% under reading (b). Two of five seeds give partial (cell 140). |
| figs2-classification-robust | partially_reproduced | 6 of 7 variants meet the limit. LASSO does not (62.7% against 72.0%, cell 142). |

**Chance level.** The paper gives no numeric chance level for the classifiers. The notebook uses 32.1 to 67.9% (binomial, n=28) or 45 to 55%.

## B. Problems

1. **[affects a conclusion] Cell 106, `main_only` (cell 91): the header's p-value rule is not applied.** The header says an effect "counts as found when p, rounded to two decimals, is 0.05 or less", and that outcomes resting on 0.05 to 0.055 must be marked.
   - Cell 0 limits this rule to criteria that name it, and `main_only` uses p < 0.05.
   - For fig6c the adopted group effect is p=0.0506, so the printed "reproduced" becomes partially_reproduced.
   - fig5c stays partial, but its three "reproduced" readings (p=0.0500 to 0.0529) would become partial too.
   - If the phrase "at 0.05" in the criterion is meant to override the header, the claims file should say so.

2. **[affects a conclusion] Cell 138: the choice of chance level decides fig9-single.** The criterion gives two readings and no tie rule. The code adopts `binomial`, and I found no stated reason in the cells I was given.
   - The other reading gives not_reproduced in all five seeds.
   - The binomial range is wide enough to call 35% and 36% "near chance".
   - In its favour, the authors' own values would not fully meet 45 to 55% either.

3. **[affects a conclusion] Cell 74, `count`: the permutation scheme decides fig4gh.** `swap` is adopted without a stated reason. The paper's own scheme (`script`) gives the paper's result in 7 of 8 readings and all five seeds. `swap` is the valid paired test, so the choice is reasonable, but it must be stated as an assumption.

4. **[affects a conclusion] Cells 84 and 108: one bad electrode in one control drives two topography outcomes.** Control 895 has 17.7 dB at AFz, and the next control has 1.8 dB. The cleaning did not flag the channel.
   - Without 895 the control maximum for fig4m moves to Cz, so part 1 would hold. Parts 2 and 3 were not recomputed.
   - For fig6f the maximum moves to PO3 under (a), still partial, and to FC1 under (b), which would be reproduced.

5. **[affects a conclusion] Variant notebook, cell 3: fig5ef depends on the cleaning set.** With the script's epochs the error-difference cluster is not significant (p=0.091), which would reproduce the claim. This was run for one reading and one seed, with a different sample (27 and 27, control 911 dropped). The not_reproduced outcome should carry this caveat.

6. **[affects a conclusion] Cells 42, 44, 136 and 140: six participants have no resting data.** Tests use 25 and 25 instead of 28 and 28, and classifiers train on 24 instead of 27. The resting alpha result should be described as inconclusive, not as evidence against the paper.

7. **[does not affect a conclusion] Cells 136, 138 and 140: sensitivity and specificity are oriented differently between claims.** The combined classifier passes only under (a) with the main seed, while alpha and the single contrasts pass only under (b). The criteria allow this per claim, but one figure cannot use both. Under (b) throughout, the combined result is partial for the main seed (76.2 against a limit of 75.9) and passes for the other four.

8. **[does not affect a conclusion] Cells 65, 97 and 131: `at most 6` and `pooled` are adopted without a stated reason.** All readings agree, so nothing changes.

9. **[does not affect a conclusion] Cell 46: a named variant was not run.** The fig2b criterion asks for the average over all cleaned epochs, including feedback and test phase. Only the script's window range was run, and the variant notebook omits these spectra.

10. **[does not affect a conclusion] Cell 17: the statement about participant 820 is too strong.** Session 2 as ON fits the authors' values better for cue, response and post-error. For the error contrast the ON correlation is better with the dataset's label (0.994 against 0.984).

11. **[does not affect a conclusion] `Study.stack`: maps and electrode tests leave out participants without a value.** Under `fill` these tests have 26 or 27 PD, while the ANOVAs fill in the group mean. This is stated in `study.py`, and the `first` reading gives the same outcomes.

12. **[does not affect a conclusion] Cell 142: "10-fold" holds out 2 of 25 (8%), not 10%.**

13. **[does not affect a conclusion] Cell 65: the differing electrodes are listed but not compared with the para-median leads, as the fig3m criterion asks.** They are C3, C1, Oz, O2, PO8 and P6, so four of six are posterior.

**Checks that found no fault**
- On synthetic data, `anova` matches t-tests and direct sums of squares.
- The wavelets peak at the right frequency and time, and the theta bins run from 3.95 to 8.07 Hz.
- `cluster_test` gave false positives in 4, 4 and 1 of 60 null runs (between, swap, script).
- `classify` gives about 50% on noise and scales with training data only, so I found no leakage.
- `spline_matrix` and `previous_response` behave as described.
- Outcomes derive from the loaded data. The authors' spreadsheets of theta and ERP values are used only as checks.

**Claims file against the paper.** I found no misreading that changes an outcome. Three criteria list readings without saying which decides: fig4gh, fig9-single and fig6e.

**Blocked claims.** The notebook blocks none. The archive's file list confirms that ds003509 1.1.0 has no resting recordings (84 recordings, 56 participants) and that ds003490 1.1.0 has 50 participants and 75 recordings. The six missing people cannot be recovered from either.

## C. What I could not check

- **Cleaning and ICA (`clean`).** I did not run it, as Picard was not installed and the data were not to be downloaded. A table of blink component maps, or Cz before and after removal, would help. The largest VEOG correlation is as low as 0.01 in some recordings.
- **pop_rejchan settings.** The helper uses EEGLAB defaults (kurtosis above 400, not normalised). I could not confirm that `APPLE_PDDys_CC.m` calls it that way. Printing that line would settle it.
- **Why 59 of 60 channels fail in participant 824's ON session.** Cell 4 shows Cz as bad, but almost all channels are flagged after re-referencing to FCz, which suggests a transient at FCz. Kurtosis per channel, before and after re-referencing, would show this.
- **fig4m without control 895.** Printing parts 2 and 3 for that variant would show whether it becomes reproduced.
- **fig5ef robustness.** All readings and five seeds in the variant notebook, plus the main analysis without control 911, would separate the effect of cleaning from that of the sample.
- **Reaction times and error rates against the authors' values.** `Figure1_All_RTs.xlsx` is in the archive but not used. A comparison could settle the summary measure and the error-rate denominator.
- **Event timing.** The clock check is inconclusive (t of 2 or less) in 15 of 83 recordings, as the notebook says.
