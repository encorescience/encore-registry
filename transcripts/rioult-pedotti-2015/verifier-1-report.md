# Verifier report, round 1: Rioult-Pedotti et al. 2015, DRYAD:mp5s3 v2823

The claims file has 26 claims. I find 21 reproduced and 5 blocked. The 21 outcomes follow the claims file's criteria, and several carry caveats listed in B.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig2a-plc-inhibitor-impairs-learning | reproduced | Interaction F(16,168) = 2.557, p = 0.0015. The four differences equal the printed ones, and Dunnett (pooled) is significant in exactly sessions 5, 6, 7 and 9 (cell 18). This depends on the control group in B1. |
| fig2a-pka-inhibitor-no-effect-on-learning | reproduced | Pooled error decides, and its smallest p is 0.215. Residual error gives p = 0.042 in session 6, but does not match the printed intervals (cells 15, 20). |
| fig2a-plc-inhibitor-longer-latency | reproduced | Group F(2,20) = 7.398, p = 0.0039. The differences match, the PLC inhibitor mean is above control in all 9 columns, and sessions 3, 4 and 6 are significant, so readings (a) and (b) both hold (cell 22). |
| fig2a-pka-inhibitor-latency-unaffected | reproduced | No session is significant under either error term; the smallest p is 0.77 (cell 24). |
| fig2b-acute-plc-inhibitor-impairs-learning | reproduced | Interaction F(12,150) = 1.980, p = 0.0297. The PLC inhibitor mean is below control over days 2-3 (-3.18) and days 2-7 (-2.63). Post hoc p > 0.8 holds only for the test on session means (0.958, 0.973); per session, p goes down to 0.24 (cell 26). |
| fig2b-no-improvement-day-2-to-3 | reproduced | The mean change is -0.50 ± 2.37, so (a) and (b) both hold (cell 28). |
| fig2b-latency-no-group-difference | blocked (data_missing) | The cannula file has only a `Hits_100` table (cell 12). |
| fig2c-plc-inhibitor-reduces-ltp | reproduced | 117.20 against 160.13, both in tolerance. Student p = 0.0005, Welch p = 0.0013 (cell 32). |
| fig2d-pka-inhibitor-ltp-unchanged | reproduced | 148.45, in tolerance; Student p = 0.308, Welch p = 0.263 (cell 34). |
| fig2e-pka-above-plc-inhibitor-ltp | reproduced | Difference +31.25, p = 0.0013. The printed p = 0.0027 is not recovered (cell 36). |
| fig3a-plc-inhibitor-no-effect-on-learned-success | reproduced | \|t(4)\| = 0.2820, p = 0.792 (cell 38). |
| fig3a-plc-inhibitor-no-effect-on-learned-latency | reproduced | t(4) = 1.907, p = 0.129. With n = 5, the CI is -3.14 to 0.58 (cell 40). |
| fig3b-plc-inhibitor-baseline-transmission-unchanged | reproduced | Deposited means are 0.788 and 0.784 mV, paired p = 0.549 (cell 42). See B4 on the window. |
| text-pka-inhibitor-baseline-transmission-unchanged | blocked (data_missing) | The PKA inhibitor sheet that was read holds percentages, not mV (cell 12). |
| fig4a-d1-antagonist-impairs-learning | reproduced | Interaction p = 0.0238. The differences match, and sessions 3 and 4 are significant under both error terms (cell 44). |
| fig4a-plc-agonist-prevents-d1-deficit | reproduced | No session is significant with pooled error; the smallest p is 0.059 in session 8. Residual error gives p = 0.008 there, with the co-treated group above control (cell 46). |
| fig4b-d2-antagonist-impairs-learning | reproduced | Interaction p = 0.0003. Session 3 is -17.00, p = 0.010 pooled (cell 48). |
| fig4b-plc-agonist-prevents-d2-deficit | reproduced | No session is significant under either error term; the smallest p is 0.25 (cell 50). |
| fig4b-plc-agonist-alone-no-effect | reproduced | No session is significant under either error term; the smallest p is 0.235 (cell 52). See B1 on group identity. |
| fig4a-latency-unaffected | reproduced | Interaction F(14,140) = 1.157, p = 0.315 (cell 54). |
| fig4b-latency-unaffected | reproduced | Interaction F(21,161) = 1.090, p = 0.364. The group main effect, a variant only, is p = 0.054 (cell 56). |
| fig5a-d2-antagonist-reduces-ltp | blocked (data_missing) | No file or Dryad description names slices with raclopride alone. |
| fig5a-plc-agonist-rescues-ltp-d1 | blocked (data_missing) | No file or description names slices with SCH23390. |
| fig5a-plc-agonist-rescues-ltp-d2 | reproduced, with a serious caveat | All 11 columns give 162.85 ± 9.82. Student p = 0.849 against control and 0.494 against agonist alone (cell 60). This assumes all 11 are co-treated, which the archive contradicts (B2). |
| fig5a-plc-agonist-alone-ltp-unchanged | reproduced | 151.50 ± 9.87, in tolerance, p = 0.519 (cell 62). The group and baseline are inferred (B3). |
| fig5b-baseline-transmission-unchanged | blocked (data_missing) | The criterion needs five conditions and three are present. Those three have ratios 0.993, 0.995 and 1.029, all in tolerance, with no paired p ≤ 0.05 on deposited means (cell 64). |

The paper states no chance level for any selection, so there is none to compare.

**Archive check for the blocked claims.** I queried the Dryad API. Version 2823 is the only version. It lists 12 files, and all 12 MD5s equal those in `m1plc.py`. No file name or description mentions cannula latencies, PKA inhibitor amplitudes, raclopride alone in slices, or SCH23390 in slices. Only fig5b can be tested in part.

## B. Problems

1. **[affects a conclusion] Fig 2A controls include rats labelled PLC agonist in Fig 4B (cells 8, 18, 20).**
   - Eight of the 12 controls have the same 8 success rates as Fig 4B rats: 5 labelled "PLC agonist" and 3 labelled "control".
   - The paper describes the Fig 2A controls as vehicle or U-73343 minipump rats, and Fig 4B as cannula rats.
   - Without the 5 agonist rats, only sessions 6 and 7 stay significant, which would be partially reproduced.
   - Without all 8, no session is significant (n = 4 controls), although the interaction stays at p = 0.0079.
   - The criterion is met on the paper's own N = 12, but the conclusion must state this. The labels in either file could be the wrong ones, so it also bears on fig4b-plc-agonist-alone-no-effect.

2. **[affects a conclusion] The notebook overlooks Dryad's description of the raclopride + agonist LTP file (`LTP` in `m1plc.py`, cells 0, 11, 60).**
   - Dryad describes `PLCag&Raclo(Fig5).xlsx` as "LTP: PLC agonist and PLCag+raclopride groups", which is two groups. The notebook treats all 11 columns as co-treated.
   - It notes a blank column between the first 5 and last 6 recordings and says this "has no explanation". The description suggests one: 5 agonist-alone recordings (the paper's N) and 6 co-treated.
   - I recomputed from the per-recording values in cell 30:

   | Block | Mean ± SEM | Student p against control |
   |---|---|---|
   | First 5 | 144.0 ± 5.7 | 0.18 |
   | Last 6 | 178.6 ± 14.9 | 0.29 |

   - If only the last 6 are co-treated, the mean is outside 162.9 ± 9.82 and fig5a-plc-agonist-rescues-ltp-d2 becomes partially reproduced. The p against the cached agonist recordings is 0.18, and against the first 5 it is 0.077.
   - The paper's N = 11 and 162.9 ± 9.82 match the pooled 11, so the paper may itself have pooled two groups. This reading was not run or stated.
   - The columns have no treatment labels in the rows the notebook scanned.

3. **[affects a conclusion] The agonist-alone LTP group is inferred (`agonist_alone`, cells 12, 13, 57, 58).**
   - It comes from Excel's cache of a linked workbook. That these are post-induction LTP data rests on a row gap and N = 5. The values are close to the printed 150.3 ± 9.81 but not equal.
   - The adopted 42-response baseline is reasonable and disclosed. The 60 responses before induction, the closest reading of the Methods, give 151.55.
   - One of the 8 variants (60 pre-drug responses, last 20) gives 162.19, outside tolerance, which would be partially reproduced.
   - The first 5 columns in B2 are a rival candidate for this group. They also meet the criterion (144.0, p = 0.18), so the outcome holds under either identity.

4. **[does not affect a conclusion] "Unchanged" baseline transmission depends on the window (cells 42, 64).** With the last 10 responses, amplitude rises by about 5%: paired p = 0.034 for the PLC inhibitor and 0.024 for raclopride + agonist. The criterion makes the deposited value decide, so the outcome stands. The conclusion should report this. The criterion also asks for the window choice to be recorded as a deviation, and cell 41 does not call it one.

5. **[does not affect a conclusion] The first two Fig 2A columns are identical in every rat (cell 7).**
   - This applies to success and latency, and it inflates the printed degrees of freedom. The notebook reruns only the ANOVA without the repeat, not Dunnett's tests.
   - I rebuilt those tests from the printed differences and F values. With pooled error, success stays significant in original sessions 5, 6, 7 and 9 (p = 0.023, 0.001, 0.036, 0.035), and latency in 3, 4 and 6. The PKA inhibitor stays non-significant for both measures.

6. **[does not affect a conclusion] Two recordings appear in both the PLC inhibitor and raclopride + agonist amplitude files (cell 9).** Dropping them gives a ratio of 0.995, p = 0.707 (cell 64). Dryad also describes this second file as holding two groups, and its 13 columns split 7 and 6 around a gap. The N = 13 "raclopride + agonist" label therefore has the same doubt as B2.

7. **[does not affect a conclusion] The search for missing data is narrower than the text claims (cells 12, 13).** "The files hold nothing for SCH23390 in slices" rests on one named sheet per workbook and one hard-coded external link (`link=2`). No output lists all sheets or all cached links. Useful data were found in such a cache, so this matters for the blocked claims.

8. **[does not affect a conclusion] Claims file.**
   - I found no misreading of the paper that changes a criterion. I recomputed its LTP p-values from the printed means, errors and N, and they are correct.
   - Its header says the Dryad descriptions were read, but it does not flag the two-group description in B2.
   - Its SESSIONS note leaves open whether the extra Fig 2A session is the preference session. The data show a duplicated column.

**Code checks that passed**
- `dunnett_p` and `dunnett` agree with `scipy.stats.dunnett` for unequal groups (p to 4 decimals, half widths to 0.1%).
- `rm_anova` agrees with a least-squares model comparison for unequal groups.
- The pooled error reproduces the four printed half widths to within 1%, and residual error does not.
- The t-tests recompute from the printed per-recording values.
- There is no train/test split, so leakage does not apply. Results come from the loaded files; typed-in numbers are the paper's values, used for comparison.

## C. What I could not check

1. **Treatment of each column in the two `PLCag&Raclo` workbooks.** Needed: all header and comment cells, all sheet names, and results for the 5/6 and 7/6 column blocks.
2. **Whether any blocked data sit in other sheets or caches.** Needed: a list of every sheet and every external link, with cached sheet names, for all workbooks.
3. **Whether the agonist-alone series are LTP recordings.** Needed: a time course of the five series across the gap, and a comparison with the first 5 columns of `PLCag&Raclo(Fig5).xlsx`.
4. **Whether rats are reused in other experiments.** Only Fig 2A against 4B was compared. Needed: the same row matching across Figs 2A, 2B, 4A and 4B.
5. **Whether the shared controls affect the Fig 2A latency claims.** Latency rows carry no rat identifier and none matched between files. Needed: nearest-match distances between the latency rows of the two files.
6. **Whether the deposited amplitude means are the first 60 (or 55) responses.** This is stated in the docstring but never shown. Needed: the check cell 5 runs for LTP, applied to amplitudes.
7. **Raw data.** I did not download the files, so I took the parsing of the Prism and Excel files from the notebook's outputs.
