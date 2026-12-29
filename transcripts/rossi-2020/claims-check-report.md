**Checker:** `claims/rossi-2020.yaml: 24 claims, 19 quotes, 0 statistical values, 0 problems`

**Ready:** yes (`ready: true`). There were 22 claims; I kept every id, added two claims, and recorded the check under `checks`. Nothing is committed. The expected values already in the file match the paper.

## Changes, by claim
- **Header:**
  - The random seed can change some outcomes, so several seeds are run.
  - The paper never states the unit of analysis. Table 4's means and SEMs support windows pooled across subjects.
- **Every criterion using effect size (ES):** it now says that the two ES readings give the same number when both groups hold the same windows.
- **Six Table 1 and 2 value claims, and `table3-spearman-5min`:** I removed pass rules that are not in the paper, such as "16 of 20 values". Full reproduction now needs every value within tolerance.
- **`table2-rmssd-descriptive`:** "changes little" is not in the paper, so the statement now gives the table's values.
- **`table2-rmssd-agreement-no-missing`:** it now quotes the Discussion sentence that states the finding.
- **`sdnn-2min-small-es`, `sdnn-1min-larger-es`:** I removed a made-up bound on r from the first and corrected a rounded limit in the second.
- **`sdnn-no-systematic-error`:** it now covers only windows of 2 min or longer, as the paper's sentence does. The unit of the test is now named as open.
- **`rmssd-no-systematic-error` (new):** the paper reports this finding, but no claim judged it.
- **`rmssd-30s-trivial-es`, `rmssd-70-short-small-es`:** the first had a case with no defined outcome. The second lacked expected r, bias and RMSE.
- **`sdnn-bias-grows-shorter-window`, `fig1-ultrashort-lose-vlf`:** I replaced made-up margins with the order or ES class the paper's tables show.
- **`sdnn-window-length-over-missing` (new):** the Discussion concludes that window length affects SDNN more than missing values do.
- **`missing-values-small-effect`:**
  - It now quotes the Abstract, and notes that the Conclusions call the rMSSD effect "moderate".
  - The 0.2 bound on ES change is kept, but marked as the file's own choice.
- **`es-change-rmssd-vs-sdnn`, `rmssd-es-increase-50-70`:** the table arithmetic is now given for every reading, and the dependencies are completed.
- **`table3-spearman-5min`, `table4-5min-spectrum`:** the file wrongly said periodogram normalization cannot affect rank correlations. The normalizations are now separate readings.
- **`table4-vlf-totalpower-es`:** "only" now applies to total power alone, and the 80% rule is gone.
- **`table4-missing-shifts-bands`:** the direction is now stated for each band, and inconsistencies in Table 4 are noted.

## Still open
- **Missing-value simulation:** its parameters are in Morelli et al. (ref 23), which was not supplied. Every claim above 0% missing values depends on that paper or on a stated assumption.
- **Equations 1 and 2 and Figure 1:** they are not in the supplied text, and there is no PDF.
- **Systematic error test:** the paper gives no unit or n. If it used pooled windows, the r values it prints would be significant, against its own text. The two readings will probably disagree.
- **Inconsistencies in the paper:** the claims keep the printed values in each case.
  - The means in Tables 1 and 2 do not fit the printed bias.
  - The ES changes of 0.12 and 0.04 do not follow from the tables under any of the listed readings.
  - The LF/HF marks in Table 4 do not fit its own means and SEMs.
