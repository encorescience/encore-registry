`claims/banjac-2025.yaml` is written, and the quote checker finds 0 problems. I did not commit it.

**Text read**
- The version of record (Europe PMC, PMC12686103), with Methods, Tables 1 and 2 and legends, plus Supplementary file 1.
- No PDF of the main text was supplied and I did not see any figures. Claims rest on the text, tables and legends.
- The paper links no code. I listed the OSF project it cites by folder and file type only: 13 xlsx files, no scripts. I opened no data files.

**Claims:** 35 in total. 34 have quotes and 1 is marked `inferred` (Table S3 means). 20 have statistics, 19 have expected values, and all 35 have a criterion.

The two place preference claims are `data: elsewhere` (OSF ekxm2). The registry's match record finds no place preference file on Zenodo.

**Details left open, with the readings named**

| Detail | Readings |
|---|---|
| Log transform of zero counts | ln(N+1), or ln(N) with zeros set to 0 |
| Bonferroni | corrected over the comparisons each criterion names, or uncorrected; the printed p = 0.0249 matches an uncorrected test on the Table S1 values (0.0252) |
| WKY call ANOVA, F(2,60) | administration repeated (error df 33), or observations independent (error df 66); neither gives 60 |
| "MORPH did not affect" | MORPH against SAL, and first against fourth dose; both must be non-significant |
| Effects of the first dose alone (Discussion only, no test printed) | the Methods' post hoc test, against SAL |
| Logistic models where every rat in a group called, or none did | Wald p decides, as in the paper's tables; likelihood-ratio test shown as a variant |
| Second sucrose test, Type III contrasts | sum-to-zero, or R's default |
| Place preference post hoc test | paired or Welch t-test |
| Anticipatory trill and flat model | one model per line (decides if they differ), or the full model |

**Missing from the paper**
- Test values for the claims of no effect (morphine, flat calls, drug effect on sucrose, other place preference times) and for the first dose alone.
- Which rats were left out of the F(2,60) test, and of the second sucrose test (error df 63 printed, where two missing rats give 64).
- The Figure 4 percentages, which are only plotted, so no claim covers them.

**Inconsistencies noted in the file**
- An interaction with p = 0.0451 is called a trend.
- Two supplementary tables are both numbered S5.
- The Methods and Results describe different ANOVAs for place preference.
