I wrote `claims/martinez-caballero-2025.yaml` with 21 claims. All 21 have a quote and a criterion, and 17 have statistics. The quote checker reports 0 problems. Nothing was committed.

No claim has an `expected` value: the text gives test statistics but no group means. F values are recorded under `statistics`, and the author must print theirs beside them.

**Text read**
- I read the open access full text from Europe PMC (PMC13506583): main text, Methods, legends and the supplement (.docx).
- Tables S1 and S2 are images in the text, so I read them from the worksheets and pictures embedded in the .docx.
- The paper links no code.

**Missing from the paper as supplied**
- **Table 1:** only its caption is in the text. It holds the two-way ANOVAs of the other plus maze measures. I tried Europe PMC and the publisher's page once each, and both failed.
    - `table1-closed-and-total-entries-increase` rests on it and is written from the Discussion, with two readings.
    - I continued because every other claim is stated in the main text or supplement. The other effects in Table 1 have no claims.
- **Figures 1 to 3:** no PDF was supplied, so I could not see them.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| Outlier screening | z within group, z over all mice, no removal, or every measure screened; matched to Table S1 and the degrees of freedom |
| Sums of squares (unequal groups, only "SPSS" named) | Type III (SPSS default) or Type II; this affects main effects only |
| Bonferroni family | within a level of the other factor (best supported) or all six pairs |
| Closed-arm and total entries "increased" | post-hoc against Control + Expl, or main effects |
| Mice in the Table S2 t tests | those kept for the discrimination index, or all |
| Mice in the place preference test (no exclusion threshold given) | all mice deposited with both values, or with outliers also removed |

**Where the paper disagrees with itself** (listed in the opening comment)
- **Open-arm interaction:** F(1,45) = 3.911 is reported as p < 0.05, but its p is 0.054. The criterion says that repeating these numbers exactly gives "partially reproduced".
- **Degrees of freedom:** they do not fit the listed outliers for open-arm time, grooming time and social interaction. They also differ between the discrimination index and Table S2, and within the place preference analysis.
- **Ages:** running starts on PND 21 in the abstract and PND 25 in the Methods, yet the mice are said to arrive on PND 42.

**Dataset description:** it lists a tail suspension test the paper does not report, and omits the object recognition test, which four claims need.
