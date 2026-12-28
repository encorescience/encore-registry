All three questions are answered and marked `answered: 2026-12-28`, and each one changed the claims file. I worked from the paper, its supplement and the Zenodo code and file listings, and did not open the dataset's data or the attempt's notebooks.

| Question | Claims file | Answer |
|---|---|---|
| `fig1d-chronic-reward-stability` | Changed: criterion | The code's rule for unpredicted rewards now applies to the larger sessions too. The weeks tested are 5 to 12, because the legend says "up to 12 weeks post-array implantation" and the code sets the axis to 5 to 12. Week 13 is reported but does not decide the claim. |
| `figs2d-correlation-distance` | Changed: session, source and statistics, here and in `figs2ef-no-bundle-crosstalk` | The deposit's folder for Figure S2D to F holds the files of 2022-11-18, so both claims now use that session, with 2022-11-23 as a variant. The printed rho = -0.24 (p < 0.001) and p = 0.41 are recorded. The rules that decide the outcomes are the same. |
| `figs3-targeting-errors` | Changed: source, data, where and a new criterion | The claim is now `data: elsewhere` (Zenodo, `SuppFig03.zip`). Its criterion uses the code's vector from planned to implanted position. |

**To keep in mind for the re-run:**
- **Week 13:** the question gave the results under both choices, including week 13 outside the band, before the range was fixed. The answer asks the attempt to say so.
- **Larger sessions:** that the dandiset now holds the task phase and cue signals is taken from the question. I did not check it.
- **Figure S3 thresholds:** the paper gives no test or number for this finding. The Kruskal-Wallis test and the 50 um threshold are my choices, marked as such and made without seeing the attempt's result.
- **Figure S3 planned positions:** the code reads them from calibration files that the deposit's folder does not list by name, so the attempt must say where it takes them from.

**Quote check:** `tools/claims_check.py` finds all 25 quotes and no schema errors. It reports one problem, which was there before these edits: the p-value 7.4e-07 in `fig7d-ventral-not-dorsal-jaw`. The paper prints it as 7.4×10^−7, so the value is right and only the format is missed.

Only `claims/vu-2024.yaml` and `questions/vu-2024.yaml` changed, and nothing was committed or pushed.
