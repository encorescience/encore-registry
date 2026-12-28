No outcomes changed in round 1. The verifier agreed with all 34: 26 reproduced, 3 partially reproduced, 2 not reproduced and 3 blocked. Its opening line counts 25 and 4, but its own table gives 26 and 3; I recorded the table and noted the miscount. The entry re-ran from a clean environment with 0 errors, and nothing is committed.

## Corrected
- **`fig2c-vglut3-tph2-decrease`:** the write-up now says the claim is not reproduced under both outlier readings set in advance. It also says that leaving out mouse `d2_3` partly relies on the paper's own printed result. The outcome and its assumption stand, as the verifier found the assumption reasonable.
- **`suppfig2e-epm-increases-vdg`:** I read the figure's dots again, and 13 of 14 mice agree with the record. `Suppl_9` is 91.3 in the record and about 104 in the figure, which would give p = 0.041. The outcome stays not reproduced, because the test uses the deposited values.
- **ROUT (the paper's outlier test):** I checked the code against the original article.
  - The article rules out the percentile rules behind the lowest and highest p-values the verifier quoted for `d2_3`.
  - My code tested one rank too few. I fixed that, and no flag changed.
- **`supptable3-ddrn-non-tph2-cfos`:** the text now says that leaving out both mice is a third reading, not in the claims file, and gives the evidence against it. The outcome is unchanged.
- **ACC column order finding:** I lowered it from critical to major, because the record cannot settle which order is right.

## Added
- **Outputs the verifier asked for:**
  - the workbook's own text
  - the ROUT group values with thresholds
  - the standard error comparison for the PVN and ventrolateral PAG
  - the EPM ventral dentate gyrus values beside the figure's
- **Tukey check:** a table sets all 15 printed Tukey p-values against each way of forming the comparisons. Four match none of them.
- **New minor finding (number 15):** the day 5 sheet's normalised block scales dorsal DRN measures inconsistently. The marked outlier is left out of the saline mean for c-Fos but kept for the other three measures.
- **Two questions for a reader**, in `questions/collins-2025.yaml`: the number of mice behind `supptable3-ddrn-non-tph2-cfos`, and the printed t for `suppfig2d-epm-increases-ddg`. Neither can change an outcome.

## Not done
- The significance marks in the main figures are still unchecked, because those figures were not supplied.
- The record cannot show whether the deposited or the published PVN, ventrolateral PAG and `Suppl_9` values are correct. Only the paper's authors can answer that.
