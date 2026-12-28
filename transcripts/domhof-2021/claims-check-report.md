I checked the claims file against the paper and corrected it in eight places. It is ready for an attempt.

**Checker result:** `claims/domhof-2021.yaml: 29 claims, 29 quotes, 2 statistical values, 0 problems` (it read 28 claims before my edits).

I also read the paper's code (jugit parcellation-modelling, commit 92db808) to check the method details the file takes from it.

**Changes, by claim**
- **gamma-better-than-gaussian:** the file said the code has no normal fit, so it treated one as a standard choice. In fact `DataSheetAtlas.py` fits both gamma (loc 0) and normal to values pooled across subjects and scores them with the KS test, as the Supplementary Data Sheet describes. The criterion now follows that code. "On average" is read as the mean KS over the 19 parcellations, and the per-subject fit is reported but not judged.
- **fig5-subject-correlations-across-parcellations:** the file left open whether the FC vectors hold 800 subject-session values or 200 subject means. The Figure 5 code (`emp_correlations`) settles it: 800 values over the four sessions. I removed the open reading and marked the decision rule as fixed here.
- **fig5ef-craddock38-lower, fig6b-subject-gof-correlations:** the source cited paragraph 4; the quoted sentences are in paragraph 3. Both now say paragraph 3.
- **fig6b-subject-gof-correlations, figs8-subject-rho-negative:** the decision rules are not the paper's, and the criteria now say they are fixed here.
- **fig4-granularity-inverse-better:** the paper says the linear fit on N "did not lead to higher explained variances", but the criterion still counted the claim as reproduced if 3 of 14 measures fit better on N. Reproduced now needs none; up to 3 counts as partial.
- **figs7-granularity-removed-pc1:** the text says granularity was regressed out of all the quantities, but the code's loop skips SC degree shape. The text is now the main reading and the code a variant. The comparison values now include the paper's own 77% and 81%. Which earlier model gap must shrink is named as open, with two readings: the PC1 gap of Figure 7C (30 points) or the two-PC gap of Figure 7E (4 points).
- **fig7b-pc2-shape-loadings (added):** this Discussion finding from Figure 7B had no claim: all three shape parameters load negatively on PC2, and global efficiency loads positively. Because a component's sign is arbitrary, the criterion fixes it by the sign of the PC2 regression coefficient on goodness-of-fit. Which model sets that sign is named as open.

The other method details the file attributes to the code match it, including the Figure 7A significance bound (136 tests, 17 degrees of freedom), the group dataset, and the PCA and regression functions.

**What remains open** (recorded in `checks`)
- Numbers shown only in figures cannot be read from the text: the R² values of Figures 4, 9 and 10, the bars of Figure 8A and the Figure 6A medians. No main-text PDF is under `paper/`. Claims on them are judged against thresholds the file sets itself, each labelled in its criterion.
- The model claims need all the grid searches rerun with the paper's code, because no simulated output is deposited. The C++ noise generator is platform-specific, so the paper's values can only be approached, not matched exactly.

**Ready:** yes (`ready: true`). Only `claims/domhof-2021.yaml` changed, and nothing is committed. Shell dotfiles, `.idea`, `.vscode` and a `scripts` folder showed up as untracked files during the session, though the tree was clean at the start; I did not create or touch them.
