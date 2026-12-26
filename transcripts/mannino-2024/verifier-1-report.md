## A. Outcomes

I counted 32 claims in the claims file. My outcomes are 10 reproduced, 11 partially reproduced, 9 not reproduced and 2 blocked.

"Adopted" means the notebook's K2 / N2 / nested / A1 reading. `docs/protocol.md` was not among my materials, so I could not apply its rule for readings that disagree. Where readings split, I say so and give my own judgement.

| Claim | Outcome | Reason |
|---|---|---|
| table1-days-similar-percent | reproduced | 0 of 24 sex × day coefficients are significant (cell 20). The day contrasts within females do differ: REM at 15 of 24 hours, and 6 of 24 for each other state. The criterion passes, but the "either sex" wording does not hold. |
| table1-days-similar-minutes | reproduced | 0 of 16 coefficients are significant (cell 21). However, 5 of 8 within-sex day contrasts have p < 0.05. |
| table1-days-similar-bouts | reproduced | 0 of 16 coefficients are significant (cell 22). Three of the four REM fits did not converge or had a bad Hessian (cell 15). |
| fig1a-total-sleep-percent | partially_reproduced | Adopted: 14/28 different hours and 20/20 similar hours, exactly on the 50% limit. All A2 readings, and K2 Z1 with A1, give not reproduced (cell 24). |
| fig1b-nrem-percent | partially_reproduced | 34/48 adopted; 25/48 to 34/48 over the deposited-decimal readings. The sign is right at 48/48 under K2 (cell 26). |
| fig1c-rem-percent | not_reproduced | 0/24 light-period tests are significant under every criterion reading (cell 28). |
| fig1d-wake-percent | not_reproduced | 13/30 adopted, and 14, 10 and 1 of 30 in the other decimal readings. Only Z2 with A1 reaches half (cell 30). |
| hourly-percent-effect-sizes | partially_reproduced | E1 maxima are total 0.1085, NREM 0.096 and WAKE 0.099, all in tolerance. REM has no significant hour, so its maximum is undefined (0.007 over all hours). E2 reaches 0.64 (cell 32). |
| fig2-cohorts-percent | not_reproduced | Significant cohorts under the adopted reading: total 6, NREM 5, WAKE 5, REM 8 (cell 34). |
| fig3a-total-sleep-minutes | reproduced | Females are lower on both days in all readings (A1 p = 0.0003 and 0.003). p < 0.0001 does not hold (cell 36). |
| fig3b-nrem-minutes | reproduced | Both days, all readings, p ≤ 2.2e-7, so p < 0.0001 holds (cell 38). |
| fig3c-rem-minutes | not_reproduced | A1 p = 0.42 to 0.53 on both days. The direction is right (ratio 1.13 to 1.17) (cell 40). |
| fig3d-wake-minutes | reproduced | Both days, all readings, p = 0.002 to 0.012. p < 0.0001 does not hold (cell 42). |
| fig3-daily-effect-sizes | reproduced | Under E1, N2 and summed whole minutes, REM is 1.77 and 2.29, total/NREM at most 0.064, WAKE 0.07. All are in tolerance under that one reading (cell 44). See B4. |
| fig4-cohorts-minutes | not_reproduced | Significant cohorts: total 4, NREM 1, REM 12, WAKE 4 (cell 46). |
| table-s2-1-percent-by-period | reproduced | 12/12 within tolerance under V1, V2 and V3 (cell 48). |
| table-s2-1-males-like-eeg | partially_reproduced | 4, 5 and 4 of 6 inside under V1, V2 and V3. The paper's own means give 4 (cell 50). |
| fig5a-total-sleep-bouts | partially_reproduced | Adopted 27/36 and 10/10. All A2 readings, and K2 N1 with A1, give not reproduced (cell 52). |
| fig5b-nrem-bouts | partially_reproduced | Adopted 46/46, but ZT 23 matches on only one of two days. Few tests reach p < 0.0001 (3 of 46 adopted) (cell 54). |
| fig5c-rem-bouts | not_reproduced | 0/10 (W1) and 0/12 (W2) under every criterion reading (cell 56). |
| fig5d-wake-bouts | not_reproduced | 8/20 adopted. The sign is right in only 10/20, because females are lower at ZT 12 to 15 and 23. Only K1 N1 A1 reaches 10/20 (cell 58). |
| fig5-bout-effect-sizes | not_reproduced | Adopted NREM is 0.036 against 0.02. The REM d comes from fits with sigma near 0 and is not meaningful. N1 and E2 also fail (cell 60). Counting the degenerate REM value as "larger" would literally give partial. |
| fig6-cohorts-bouts | not_reproduced | Cohort 4 is strongly positive for total sleep (z = 11), as in the paper. Cohort 5 is also significant there, and so are NREM 8, REM 4 and WAKE 6 (cell 62). |
| dark-period-largest-differences | partially_reproduced | Part (i) holds under G2 and G3 but not G1. Part (ii) fails under all three, with 2, 2 and 1 of 4 (cell 64). G1 alone gives not reproduced. |
| figs1-1-power-analysis | reproduced | The script's seed gives n80 of 230/90/240 and n90 of 270/110/not reached (cell 66). All are in tolerance. |
| fig7a-equal-interaction-model | partially_reproduced | D1 misses the treatment effect (p = 0.093 T1, 0.33 T2). D2 meets the criterion: both effects in about 75% (T1) and 50 to 53% (T2), coverage 0.95 (cell 70). |
| fig7b-equal-mixed-sex-model | partially_reproduced | D1 is not significant (p = 0.057). D2 is a coin flip: 0.517 at the claim's seed, 0.47 to 0.50 at the others. My own 40,000 datasets give 0.48, so D2 fails narrowly. The criterion has no partial class; this marks the split. |
| fig8a-unequal-interaction-model | partially_reproduced | Under D2 the treatment effect is missed in more than half, but the baseline sex difference is found in 82 to 97%. D1 with U2 detects both, which is not reproduced. Both p ≥ 0.27 occurs in only 0.4 to 4% of datasets (cell 74). |
| fig8b-unequal-mixed-sex-model | reproduced | D1 p = 0.074 (U1) and 0.076 (U2). D2 is not significant in 73 to 78% (cell 76). The D1 intervals include one true mean, not the paper's two. |
| simulation-bias | partially_reproduced | B2 gives 25.0 and 12.5 for equal groups (match). Unequal groups give about 25.0 and 12.9 against 28.0 and 15.5, out of tolerance (cell 78). The mixed-model bias exceeds the interaction model's at the claim's seed. |
| table-s2-2-piezo-against-eeg | blocked (data_missing) | Dryad lists only `README.md` and one CSV of hourly values. No part can be tested. |
| figs2-2-rem-bland-altman | blocked (data_missing) | Same files, with no EEG/EMG scores and no second scorer. No part can be tested. |

## B. Problems

1. **[affects a conclusion] The criterion model is probably not the model the paper ran (cells 17 and 18).**
   - An animal-only random intercept with zero-length bouts kept matches all 12 Table 1 p-values within 0.01. The adopted reading matches 7.
   - The same variant matches the paper's effect sizes: daily REM 1.719 and 2.230 (paper 1.72 to 2.23), and REM bouts 0.146 to 0.283 (paper 0.15 to 0.28).
   - Under it with A1, fig1b, fig5a, fig5b and fig5c (W1) become reproduced, and fig1c and fig5d become partial. For fig3c, day B is significant and day A has p = 0.058.
   - Judging on the Methods' model is correct. The conclusions should say that these failures reflect the cohort term and the handling of zeros, not different data.

2. **[affects a conclusion] Zero-length bouts.** The claims file drops them as "standard", but the paper does not state this. Cell 17 suggests the authors kept them. The nested `bouts0` fit was treated only as a variant, yet it moves fig5b to reproduced.

3. **[affects a conclusion] Degenerate REM bout fits (cell 15).** With zeros dropped there is no overdispersion, so sigma goes to its limit. E1 is meaningless there, and three of the four criterion fits are flagged. The fourth (K2 N1) also gives E1 of 0.0000, so it is probably at the same limit unflagged.

4. **[affects a conclusion] The fig3-daily-effect-sizes match is fragile (cell 44).**
   - It needs the sum of rounded whole minutes, a choice neither the paper nor the claims file names. Rounding the exact sum gives REM 2.86 and 3.66.
   - E1 divides by the nbinom1 dispersion, which is not a standard deviation. Cohen's d is 0.22 and 0.28 for REM, and 0.74 to 1.11 in size for the other states. "Large for REM, small for the rest" is therefore an artefact of the divisor.

5. **[affects a conclusion] Readings were chosen by matching the paper's Table 1 (cells 16 to 18).** K2 and N2 were picked by agreement with the paper's own results. This is stated as an assumption and the other readings are shown, which is acceptable. For the Table 1 claims it is circular, but every reading agrees there. For fig1a and fig5a the outcome depends on A1 against A2.

6. **[affects a conclusion] Cohort 4's total sleep bouts are out of scale (cells 8 and 52).** They average 624 s, against 106 to 141 s in the other cohorts. Without that cohort, fig5a gives 36/36 different but 0/10 similar hours. The "similar at ZT 12 to 16" finding depends on this cohort.

7. **[affects a conclusion] G3 was run only under the adopted reading (cell 64).** The claims file does not fix a reading for G3, and the significance counts vary strongly between readings.

8. **[does not affect a conclusion] Two-state and three-state days are misaligned in cohorts 1 to 3 (cells 5 and 6).**
   - Cell 6 says the tests are unaffected "beyond which day is called A". That is too strong. The days are not simply swapped, since two-state A matches three-state B in only 26% of hours.
   - Total sleep for 47 males may therefore come from a partly different 48 h, and this enters every total-sleep day effect. The outcomes stand because these are the deposited labels.

9. **[does not affect a conclusion] REM-like sleep falls into two groups of cohorts (cell 7).** Cohorts 1, 2, 3, 10, 11 and 12 have about twice the REM of the rest (119 to 170 against 51 to 69 min/day). The notebook prints this without comment. It is why the cohort term removes the REM sex effect.

10. **[does not affect a conclusion] Raw-percentage fits Z1 and Z2 are labelled "raw column" (`hour_table`).** The claims file names them as readings. Using the authors' deposited decimals is reasonable, but fig1a (K2 Z1), fig1b (K2 Z1 A2) and fig1d (Z2 A1) change class.

11. **[does not affect a conclusion] The paper's sample size is per group, not total.** BetaPASS draws `sampsize` values for each of the two groups; I confirmed this in the package source. At about 130 per group, the script's power is 0.59 for NREM and 0.47 for WAKE. The notebook prints a truncated extract and draws no conclusion in the cells I have.

12. **[does not affect a conclusion] The power result depends on the seed (cell 66).** Three of the five protocol seeds miss a 0.80 tolerance: WAKE 290, NREM 210 and WAKE 300.

13. **[does not affect a conclusion] Claims-file points.**
    - Effect sizes printed as upper bounds (d ≤ 0.01) are scored as two-sided targets. WAKE bout d = 0.0011 satisfies the paper's sentence but fails the tolerance.
    - The Table 1 criteria test only the interaction, while the statements concern days within each sex.
    - The paper's AICc search over two to seven knots is used to support K1 but is not itself a reading.

14. **[does not affect a conclusion] The cohort numbers do not match the paper's (cell 9).** There is no cohort 8 or 9 in the data. The eighth label is cohort 10, which has the largest REM intercept, so it is plausibly the paper's "cohort 8".

**Checks that passed**
- `hour_rule`, `HOURS` and `cohen` behave correctly on synthetic inputs, and the hour lists match the claims file.
- `betapower()` resets its seed for each sample size, so running the grid in pairs is valid.
- My independent simulation agrees with cells 70 to 76 to within about 0.02.
- Dryad's SHA-256 for the CSV matches the module, and versions 314006 and 349471 hold identical files.
- I found no train/test split, so leakage does not arise. No tested claim states a chance level.

## C. What I could not check

- **Main Figures 1 to 8.** They were not supplied, so I could not compare the cohort intervals or the hourly curves.
- **The model fits.** I did not re-run them, as instructed; I read the R code and its outputs only. `r-environment.txt` was not supplied.
- **The Dryad README.** I did not open it. It may explain cohort numbering, day labels or zero bouts. Quoting it in the notebook would settle this.
- **Which spline the paper's selection would choose.** The notebook computes AIC but does not print it. A table of AICc for two to seven knots under K1 and K2 would give a basis independent of Table 1.
- **Why the animal-only model fits the paper.** A fit with `(1 | animal/cohort)`, the reversed nesting, would test one likely explanation. So would the resulting cohort intervals, set against the paper's "only cohort 8" and "only cohort 4".
- **Sensitivity to cohorts 1 to 3.** Total-sleep models without them, or with the days realigned, would show whether B8 matters.
- **G3 under all K, N and A readings.** One table would close B7.
- **EEG/EMG recordings elsewhere.** Two keyword searches of Dryad returned nothing, which is weak evidence. I did not search other archives.
