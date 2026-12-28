# Verifier report, round 1: Koloski et al. (2024), DANDI:000952

The claims file has 35 claims. My outcomes are 18 reproduced, 8 partially reproduced, 5 not reproduced and 4 blocked. Two of the not-reproduced outcomes, `exponential-model-best` and `fig4a-parameter-recovery`, are provisional because of problems B1 and B2.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| event-code-link | reproduced | 200 of 205 checked sessions agree (97.6%, cell 27). It is still 95.7% if the 4 unchecked sessions count as failures. |
| channel-site-link | partially_reproduced | The files hold no channel description. Median correlation is 0.425 within groups and 0.249 between, in the expected order in 83.8% of sessions (cell 28). This is the criterion's ceiling without labels. |
| fig1b-delay-effect | reproduced | F(5,137) = 25.41, p = 4.5e-18; 83.4% at 0.5 s and 23.7% at 20 s. Reading (b) agrees (cell 31). |
| fig1b-choice-percentages | reproduced | 83.37% and 23.65% over sessions, 82.94% and 23.28% over rats. All are within tolerance and on the right side of 50% (cell 32). |
| fig1b-subject-effect | reproduced | F(11,137) = 10.80, p = 3.8e-14 (cell 33). |
| fig1b-no-delay-subject-interaction | reproduced | F(55,137) = 0.61, p = 0.98; reading (b) p = 0.919 (cell 34). |
| fig2a-exemplar-beta-reward | reproduced | 8 of 20 sessions meet the rule; one is enough (cell 38). |
| fig2b-trial-type-effect | reproduced | With the Results' own gamma bands, p = 0.024 and 0.019, large higher. With the Methods' bands, p = 0.053 and 0.042, so one of four readings misses (cell 40). It fails on the file clock (0.131) and intact recordings (0.126). |
| fig2b-frequency-effect | reproduced | In all four readings band p ≤ 0.0032 and interaction p ≥ 0.064 (cell 41). |
| fig2b-beta-large-greater | partially_reproduced | Only beta is significant (p = 0.003, Bonferroni 0.016 to 0.020). The difference of 2.11 to 2.13 is outside 5.19 ± 1.78 (cell 43). |
| fig2b-gamma-generic-increase | partially_reproduced | With the Results' bands, which the quoted sentence uses, high gamma is -0.10 for large rewards, so one band holds. With the Methods' bands both hold, but low gamma is only 0.18 and 0.21 (cell 45). |
| fig2c-delay-by-trial-type | reproduced | Interaction p = 1.2e-62; delay F(5,127.8) = 2.30, p = 0.0488 (cell 47). The delay effect is marginal: p = 0.067 under trial reading (b), which would make this partial. |
| fig2c-lofc-large-decays | reproduced | Spearman -0.83; 4.18 at short delays and 0.97 at long (cell 49). |
| fig2c-lofc-small-stable | reproduced | Change of +0.37 against -3.21 for large, ratio 0.11. No variant exceeds 0.28 (cell 50). |
| fig2c-lofc-crossover | partially_reproduced | All five signs match. Uncorrected, only 0.5 s (p = 0.034) and 10 s (p = 0.0095) are significant. Corrected over delays, none is (cell 52). |
| fig2d-no-electrode-difference | partially_reproduced | Electrode main effect F = 2.76, p = 0.0014; three-way p = 1 (cell 54). |
| fig2d-all-electrodes-crossover | reproduced | 12 of 12 electrodes under both readings (cell 56). |
| fig3a-wpli-positive-short-delay | reproduced | 66 of 66 pairs positive at 0.5 s, all named regions present, mean 0.199 against 0.074 at 20 s (cell 58). The 1 s mean (0.200) equals the 0.5 s mean. |
| fig3b-wpli-choice-positive | not_reproduced | Corrected: 3 positive and 3 negative pairs without 2 s; 0 and 3 with all delays (cell 60). The paper reports no negative pairs. |
| table2-significant-pairs | not_reproduced | Counts of 6, 13, 3 and 18 against 25 ± 2.5 (cell 62). |
| fig3b-network-hubs | not_reproduced | M2 has the most corrected pairs, NAcS and NAcC have none. Uncorrected, LFC ties lOFC without 2 s and M2 leads with all delays (cell 64). |
| exponential-model-best | not_reproduced (provisional) | Linear has the lowest AIC in both session sets (mean 2417.9 against 2593.7 exponential), also with k ≤ 1 (cell 68). See B1. |
| fig4a-parameter-recovery | not_reproduced (provisional) | R² for k is 0.54 to 0.83 under values (a) and lower under (b); for beta it is 0.96 to 0.99. The order is the reverse of the paper's (cell 71). See B2. |
| fig4b-posterior-predictive | reproduced | Group p = 0.103 and 0.059 at the base seed (cell 73). One of ten seed runs gives p = 0.049, and simulated choices run about 4 points high. |
| fig4c-subjective-value-crossover | reproduced | Means 30.0, 19.9, 16.4, 11.1, 7.2 and 4.3, crossing 10 between 5 and 10 s (cell 75). |
| fig4d-discount-rate-simulation | reproduced | Monotonic in k at every delay above 0 (cell 77). This is a property of the equation. |
| fig5a-beta-tracks-value | reproduced | r = 0.90, both lower at 20 s, and the small-reward criterion holds (cell 79). |
| fig5b-lofc-beta-subjective-value | reproduced | One value per rat and delay gives 0.106 ± 0.031, p = 0.0011, within tolerance. One per session gives 0.142, outside it (cell 81). |
| fig5b-every-subject-positive | partially_reproduced | With a random intercept only, all rats share one positive slope, so it holds by construction. With random slopes 9 of 11 are positive; separate fits give 7 or 8 of 11 (cell 83). |
| fig5c-all-electrodes-but-alm | partially_reproduced | Slope significant at 10 of 11 (VMS p = 0.17), but ALM is strongly significant (p = 1.7e-9). Under the marginal-mean reading ALM is also significant (p = 0.034) (cell 85). |
| subjective-value-model-beats-delay | partially_reproduced | The value model has the lowest AIC and BIC in the main analysis. Its AIC (321 or 760) and R² (at most 39%) are far from 391.3 and 93.69% (cell 87). |
| fig6a-stimulation-increases-large-choice | blocked: data_missing | See the archive check below. |
| fig6b-stimulation-day-interaction | blocked: data_missing | Same. |
| fig6a-stimulation-no-trial-number-effect | blocked: data_missing | Same. |
| fig6-recovery-similar-to-baseline | blocked: data_missing | Same. |

**Archive check for the blocked claims.** The API lists 216 assets from 12 subjects, all male. They are the same 12 rats as the recording experiment. No path or subject identifier mentions stimulation, baseline or recovery, and the description covers only the LFP recordings. The paper's stimulation group was six other rats, three of them male. No part of the four claims can be tested.

## B. Problems

1. **[affects a conclusion] Cells 68 and 69, `fit_subject`: a parameter bound that could flip the model comparison was not run.**
   - The claims file lists the parameter bounds as open. The notebook runs k unbounded, k ≤ 1, and a linear value floored at 0.
   - With k unbounded, the linear model wins using impossible values, down to -371,864 at 20 s for R125.
   - I refitted approximate counts rebuilt from the printed percentages (all sessions). Unbounded, this gives mean AICs of 3093, 3113 and 2911 for exponential, hyperbolic and linear, close to the notebook's 3097, 3117 and 2929.
   - Limiting linear k to 1/20, so that value stays at or above 0, moves linear to 3396. The order is then the paper's: exponential, hyperbolic, linear.
   - That bound is my reading, not one the paper states. The author should run it on the true counts for both session sets, or state why it is excluded.

2. **[affects a conclusion] Cell 71: recovery was run only with k unbounded.**
   - The poor recovery of k comes from R125 (k = 19.5) and R126 (k = 2.3), where k is barely identifiable. For k below 1 the notebook itself shows R² of 0.982 to 0.997.
   - Cell 68 uses a bound of k ≤ 1, but recovery was not repeated with it.
   - My approximate simulation with that bound and the rats' fitted values gave R² of 0.995 to 0.997 for k and 0.94 to 0.97 for beta. That would meet the criterion for partially reproduced, and the k values are close to the paper's 0.994 and slope 0.969.

3. **[affects a conclusion] Cells 40, 45 and 47: three outcomes depend on which allowed reading is used.**
   - They are the trial-type effect, the gamma increase and the delay main effect.
   - The claims file does not say how to combine disagreeing readings for these claims. I used the Results' gamma bands for the first two and trial reading (a) for the third. The author should state the rule used.

4. **[does not affect a conclusion] `choices` in cell 66: the choice rule of the model's own export script was not run.**
   - `outputExcel_DD_trial_by_trial.m` sorts a trial as small if port 2 was entered at all. The model was fitted only to first-entry choices.
   - The rule lowers large choices at 20 s from 23.7% to 14.6% (cell 32), so k, subjective value and AIC would shift. I cannot rule out an effect on the claims of Figures 4 and 5.

5. **[does not affect a conclusion] `normalized_power`: the z-score grows with the number of trials.**
   - Averaging more trials shrinks the baseline SD. In my synthetic test with an identical signal, the measure rose from 0.28 with 5 trials to 2.05 with 200.
   - Large-reward trials fall with delay by design, so part of the beta decay, the crossover and the value slope could come from trial counts.
   - The method is the paper's own, so the reproduction outcomes stand. The notebook neither mentions this nor prints trials per choice.
   - With the whole-epoch z-score the 0.5 s beta difference disappears (-0.04, p = 0.73, cell 43).

6. **[does not affect a conclusion] Cell 28: channel grouping is weak in two rats.** The expected order holds in only 33% of R222's sessions and 56% of R223's. The notebook does not rerun the lOFC claims without them. In support of the map, a second list in `DD_FTgranger.m` (`elecs`) independently gives the same numbers for the sites, which the notebook does not cite.

7. **[does not affect a conclusion] `track_clock` and `place`: the clock correction is the author's own method.**
   - It is stated as such, and the file clock is shown as a variant. It recovered known losses of 0, 3, 60 and 400 s correctly in my synthetic test.
   - On real data the validation is slight (activity ratios of 1.08 to 1.11, cell 13). 17 whole recordings were used with no clock confirmed (cell 9).
   - The delay main effect is not significant on the file clock (p = 0.241), and neither is trial type.

8. **[does not affect a conclusion] Cell 5: four delays were assigned by date.** Archive subject identifiers carry no delay for those four files, so they give no independent check. Behavioral results are unchanged without these sessions (cell 31).

9. **[does not affect a conclusion] Session sample.** The notebook uses 209 behavioral sessions and up to 142 LFP sessions, against the paper's 148 and 124. The paper does not identify its sessions, and the notebook says so.

10. **[does not affect a conclusion] Cell 58 (`CONNECT`): trial reading (b) was not run for wPLI,** although N1 leaves it open. It barely changed the power results.

11. **[does not affect a conclusion] Model 2: "Time" read as session.** The paper's delay test has 2544.84 denominator degrees of freedom and the notebook's has 127.8. The paper's model therefore probably did not absorb session variance in the same way. The notebook does not comment on this.

12. **[does not affect a conclusion] `two_way`:** it switches to type II sums of squares when cells are empty, while the claims file specifies type III. This touches only the sessions-with-LFP variant.

**Claims file against the paper.** I found no misquoted number. The Table 2 counts (25 significant pairs, 27 printed as 1.000) are right. Two points to note:
- The `fig3a` statement says connectivity is strongest at 0.5 s, but its criterion compares only 0.5 s with 20 s.
- The `event-code-link` and `channel-site-link` criteria were written after the author had seen the data, which the file discloses.

**Checks that passed**
- `VarianceModel` matches statsmodels on estimate, standard error, variances and log-likelihood. Its Satterthwaite degrees of freedom are correct on a balanced design.
- `two_way` matches statsmodels type III, and `fdr` matches SciPy.
- `amplitude` matches direct convolution, and time points 84 to 117 are 0 to 1000 ms.
- `wpli` is about 0 for independent signals and 1 for a lagged pair.
- The channel numbers, wavelet cycles, baseline windows, the more-than-10-epochs rule, the wPLI estimator and the exclusion of 2 s sessions match the paper's code at the cited commit.
- I found no hard-coded results. Table 2 is typed in for comparison only. No claim involves training and test data.

## C. What I could not check

- **Model comparison and recovery on true counts.** Needed: large and small counts per rat and delay for both session sets, plus AIC and recovery with linear k ≤ 1/20 and with k ≤ 1.
- **Sensitivity to the export script's choice rule.** Needed: the three model fits, subjective values and the Figure 5 slopes under `any2`.
- **How far trial counts drive the beta results.** Needed: trials per choice and delay, and the lOFC results with trial numbers matched between choices.
- **Whether the two weakly grouped rats matter.** Needed: the lOFC claims without R222 and R223.
- **Clock correction per recording.** Needed: the post-entry activity ratio, before and after the shift, for every recording used, including the 17 with no confirmed clock.
- **Figures and supplement.** Neither was available, so the exemplar session, the plotted panels and Tables S1 to S3 are unchecked.
- **Raw data.** As instructed, I did not download recordings or rerun the notebook, so its printed outputs are taken as given.
