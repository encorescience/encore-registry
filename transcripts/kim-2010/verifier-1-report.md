## A. Outcomes

The claims file has 11 claims, all tested in the notebook. "Screened" means the 3,944 subjects left after removing the 140 with more than 15 dB between the ears.

| Claim | My outcome | Reason |
|---|---|---|
| threshold-age-correlation | reproduced | Cell 15: 12 of 12 correlations are positive with p < 0.001, by both Pearson and Spearman, in all rows and screened. |
| fig2-thresholds-rise-by-decade | reproduced | Cell 17: 54 of 54 steps rise in both samples. The smallest step is 0.51 dB (all rows) or 0.66 dB (screened). |
| table1-men-reference-levels | partially_reproduced | Cell 19: 23 of 24 means are within tolerance in both samples. In all rows the miss is ages 30-39 at 2 kHz, 9.93 against 6.4 ± 2.0 dB HL. |
| table1-women-reference-levels | partially_reproduced | Cell 21: 21 of 30 are within tolerance in both samples. In all rows the 9 misses are all above the printed value, at 0.25 to 2 kHz, ages 30 to 59. |
| table2-sex-effect-high-frequencies | partially_reproduced | Cell 23: both coefficients are negative with p < 0.001. 4 kHz is within 10% (-7.308 against -6.654), but 8 kHz is not (-5.88 against -4.903 ± 0.490). Screened gives the same grade. |
| table2-no-sex-effect-low-frequencies | not_reproduced | Cell 25: p < 0.05 at 0.25, 0.5 and 1 kHz in both samples, and level (a) decides. The effects are small (0.69 to 0.84 dB in all rows). Level (b) gives partially_reproduced (all rows) or reproduced (screened). About 53 to 57% of paper-sized subsamples meet (a), so the larger sample is a likely contributor. |
| table2-age-effect-all-frequencies | partially_reproduced | Cell 27: all six coefficients are positive with p < 0.001. Under the paper's own asymmetry exclusion, 1 kHz (0.3089, lower limit 0.315) and 2 kHz (0.3942, lower limit 0.3978) fall just outside tolerance. All rows gives reproduced. See problem 1. |
| fig3-rates-of-change | partially_reproduced | Cell 29: all slopes are positive. One of four is within 10% in all rows (women, 8 kHz); two are when screened (both women's). |
| fig3-faster-change-at-high-frequencies | reproduced | Cell 31: in all rows the smallest slope at 4 and 8 kHz against the largest at 0.25 to 2 kHz is 0.739 against 0.376 (men) and 0.616 against 0.422 (women). Every variant agrees. |
| fig3-men-faster-high-frequencies | reproduced | Cell 33: the men's slope is greater with p < 0.05 at both frequencies, under both tests and in both samples. In all rows at 4 kHz, p is 0.00099 under (a) and 0.011 under (b), so the paper's p < 0.01 holds only under (a). Screened, it holds under both. |
| fig3-no-slope-difference-low-frequencies | partially_reproduced | Cell 35: slopes differ at 0.5 and 1 kHz (p < 0.01, both tests, both samples), with women steeper. There is no significant difference at 0.25 or 2 kHz. |

No claim is treated as blocked. The archive lists one data file, and its description and README contain the variables every claim needs. No claim should be blocked, though the paper's exact sample cannot be separated.

## B. Problems

1. [affects a conclusion] Cells 12 and 13, choice of deciding sample.
   - The paper excludes subjects with more than 15 dB between the ears at 0.5, 1 or 2 kHz, and the file has the columns to apply that rule. The notebook lets all rows decide, including 140 subjects who break it.
   - Cell 12 calls these "two readings", but the paper is not ambiguous here. Keeping the 140 is an assumption about the deposit.
   - The notebook states the assumption and runs both samples. Its argument is not baseless, since the README claims the same screening and the paper's sample may contain similar errors. I still think the stated rule should decide.
   - Only table2-age-effect-all-frequencies changes under the deciding criteria: reproduced with all rows, partially_reproduced when screened. At minimum, its conclusion must say that it depends on this choice.

2. [does not affect a conclusion] Sample mismatch, cells 0, 3 and 10.
   - The data run to April 2010, cover ages 18 to 80 and hold 4,084 subjects, against the paper's 1,116 up to September 2005. The archive confirms that only "some of the data" were used in the paper.
   - Conclusions should describe a test on a larger, overlapping sample. A failure, especially of the two absence claims, does not show the paper's calculation was wrong.

3. [does not affect a conclusion] Low power at the paper's size, cell 33.
   - Only 25 to 30% (test a) or 12 to 16% (test b) of paper-sized subsamples reproduce fig3-men-faster-high-frequencies. This should accompany its "reproduced" grade.

4. [does not affect a conclusion] `pools`, `subsample` and cell 12.
   - Draws are made without replacement from a finite file, taking roughly a quarter of each sex. The spread therefore understates what new samples from the population would show, so "what a study of the paper's size would find in this population" is slightly too strong.
   - Draws come only from all rows, never from the screened sample.

5. [does not affect a conclusion] Unequal variances, `measures`.
   - The ANCOVA and test (a) pool the residual variance and no residual check is shown. The outputs suggest the variance differs by sex: at 4 kHz the interval for the slope difference is wider under (b), 0.028 to 0.217, than under (a), 0.050 to 0.195.
   - The slope claims are covered by test (b). The ANCOVA sex p-values have no such check, and those at 0.25 to 1 kHz (0.0007 to 0.006) could shift. The criterion specifies this model, so the grade stands.

6. [does not affect a conclusion] Cell 29, Figure 3 comparison.
   - The criterion asks for the other four slopes beside Figure 3. The notebook plots only its own slopes and gives no values read from the paper's figure. Its bars are 95% intervals (labelled), while the paper's are ± 1 SD.

7. [does not affect a conclusion] Claims file, Table 2.
   - The caption reads "with sex as a grouping factor and age as a covariate and vice versa". The claims file never mentions "vice versa", which could mean a second model with age as the grouping factor.
   - Its single linear model remains plausible: the printed age coefficients (0.246 and 1.093) lie between the printed slopes for women and men (0.24 and 0.28; 1.05 and 1.27).

8. [does not affect a conclusion] Unexplained data points, cells 5 and 9.
   - The 140 asymmetric rows contradict the README, with differences up to 40 dB. The notebook reports this but cannot explain it.
   - Twelve same-sex pairs share all 12 thresholds at different ages, so repeat testers cannot be ruled out. The notebook says so.

Checks that passed:
- On synthetic data, `measures` matched statsmodels and scipy to rounding error for the coefficients, standard errors, p-values and interval bounds I compared, at two frequencies.
- `subsample` drew unique rows with the requested counts.
- All expected values and tolerances typed into cells 13, 19 and 21 match the claims file.
- The README and data file checksums in `hearing.py` match the published list, and the column order and sex code match the README.
- Units are dB HL and dB per year throughout. No training or test split is involved.

## C. What I could not check

1. Table 1, Table 2 and Figure 3 values, including the one-row shift in the men's 1 and 8 kHz rows. The supplied text has only captions. Images of the tables and figures would settle this.
2. Which screened means miss tolerance in Table 1. Cells 19 and 21 give only counts for that sample. Printing the full screened tables would help.
3. How often each outcome occurs in paper-sized samples after the asymmetry exclusion. Repeating `outcome_shares` on the screened data would show it, most usefully for the age effect.
4. Whether the ANCOVA p-values at low frequencies hold under unequal variances. Heteroscedasticity-robust standard errors and residual spread by sex would show it.
5. Whether the paper's 1,116 subjects give its printed numbers. This needs a test date or sample flag, which the archive does not provide.
6. The raw data values. As instructed, I did not download the dataset or re-run the notebook, so the data results rest on the stored outputs.
7. The attempt record and `docs/protocol.md`, which were not among my materials. Claim counts come from the claims file only.
