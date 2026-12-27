# Verifier report, round 2

Cell indices count every cell from 0. The attempt record and claims file both list 36 claims: 27 reproduced and 9 blocked.

## 1. Outcomes and assumptions

**I agree with all 36 outcomes.**
- **Tested claims:** each of the 27 meets its own criterion in the printed output (cells 13 to 91).
- **Blocked claims:** the nine need reads, counts or RPKM values, which the item does not hold (cell 10).
- **SGR claims:** `sgr-higher-with-exercise`, `sgr-no-difference-three-weeks` and `sgr-time-effect` are reproduced only because the criterion says to use SGR "as deposited". Their notes now open by saying so.

**Assumptions.** Seven outcomes have `assumed: true`. Each assumption is stated, and I find each reasonable.

| Claim | Assumption | Support |
|---|---|---|
| initial-mass-no-difference | Reading (a) decides, as none gives 221 df | All five readings give p ≥ 0.24 (cell 13) |
| body-mass-no-treatment-main-effect | Type III decides | Returns the paper's F = 2.54. Type II would give not reproduced, p = 0.004 (cell 19) |
| syt-dl-no-time-effect | Type III decides | Type II agrees, p = 0.087 (cell 43) |
| bdnf-vv-higher-with-exercise, bdnf-vv-no-time-effect | Reading (a) decides, as none gives 32 df | Both F values match (cells 61, 64) |
| pcna-vv-no-effects | 26 df is right, not 23 | The sheet gives 26 (cell 79) |
| neurod-vv-no-effects | 28 df is right, not 32 | The sheet gives 28 (cell 91) |

**Independent check of reading (a), not in the notebook.** I read the marker coordinates from the vector graphics of Figures 2 and 3 in the PDF the notebook cites.
- All 12 panels plot exactly as many points as the sheet has values, 390 in all.
- Each panel's sorted values agree with the deposited ones to within 0.008 on the plotted scale.
- The paper therefore plotted exactly the deposited expression values. bdnf Vv has 33 points, so its residual df is 30.

**Claims file against the paper.** I found no misreading.

## 2. Sentences checked

The numbers in the "Result" conclusions match the outputs. These sentences are unsupported, incomplete or loose. None changes an outcome.

1. **README:** "the notebook's robustness table shows every claim under every reading". The table (cell 94) has the 26 ANOVA claims only. `initial-mass-no-difference` is missing, and so are the nine blocked claims. The heading of cell 93, "Robustness of every tested claim", has the same fault.
2. **Summary, cell 103:** "the deposited values return the paper's residual df in every ANOVA but those of bdnf in the Vv". The paper also prints 23 df for pcna Vv treatment and 32 for neurod Vv treatment. The sheet gives 26 and 28 (cells 79, 91).
3. **Cell 62 and the bdnf-vv-higher-with-exercise note:** "Figure 2f of the published PDF prints 30 residual df for the time effect of the same model, so 32 is a misprint."
   - The same panel prints 32 for the treatment effect, which is the effect this claim tests. The text should say so.
   - The conclusion still holds, because the panel plots 33 points.
4. **Summary, cell 103:** "Only the treatment effect is secure: the other three p values cross 0.05 when the sampling days move by up to two days."
   - The absence of an interaction is just as stable over those days (p = 0.197 to 0.412, cell 28).
   - The two single-time results also depend on the outlier reading, which the Summary and README omit. The three-week p is 0.10 to 0.85 under (b) to (e). The eight-week p is below 0.05 under (b), (c) and (e). Cells 29 and 32 do say this.
5. **Cell 35 and the sgr-time-effect note:** "comes from dividing by 21 days". The column divides by 100/21, so it multiplies the log gain by 0.21 (cell 5).
6. **Summary, cell 103:** "The SGR column is wrong for eight-week fish". It is also mis-scaled for three-week fish, at 0.0441 of the defined rate (cell 5). Finding 1 states this correctly.
7. **Cell 0:** "**Outside inputs.** None." The notebook also uses the published PDF for the SGR equation and the figures, and queries item 11447808 (cells 5, 10, 102).

**Statements that no output shows**
- **Archive searches:** the searches for raw reads (cell 11 and the blocked notes) are not printed. Cell 11 says they were not run in the notebook. The blocked notes do not.
- **Figure readings (cell 102):** these were made by eye. I confirmed them from the PDF: the highest points, the 0 to 0.15 axis of Figure 1b, the letters, the df in Figures 2f and 3c, and the SGR equation.

**My round-1 reasons.** The record gives them faithfully, in my words, with elisions marked. Two notes:
- The cell numbers in them refer to the round-1 notebook and no longer match. The record should say so.
- My B7 said the claims file did not mention the tank confound. That was wrong, as its opening comment does. The author's correction is right.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, deposited SGR is not the paper's SGR | Resolved. Stated first in the three conclusions, and in the Summary and README |
| B2, source of t(221) | Resolved. Cells 6 and 13 reproduce my values, worded as likely and not proven |
| B3 and B4, dependence on outlier readings | Resolved (cells 94, 95 and the conclusions) |
| B5, pcna at both times | Resolved (cell 71) |
| B6, 32 df for bdnf Vv | Resolved, except for the omission in section 2, item 3 |
| B7, one tank per treatment | Resolved |
| B8, blocked claims | Resolved (cell 11) |
| B9, MD5, type II for SGR, start-length SD | Resolved |
| Section C: equation, AICc, residuals, figures | Resolved (cells 5, 97, 98, 101, 102) |

**What remains that bears on a conclusion**
- The exact sampling days are unknown. By the paper's definition, the SGR time effect and both single-time comparisons stay unsettled.
- `bdnf-vv-higher-with-exercise` is marginal: p = 0.049, above 0.05 under every outlier removal, and 0.052 on log values.
- `neurod-dm-decreases-over-time` is fragile: p = 0.076 under (d), 0.99 under (e) and 0.10 on log values.
- Treatment cannot be separated from tank.

The conclusions or the Summary disclose all four. Whether values were removed before deposit is still unknown, but the figures show that none was removed between deposit and plotting.

## 4. Critical findings

**No finding is rated `critical`, and I would not raise any to it.** Findings 1 to 4 are `major`, 5 and 6 are `minor`, and 7 to 12 have no severity.

- **Finding 1 (SGR column):** this is the closest to critical, because the values are wrong and look plausible.
  - The file does show the error. Every cell holds the formula `/(100/21)`, and the masses needed to recompute the rate sit beside it (cell 5). `major` is right.
  - Someone who loads only the values would not see it, so the finding should say that the formula reveals it.
- **Finding 2 (summary rows):** cell 6 shows it. I would rate it `minor`, as the formulas and values such as 0.33 g make it evident and the rows are easy to drop.
- **Finding 3 (∆Cp labels):** cell 7 supports it. It is a wrong label, which the rating rule puts at `minor`. `major` is defensible, because reading the label literally reverses every effect.
- **Versions:** findings 1 to 6 name versions 1 and 2. Cell 3 shows the same MD5 for both, so each problem in the workbook is in both. No finding gives `fixed_in`.
- **Finding 9 (printed statistics):** it names no notebook cell. Cells 40, 61, 79, 88, 91 and 102 show its content.
