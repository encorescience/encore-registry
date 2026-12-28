I wrote `claims/mes-2020.yaml`: 35 claims, and the quote checker reports 0 problems. The RNA-seq claims will probably be blocked, because the paper names no archive for its reads or counts.

**Text read**
- I read the version of record from Europe PMC (PMC7029906): the main text with Methods, and supplement 1 (Tables S1 to S6).
- There was no PDF and there were no figure images, so figures were read only through their legends. The paper links no analysis code.
- **Dataset exposure:** the paper text file also contains a dump of supplement 2, which is the dataset itself. I did not read it. A listing of headings showed me its two sheet names, "Morphometric data" and "Gene expression data".

**Claims**

| Group | Claims |
|---|---|
| Growth | 9 |
| qPCR | 18 |
| RNA-seq and GO categories | 8 |

All 35 have quotes and criteria, 26 have statistics, and 2 have expected values with tolerances.

**Details the paper leaves open, with the readings named**
- **Outlier removal (chi-squared test, 95%):** the set tested and any repetition are not stated. There are five readings: as deposited, or tested within groups or over all values, once or repeated. The one that gives the paper's residual df decides.
- **Sums of squares:** the type is not stated. Models with an interaction use types III and II, and type III decides claims of absence, as an assumption. Models without one use adjusted effects, with sequential as a variant.
- **ANOVA type:** the Figure 1 legend says repeated measures and the Methods say two-way. The Methods are followed, and the residual df fit them.
- **pcna "at both three and eight weeks":** no test per time point is reported. The readings are an overall effect with higher means at both times (this decides), or Tukey at each time.
- **RNA-seq samples:** there are 4 fish per group in the Methods and 5 in the Results, and any removed outliers are not named. The readings are all samples, or only those shown in Figure 4.
- **GO background set:** the readings are the 27,171 analysed genes or all 48,436.
- **Heat map clustering:** the paper does not say samples were clustered, so two readings are named.
- **My own cut-offs:** where the paper says "several" or gives no rule, I set one (at least three, or half the categories). Some partial-reproduction cut-offs are also mine. The GO "half" rule is marked as my choice.

**Missing from the paper**
- The growth-rate equation is missing from the extracted text. I used the standard form, with 21 and 56 days.
- The directions of the time effects on body mass and growth rate are not stated.

**Inconsistencies in the paper**
- **syt Dl interaction:** p is printed as 0.001, but its F gives 0.0096.
- **pcna and neurod in the Vv:** the two effects in each model have different residual df.
- **GO category counts:** the Results give 194 and 271, the Abstract 195 and 272, and Table S5 lists 193 rows.
- **Table 3:** several p-values differ from Table S6.
- **Starting fish:** the t-test implies 223, but two tanks of 110 make 220.
