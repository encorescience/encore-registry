## A. Outcomes

There are 36 claims in the claims file: 27 tested and 9 blocked. By each claim's own criterion, I find 27 reproduced and 9 blocked.

"Reading (a)" is the values as deposited. It gives the paper's residual df for 24 of the 27 tested claims. The other three use (a) as the claims file's stated fallback.

| Claim | Outcome | Reason |
|---|---|---|
| initial-mass-no-difference | reproduced | Cell 12, (a): t(215) = 1.169, p = 0.244. No reading gives 221 df, so (a) is the fallback. All readings give p > 0.05. The paper's statistic is not matched on fish alone (B2). |
| body-mass-time-effect | reproduced | Cell 14: F(1,203) = 68.62, p = 1.6e-14 (paper 68.6). |
| body-mass-no-treatment-main-effect | reproduced | Cell 16, type III: F = 2.536, p = 0.113 (paper 2.54, 0.11). Type II gives p = 0.004, so this rests on the stated type III assumption, which the matching F supports. |
| body-mass-higher-eight-weeks | reproduced | Cell 18: interaction F = 4.712, p = 0.031. E8 > C8, Tukey p = 0.0021. |
| body-mass-no-difference-three-weeks | reproduced | Cell 20: Tukey p = 0.987 (paper 0.99). |
| sgr-higher-with-exercise | reproduced | Cell 22, deposited SGR: F = 8.156, p = 0.0047. C8-E8 p = 0.0071. By the paper's own SGR definition, C8-E8 p = 0.068, which would be partial (B1). |
| sgr-no-difference-three-weeks | reproduced | Cell 24, deposited SGR: p = 0.528. By the paper's definition p = 0.034, the opposite result (B1). |
| sgr-time-effect | reproduced (by the letter only) | Cell 26, deposited SGR: F = 334.4. By the paper's definition F = 0.16, p = 0.69. The published effect comes from the wrong divisor (B1). |
| sgr-no-interaction | reproduced | Cell 28: F = 0.290, p = 0.591. By the paper's definition p = 0.29, which agrees. |
| syt-dl-control-three-weeks-highest | reproduced | Cell 30: treatment F = 7.696, interaction F = 7.810 (p = 0.0096). C3 exceeds every group, Tukey p = 0.016, 0.004, 0.025. |
| syt-dl-no-time-effect | reproduced | Cell 32: F = 3.351, p = 0.079. |
| syt-dm-no-effects | reproduced | Cell 34: p = 0.34 (time), 0.74 (treatment). |
| syt-vv-higher-with-exercise | reproduced | Cell 36: F(1,28) = 6.059, p = 0.020, positive. |
| syt-vv-no-time-effect | reproduced | Cell 38: p = 0.61. |
| bdnf-dl-no-effects | reproduced | Cell 40: p = 0.74, 0.43. |
| bdnf-dm-no-effects | reproduced | Cell 42: p = 0.19, 0.83. |
| bdnf-vv-higher-with-exercise | reproduced (fragile) | Cell 44, (a) by fallback: F(1,30) = 4.221, p = 0.0487, positive. The paper prints 32 df, but the F matches. Readings (b) to (e) all give p > 0.07. |
| bdnf-vv-no-time-effect | reproduced | Cell 46, (a) by fallback: F = 0.424, p = 0.52. |
| pcna-dl-higher-with-exercise | reproduced | Cell 48: F(1,25) = 5.154, p = 0.032, positive. |
| pcna-dl-higher-at-both-times | reproduced | Cell 50, deciding reading (i): overall p = 0.032, exercised mean higher at both times. Reading (ii) fails: Tukey p = 0.17 and 0.63. |
| pcna-dl-no-time-effect | reproduced | Cell 52: p = 0.90. |
| pcna-dm-no-effects | reproduced | Cell 54: p = 0.44, 0.66. |
| pcna-vv-no-effects | reproduced | Cell 56: 26 df, p = 0.60, 0.47. |
| neurod-dm-decreases-over-time | reproduced | Cell 58: F(1,31) = 4.752, p = 0.037, three weeks higher. |
| neurod-dm-no-treatment-effect | reproduced | Cell 60: p = 0.17. |
| neurod-dl-no-effects | reproduced | Cell 62: p = 0.70, 0.106. The paper prints 0.12 for F = 2.77. |
| neurod-vv-no-effects | reproduced | Cell 64: 28 df, p = 0.15, 0.16. |
| rnaseq-mds-separates-treatments | blocked: data_missing | No reads or counts in the item. |
| rnaseq-1772-genes-differ | blocked: data_missing | Same. |
| rnaseq-plasticity-pathway-genes-up | blocked: data_missing | Same. |
| rnaseq-glutamate-up-gaba-mixed | blocked: data_missing | Same. |
| go-categories-overrepresented | blocked: data_missing | No gene-level results or GO annotation in the item. |
| go-up-plasticity-proliferation-cognition | blocked: data_missing | Same. |
| go-down-plasticity-proliferation | blocked: data_missing | Same. |
| go-down-apoptosis | blocked: data_missing | Same. |
| heatmap-clusters-by-treatment | blocked: data_missing | No per-sample expression in the item. |

**Archive check for the blocked claims**
- The Figshare API lists one file in both versions: `rsos191640_si_002.xlsx`, 38,178 bytes, same MD5. It holds only morphometrics and qPCR. No part of the nine claims can be tested from it.
- The companion item, Figshare 11447808, holds the supplement docx, which is also under `paper/`. Its Tables S3 and S4 list the significant genes only (923 and 849 fold-change values), and S5 and S6 list the resulting GO categories.
- These are the paper's outputs, so checking the counts against them would be circular.
- The GO claims could at most be rerun conditionally, from the S3 and S4 gene lists plus outside annotation, under the "all 48 436 genes" background.
- The paper's data availability statement gives no sequence accession. One title search of ENA for *Salmo salar* studies found no match.

**Independent check**
- The workbook under `paper/` has the same MD5 as the pinned file, so I recomputed from it without downloading the dataset.
- A separate model-comparison calculation gave the notebook's type III F for all 14 measures.
- `anova` and `tukey` gave the same SGR results as the notebook. `drop_outliers` behaved correctly on synthetic data.

## B. Problems

1. **[affects a conclusion]** Deposited SGR is not the paper's SGR (cells 5, 22, 24, 26, 28; `sgr`, `show_definition`).
   - Every row uses `/(100/21)`, including the eight-week fish. The column is therefore total log growth times a constant, not growth per day.
   - The claims file says to use SGR "as deposited", so the outcomes stand by the letter. Its criterion did not anticipate the error.
   - With 21 and 56 days, reading (a), the time effect disappears (p = 0.69), the three-week difference becomes significant (p = 0.034), and the eight-week difference does not (p = 0.068).
   - The treatment effect (p = 0.0004) and the absence of an interaction hold.
   - The conclusions for sgr-time-effect, sgr-no-difference-three-weeks and sgr-higher-with-exercise must say this prominently.
   - The two Tukey results also depend on the outlier reading and on the exact days: C3-E3 ranges 0.020 to 0.054 and C8-E8 0.047 to 0.102.

2. **[does not affect a conclusion]** The source of the paper's t(221) is not found (cells 6, 12).
   - The notebook gets t = 0.970 only with all 7 summary rows: Student at 222 df, or Welch at 221.1 df.
   - I find that Student's test with one of the two duplicate control averages dropped (row 222 or 223) gives t(221) = 0.971, p = 0.333. That matches the paper with the test it names.
   - The published test therefore very probably included averages, SDs and SEMs as if they were fish. This should be stated as likely, not proven.

3. **[does not affect a conclusion]** Several positive results depend on no outliers being removed.
   - bdnf Vv treatment loses significance under every removal reading (cell 44).
   - syt Vv treatment loses it under (e), p = 0.061 (cell 36).
   - neurod Dm time loses it under (d) and (e), and under time-first sequential sums, p = 0.052 (cell 58).
   - syt Dl becomes partial under (d), where C3-E8 p = 0.057, and fails under (e) (cell 30).

4. **[does not affect a conclusion]** Two absence claims reverse under some outlier readings.
   - neurod Dl treatment has p = 0.025 under (b) and 0.013 under (c) (cell 62).
   - neurod Vv treatment has p = 0.032 under (b) and (c) (cell 64).
   - Reading (a) decides by its df and matches the paper's F.

5. **[does not affect a conclusion]** pcna-dl-higher-at-both-times is supported only as an overall effect plus the direction of the means (cell 50). Neither time point is significant alone. C3 has only 4 values. The Abstract's "after both three and eight weeks" is stronger than the data show.

6. **[does not affect a conclusion]** The printed 32 df for bdnf Vv cannot come from the deposited data (cells 44, 46). The sheet has 33 values, which gives 30 df, while both F values match the paper. A misprint is the likely explanation.

7. **[does not affect a conclusion]** Each treatment was one tank (Methods, Swimming exercise regime), so treatment is confounded with tank and fish are not independent replicates. Neither the notebook nor the claims file says so.

8. **[does not affect a conclusion]** The nine blocked claims appear only as rows in the opening table, with cell 10 as evidence. The notebook does not mention the companion item, Tables S3 to S6, or any search for raw reads.

9. **[does not affect a conclusion]** Smaller points in the code and text.
   - `workbook` checks the MD5 against whatever Figshare currently lists, not a fixed value.
   - `show_definition` prints only type III F values; I checked type II for (a) and it agrees.
   - Cell 4 treats start length as matching the paper, but the SD is 6.5 mm against the paper's 5 mm.

**Claims file against the paper.** I found no misreading that changes a test, and every quote is in the paper's text. The "as deposited" SGR rule conflicts with the Methods definition for these data (B1). It should be reported, not corrected here.

## C. What I could not check

- **SGR equation:** it is missing from the text under `paper/`. I did not open the outside PDF that `mes.py` cites. The variable definitions fit the form used. A quotation of the equation in the notebook would settle it.
- **Exact sampling days:** the paper gives only weeks, so the corrected SGR p values near 0.05 stay uncertain.
- **Outlier removal before deposit:** the sheet does not say why 5 to 14 values per measure are missing. No output could settle this without the raw Cq data.
- **AICc model choice and the sex term:** the notebook does not run the comparison that the paper used to drop sex. A table of AICc with and without sex and the interaction would have allowed a check.
- **Model diagnostics:** residual or normality output is absent, although the paper says all data reached normality.
- **Figure panels:** no images were available, so statistics and letters printed in Figures 1 to 3 were not compared.
- **Protocol and archive notes:** `docs/protocol.md` and `docs/archives/` were not in the directory. I followed your message and the public Figshare API.
