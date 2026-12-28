## Verifier's report, round 1: Abramson et al. (2023), DRYAD:ngf1vhhxp

I read the notebook with its outputs, `treadmill.py`, the claims file and the paper. I ran helper functions on synthetic input and queried Dryad's API. I also read five of the authors' scripts at the commit the helper cites, to check the port. I did not download the dataset or re-run the notebook.

The readings are the 12 combinations named in the claims file. "acb" is the one adopted by its tie-break rule: closest to the paper's 444 and 235 cells.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1bc-session-types | partially_reproduced | All 15 deposited sessions have the expected type and 31 to 57 runs (cell 19). Three sessions have runs outside 31.5–53.9 cm/s (bk26-0401, bk33-0723, bk49-0210; 32 of 645 runs). The 9/9 split cannot be shown, because three BK49 sessions are not deposited. |
| cells-analysed | not_reproduced | No reading has all four counts in tolerance (cell 21). acb keeps 485 cells (285 + 200) of 760 recorded. The recorded total misses 930 ± 93 only because of missing data, so the "partial" clause fails too. The shortfall is not only missing data: the authors kept 347 fixed-distance cells in these same 15 sessions, against 285 here. |
| fig2-time-and-distance-cells | reproduced | Every reading gives at least 41 time and 39 distance cells by the p-value metric; acb gives 45 and 51 (cell 23). This is weak evidence, since the bar is two of each. |
| fig3a-fixed-distance-majority | partially_reproduced | acb gives 171/285 = 60.0%, just below the 60.3% limit (cell 25). Distance cells are the majority in all 12 readings, but only aca, bca and bcb are in tolerance. |
| fig3a-fixed-time-majority | reproduced | acb gives 129/200 = 64.5%. All readings give 63.3–68.8%, within 61.2–74.8% (cells 25, 26). |
| fig3a-type-depends-on-session | reproduced | acb gives χ² = 28.2, p = 1.1e-7. All readings have p < 0.001 in the right direction (cell 28). |
| figs1-fit-metric | reproduced | At the deciding threshold of 0.5, acb gives [[171,112],[71,131]], p = 4e-8, and p = 3e-9 with outliers removed (cell 30). With outliers removed, 6 of the 12 readings are only partial, so the adopted reading decides. |
| figs1-pvalue-metric | reproduced | acb gives [[43,15],[8,30]], p = 3.4e-7. All 12 readings agree (cell 32). |
| figs1-peak-based | reproduced | With outliers kept, all three metrics pass in all 12 readings. With outliers removed, FIT is partial in aab and bab only (cell 34). |
| bin-size-robust | reproduced | acb holds at 50, 200 and 500 ms. Readings aaa, aab, baa and bab fail at 500 ms, so the adopted reading decides (cell 36). |
| figs2-per-animal-dependence | partially_reproduced | BK35, BK26, BK33 and BK45 all pass under acb (p ≤ 0.0081, cell 38). BK49's own 2×2 test cannot be made, because only one fixed-time session is deposited. Four of five is "partially" by the criterion, and the missing fifth is a data gap, not a failed test. |
| figs2-bk41-no-dependence | reproduced | acb gives χ² = 1.83, p = 0.176 (cell 39). This is fragile: bca and bcb give p = 0.024 and 0.026. |
| figs3-max-firing-rate-similar | reproduced | acb gives p = 0.313 on bar heights, and all readings have p ≥ 0.05 (cell 41). On the cells' rates themselves, acb gives p = 0.185. |
| figs3-average-firing-rate-similar | reproduced | acb gives p = 0.111 on bar heights and 0.450 on the rates (cell 42). abb and bbb give p = 0.031, so the adopted reading decides. |
| fig3b-roc-threshold | not_reproduced | acb has its optimum at −0.02, outside −0.01 to 0.01, and the index at 0 is 86.4% of the maximum, below 90% (cell 44). The other ten readings, all except aca and acb, are partial. |
| fig3c-shuffle | not_reproduced | None of the 48 combinations passes. Under acb, all p-values are at least 0.114 (cells 46, 47). |

Totals: 10 reproduced, 3 partially reproduced, 3 not reproduced, 0 blocked.

**Archive check.** The notebook treats no claim as blocked. Dryad lists one version (288013) with 17 files: 15 `.mat` files, `README.md` and `ResultsSummary.xls`. bk49-0214, bk49-0217 and bk49-0222 are absent, as cell 7 says. The part of the BK49 test that needs both session types is therefore data_missing.

**Chance level.** The paper states none for its selection. The notebook compares the regression tests with 5%, and 13.6% and 14.8% of cells pass.

### B. Problems

1. **[affects a conclusion] Some outcomes depend on a narrow choice of reading (cells 21, 25, 36, 39, 42, 44).**
   - The rule picks acb over aca by 0.358 against 0.376, and aca would make fig3a-fixed-distance-majority reproduced (60.65%).
   - The BK41, bin-size, average-rate, ROC and FIT (outliers removed) outcomes also differ between readings.
   - The rule compares 15-session counts with 18-session targets, which favours the most inclusive reading. Cell 21 shows the authors' own 15-session counts pick the same reading, so I accept the choice. The conclusions should state the dependence.

2. **[affects a conclusion] Three sessions are missing (cells 7, 21, 38).** This bears on fig1bc-session-types, cells-analysed and the BK49 test. Failures caused by absent data should be kept apart from failures of the result.

3. **[affects a conclusion] The shuffle failure needs careful wording (cells 16, 46, 47).**
   - The notebook follows the paper's stated 16 s truncation, and that version fails.
   - The authors' "16 s" table matches a limit overwritten by the last run's duration, in all 391 compared cells. Their fixed-distance runs were therefore analysed for up to 30.1 s.
   - With whole runs and no extra 5 s, acb passes when shuffled by cell. Shuffled by session, it passes one-sided but not two-sided.
   - The fair conclusion is that the result does not survive true truncation, not that session type has no effect.

4. **[does not affect a conclusion] Independence of cells (cell 28).** The pooled chi-square treats cells as independent. With sessions as the unit, the notebook's Mann-Whitney test gives p = 0.152. The outcome follows the paper's test, but this should be stated beside it.

5. **[does not affect a conclusion] The firing-rate test has little power (`hist10`, `kstest2`).** It compares two sets of 10 bar heights, and p falls below 0.05 only when D ≥ 0.6. "Reproduced" is weak support for similarity. On the authors' 18-session table, the test on the rates themselves gives p = 0.083, against 0.975 for the bars.

6. **[does not affect a conclusion] BK26 depends on the reference proportion (cell 38).** It has p = 0.0039 against the proportion found here (49.9%), but p = 0.114 against the paper's 55%. The outcome stays partial either way.

7. **[does not affect a conclusion] The port check omits the FIT slopes (cell 13).** It compares onsets, sums of squares and p-values, but not columns 7 and 8, which come after GESD outlier removal. It also covers only cells with onsets in both tables (334). The deciding FIT reading does not use GESD.

8. **[does not affect a conclusion] Invented onsets (cell 15).** The fall from 66.7% to 56.2% is attributed to removing the invented onsets. The two columns also differ in the onset search window (`code_window` true against false in `run_onset`), so the attribution is not fully isolated.

9. **[does not affect a conclusion] Claims file, reading (b) of Equation 3.** The Methods sentence prints V·(S − S̄)², with the speed outside the square. The claims file does not say which form it means, and `celltype_mult` squares the speed too. The variant puts every cell in the time class (cell 25). It is not the deciding reading.

10. **[does not affect a conclusion] Small unstated or loosely stated choices.**
    - Silent runs count as 0 in the mean peak rate (`features`). This is only a code comment, and it can matter only at 500 ms.
    - The shuffle seed is called "the claim's" (cell 45), but the claims file gives none. Five seeds agree.
    - Bins are centred, as in the code, not cut from treadmill start. Cell 21 shows the variant: 58.1% and 63.2%, the same CellType outcomes.

**No problem found in:**
- The core measures: onset search, regressions, chi-square, the KS p-values and GESD behaved correctly on synthetic input, and the chi-square returns 75.1 for the paper's counts.
- Synthetic time and distance cells, which were classified correctly in both session types, with and without truncation.
- The onset, FIT, ROC and firing-rate rules, which match the authors' scripts.
- Units and clock alignment, which are checked in cells 3 to 6.
- Leakage, which does not arise, as nothing is trained.

### C. What I could not check

- **Whether the 62-cell fixed-distance shortfall comes only from smoothing and invented onsets.** A table of the authors' cells that acb drops, by failed criterion, would show it.
- **The GESD-based slopes.** Adding columns 7 and 8 to the comparison in cell 13 would settle this.
- **The effect of invented onsets alone.** Cell 15 re-run with `code_window=True` for both columns would isolate it.
- **How sharp the ROC optimum is.** A bootstrap interval for the best threshold under acb would show whether −0.02 differs from 0.
- **The published author response, the eLife XML equations and the earlier script (commit a70d30f).** These are cited in the claims file or the notebook. They are not among my materials, and I did not look them up.
- **The figures' appearance.** I read the printed outputs, not the images.
