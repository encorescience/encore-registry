**Verifier report, round 2: van den Berg & Ma (2018), DRYAD:nf5dr6c v3987**

The claims file has 37 claims, and the attempt record has 37 outcomes: 20 reproduced, 5 partially reproduced, 1 not reproduced and 11 blocked. I read the notebook's printed outputs and did not re-run anything. Cell indices count from 0 in the notebook supplied for this round.

## 1. Outcomes and assumptions

**I agree with all 37 outcomes.** No value that decides an outcome has changed since round 1.

- **Reproduced (20):**
  - Theory and simulation: `theory-resource-falls-with-set-size` (cell 15), `fig2de-example-set-size-effect` (18), `p0-zero-for-fixed-precision` (21), `tau-optimum-near-zero` (24), `fig5b-change-detection-regimes` (27), `fig5d-change-detection-set-size` (30).
  - Fits and model comparison: `fig2bc-e5-errors-widen` (38), `fig3b-model-accounts-for-set-size` (41), `aic-power-law` (53), `aic-variable-precision-needed` (61), `aic-nonparametric` (64), `fig3c-resource-estimates-match` (67), `aic-parameter-free-cost` (70), `fig2s1-excluded-data-sets` (77).
  - Total resource and E7: `fig3d-resource-per-item-decreases` (81), `fig3d-model-total-resource-non-monotonic` (84), `fig3d-total-resource-non-monotonic` (88), `n-peak` (91), `p-peak-predicted` (92), `fig4a-e7-model-fit` (100).
- **Lenient reading:** `fig3b`, `fig2s1` and `fig4a-e7-model-fit` hold only on the lenient reading (b), which the record now says. In `fig2s1` the Rademaker data also meet reading (a).
- **Partially reproduced (5):** `fig3a-best-and-worst-fits` (45), `table2-parameters-e1-e7` (48), `aic-fixed-resource` (55), `aic-equal-precision-variants` (58), `fig4a-e7-precision-rises-with-probability` (97).
- **Not reproduced (1):** `fig6-binary-feedback` (33). It must be read with the variant at lambda = 0.0082, which meets the whole criterion.
- **Blocked (11):**
  - `aic-sims-cost` and `table3-cross-validation` are blocked because the Sims equation is not available.
  - The other nine need E8 or E9.
  - Three of those nine carry `blocked_by: other`, where the claims file expected `data_missing`. The record explains this, and I accept it.

**Assumptions (`assumed: true`).** Only the two equal-precision claims carry it. The assumption is that the trial likelihood has no floor. It is stated, and I still find it reasonable:

- The Methods formula has no floor.
- The equal-precision cross-validation matches the paper only without it (55.84 against 47.86, paper 56 ± 4.7, cell 73).
- The record says that both readings were run before one was chosen, and gives the outcomes under the floor.

No other outcome needs the flag. `n-peak` and `p-peak-predicted` stay in tolerance with the floor under reading (a).

**Claims file.** I found no misreading that changes an outcome. The printed `discretize_gamma` (cell 7) confirms that tau is a scale parameter.

## 2. Sentences the outputs do not support

None of these changes an outcome.

1. **Variants said to be run that were not (record, `fig2s1-excluded-data-sets`, deviations).**
   - "that reading is run as a variant" and "The finely integrated cost is run as a variant and gives the same outcome."
   - Cell 77 fits these four data sets once only, with no floor and the 50-bin cost.
   - The accompanying statement about the two best starts agreeing to 0.08 is also not shown for these 97 subjects.
2. **Variants run but not shown for the claim (record, deviations).** These carry the same boilerplate, but their cells print the main arm only.
   - `fig2bc-e5-errors-widen` (38) and `fig3a-best-and-worst-fits` (45): the floor.
   - `fig3d-resource-per-item-decreases` (81) and `fig4a-e7-precision-rises-with-probability` (97): the floor and the fine cost. "Gives the same outcome" is therefore not printed for either.
3. **Agreement of starts (record, many deviations).** "the two best starts agree to within 0.08 log likelihood units in every subject and model". Cell 10 prints this for the 67 subjects of E1 to E6 in the main arm. It leaves out E7, the non-parametric model and the Bays model.
4. **Lambda bound.**
   - Cell 50: "one subject each (S12 and S6) has a fit at the code's upper bound of lambda". The record says "S12 of E1 and S6 of E7 have lambda at the code's upper bound of 1".
   - Cell 48 prints largest values of 0.9636 (E1) and 0.9983 (E7), and its test is `lam > .9`. S6 is effectively at the bound. S12 is near it, not at it.
   - My round-1 report made the same mistake.
5. **Number of Matlab files (record, `aic-sims-cost`).** "none of the five Matlab files in the deposit names Sims". Cell 7 lists six: `fit_model.m`, `create_fig_2D.m`, `create_fig_2E.m`, `create_fig_3A_bottom.m`, `create_fig_3A_top.m` and `create_fig_6.m`. The conclusion holds for all six.
6. **Effect of the floor (record, finding 6).** "For the equal-precision models it changes the mean AIC differences by about 6 to 15 points." This holds for four of the five differences. The rational against power-law difference moves by 0.03 (−4.09 to −4.12, cell 58). The named cell, 34, shows only the floor line, not these numbers.
7. **Figure 3A script (record, finding 5).** "as create_fig_3A_top.m does". Cell 34 prints only the bottom script, so no output shows what the top script calls.
8. **Overlap comparison (cell 43).**
   - "By overlap the rational model does better, with 28 of 36 set sizes for each statistic against 22 and 18 for the fixed-resource model."
   - The numbers are right, but the equal-precision rational model also overlaps at 28 of 36 for variance (cell 41). It falls behind only on kurtosis (7 of 36).
   - Only two of the three equal-precision models were tested here.
9. **Kurtosis overlap (cell 101).** "the s.e.m. ranges overlap at five of six for each". This is true for variance and E[cos 2e]. The normalised kurtosis overlaps at 6 of 6 (cell 100), as the record says.
10. **Count of code mismatches (cell 105, Summary).** "three of its lines disagree with the paper". The record's findings and cell 34 give a fourth, the random starting points.
11. **Run time (README).** "about seven minutes". Cell 103 prints 315 s, a little over five minutes.
12. **Rational fit under the floor (record, `n-peak`).** "readings (a) and (b) match and (c) does not". This is true in the main arm only. With the floor, (b) misses at 3.30 and the rational fit over 40 subjects is inside at 3.67 (cell 91).

I found no other unsupported sentence. A few statements rest on work outside the notebook: the web and OSF searches, the preprint, the publisher's refusal and the order in which readings were run. I could not check those.

**Round-1 reasons in the record.** They are my words, condensed. Joining my table entries with the numbered problems and section C did not change any meaning. Two omissions are harmless:
- my grounds for accepting the no-floor reading;
- the E2 beta values.

The cell numbers there are those of the round-1 notebook, as the record says.

## 3. Status of round-1 points

| Round-1 point | Status |
|---|---|
| 1. Likelihood floor | Resolved by disclosure in the conclusions, Summary, README and record. The dependence itself remains. |
| 2. Figure 6 parameter | Resolved. Cell 33 prints the limit of 0.0168, and cell 34 prints the typed-in points 1.025 and 0.96. |
| 3. Lenient "well" criterion | Resolved. The failure of reading (a) is stated, and other models were tested (cell 41). |
| 4. Lambda near the bound | Resolved: 0.0311 for E7 and 0.0986 for E1. The wording needs the correction in 2.4. |
| 5. E2 parameters | Disclosed as unexplained; not solved. |
| 6. Saturating stand-in | Mostly resolved. The largest loss is now 2.00. Best starts still differ by up to 1.4, which bears on no outcome. |
| 7. "Fine" column | Resolved (cell 10). |
| 8. Conclusions left in | Resolved according to the author's response. It does not bear on this round. |
| 9. Items at N = 7 | Resolved (cell 31). |
| C2. Deposited code | Resolved (cell 7). It confirms the 50-bin cost, the bounds, the floor and the scale reading of tau, and shows no Sims cost. |
| C3. Per-subject AIC differences | Resolved. No single subject drives the misses (cells 55 and 58). |
| C4. Nesting | Resolved. The smallest advantage is 0.0097 over 74 subjects (cell 10). |
| C1, C5. Data not re-run; published figures not seen | Still open on my side. |

**What remains that bears on a conclusion:**

1. Both equal-precision outcomes depend on the floor. Only the paper's authors can settle it.
2. The opposite sign against the equal-precision power law (−4.09 against +2.0) is unexplained under either reading.
3. The larger fixed-resource difference (16.85 against 13.9) is unexplained.
4. The E2 parameters and lambda in E1 are unexplained.
5. Three "reproduced" outcomes rest on a test that worse-fitting models also pass.
6. Whether 0.08 in the Figure 6 legend is a misprint needs the authors, though the evidence for it is strong.

The false variant statement for `fig2s1` (2.1) should be corrected or the variants run. It affects how robust that outcome is said to be, not the outcome.

## 4. Critical findings

One finding is rated `critical`, **number 1**, the copied subjects. It names the output `finding-copied-subjects`, which is cell 4.

- **What cell 4 shows:** 15 entries in each of E2 to E6, against 8, 12, 6, 13 and 13 subjects. There are 7, 3, 9, 2 and 2 exact copies, 23 in all, and every one is a copy of an E1 or E3 entry.
- **What other cells show:**
  - The first entries are the right ones and match the public benchmark trial by trial (cell 5).
  - The paper's averages did not include the copies (cell 49: E2 beta would be 1.21 against 0.0133).
- **What is not printed:** "nothing in the files says so". Cell 7 shows no readme in the zip, and cell 3 prints each file's source field. No cell lists all the variables in the `.mat` files.
- **Rating:** I agree with `critical`. Data are filed under the wrong experiment, and an analysis that takes every entry comes out badly wrong. The entry counts differ from the paper's Table 1, and some copies have other set sizes, so a careful user could notice. The files themselves give no warning.
- **Versions:** the finding gives no `versions` or `fixed_in`. The notebook says that Dryad lists only one version.

I would not raise any other finding to `critical`. `Major` for the absent E8 and E9 (finding 2, cell 6) and `minor` for the undescribed variables (finding 3, cell 3) are right.
