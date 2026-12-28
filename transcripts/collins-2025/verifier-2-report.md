## 1. Outcomes

I agree with all 34 stated outcomes. The attempt record lists 26 reproduced, 3 partially reproduced, 2 not reproduced and 3 blocked. The claims file has the same 34 claims. The opening line of my round-1 report (25 and 4) was a miscount, and the record is right to use my table (26 and 3).

**Outcomes marked `assumed: true`**

| Claim | Stated? | Reasonable? |
|---|---|---|
| fig2c-vglut3-tph2-decrease | Yes: cells 75 and 77, Summary, README, record | Yes, with the stated limit that it partly uses the result being tested. Under both pre-set readings the claim is not reproduced (F = 0.537, p = 0.59, cell 76), and this is now said everywhere it should be. |
| supptable3-ddrn-non-tph2-cfos | Yes: cells 58 and 60, Summary, README, record | Yes. O2 alone also gives reproduced; O1 alone and all 37 mice give partially reproduced (cell 59). |

- **fig2c:** the Fig. 2 legend also gives CON n = 5 on day 2, so leaving out a CON mouse would also give 36 mice. The notebook tests only the six day 2 SAL mice. From the group means and SEMs in cell 76, I estimate that dropping any one mouse from another group gives a treatment F of at most about 0.8. The choice of `d2_3` stands.
- **supptable3-ddrn:** the paper's SEM for day 5 SAL is 6.2. The deposited values give 6.2 with the n formula only when `d5_10` is left out (6.97 × √(4/5), cell 59). This supports the assumption against the table's legend, and the notebook does not mention it.

**Other outcomes that depend on a choice**
- fig2b-vglut3-negative-increase uses the restored day 5 order. It is not marked as an assumption, which is right, because the other columns confirm the order for all 18 mice (cell 11).
- fig2b-triple-labelled-increase-day2 holds under T2 and not under T3. This is stated, and the criterion accepts either.

**Claims file:** I found no misreading of the paper that bears on an outcome. Every quoted passage is in the paper's text. Its suggestion that the dorsal dentate gyrus p may be one-sided is superseded by the data (t = 2.844, cell 122), as the notebook says.

## 2. Sentences against the outputs

The "**Result:" cells, the Summary and the README agree with the printed outputs. These sentences do not, or go further than the outputs. None changes an outcome.

1. **Record, finding 11:** "match none of the families tried (closest T1, 0.204 and 0.032)". Cell 28 shows closer values. For 0.0382, T2 on day 2 gives 0.1074 and T1w gives 0.1733. For 0.0017, T1w gives 0.0260. "Match none" is correct; "closest T1" is wrong.
2. **Cell 16:** "the SAL mice stay at 1.32-fold". This comes from the method, not the data. Cell 15 minimises the summed mismatch, which has tied solutions, and reports the worst pair of one of them. Pairing the SAL values printed in cell 15 by rank gives a worst mismatch of 1.17-fold. CON and DIS stay at 1.07-fold.
3. **Record, finding 9:** "The tabs described as raw data hold per-mouse percentages". This is not true of the hippocampal columns, which finding 6 and cell 17 show to be mean counts.
4. **Record, finding 10:** `DD2_10` of day 5 "is itself flagged here only at Q above 2% and for one of its four marked measures". Cell 22 shows that c-Fos is also flagged, above Q = 12.7%. Cell 23 states this correctly.
5. **Record, finding 15:** the raw values "give the paper's F values when the mouse is left out before scaling". This holds for c-Fos and c-Fos/TPH2 (cells 35 and 38). The TPH2 and TPH2-negative rows also need `d2_5` out (cell 20).
6. **Cell 75:** "the printed F, which only this exclusion gives". Only day 2 SAL mice were tested (cell 76). The record's wording, "No other day 2 SAL mouse", is accurate.
7. **Cell 29:** "as all values are on the same side of 0.05". This is true of the printed and T1 values quoted there, but not of every family in cell 28 (PLC under T3 on day 2 is 0.133).
8. **Record, table1-tph2-number-unchanged:** the dDRN DIS mean "matches without d2_5". This is correct (I get 102.3 from the values in cell 22), but no cell prints it.

**My round-1 reasons:** the record gives them in my words, condensed, with the numbered problems attached to the right claims. Two small points remain:
- The cell numbers in them refer to the round-1 notebook and no longer match this one. The record should say so.
- My remark that O2 may differ from Prism in other borderline cases was dropped from the fig2c reason. Cell 23 covers its substance.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. fig2c rests on `d2_3` | Resolved. The pre-set result is stated in the result text, Summary, README and record. |
| 2. suppfig2e, `Suppl_9` | Resolved. Cell 24 prints all 14 values beside the figure's; 13 agree within 0.3. |
| 3. ROUT threshold and percentile rule | Resolved (cells 22 and 23). The rank loop in `cfos.py` now follows the step the docstring describes. |
| 4. Third reading for supptable3-ddrn | Resolved. |
| 5. Strength of the two reorderings | Resolved (cell 14). |
| 6. Fitted vlPAG and PVN values | Resolved. They are labelled a diagnosis, and the SEM comparison is added. |
| 7. T1 mismatches | Resolved by cell 28, apart from the "closest T1" wording above. |
| 8. Dorsal dentate gyrus t | Resolved (cell 123). |
| 9. 29 residual degrees of freedom | Resolved (cell 20). |
| Workbook text and raw group values | Resolved (cells 5 and 22). |
| Main figures | Open. They were not supplied to either of us. |

**What remains that bears on a conclusion**
- **fig2c:** only the authors can say which mouse was left out and by what rule. If `d2_3` was not, the outcome is not reproduced.
- **supptable3-ddrn:** the same question applies to `d2_5`. The alternative outcome is partially reproduced.
- **table1-vdrn-cfos-increase:** the source of the printed 0.0382 and 0.0017 is unknown.
- **suppfig2e and vlPAG:** each outcome rests on one cell whose deposited value differs from the one behind the published statistics. The record cannot say which value is right.

The questions for the first three are already in the record. I could not see `questions/collins-2025.yaml`, `docs/protocol.md` or the transcripts folder.

## 4. Findings rated critical

Two findings are rated critical, numbers 1 and 3. Neither gives `versions` or `fixed_in`, and the record has one version.

**Finding 1, VGLUT3-negative column, day 5 (`finding-vglut3-negative-order`, cell 11)**
- **Shown:** yes. Cell 11 prints 2 of 18 mice matching as deposited and 18 of 18 after sorting. From its table, 16 values are beside the wrong mouse, 12 of them beside another treatment.
- **Not in the named cell:** the F values are in cell 73 (cell 20 also shows the restored ones). They are correct, but need `DD2_1` of day 2 left out, which the finding calls only "the same mouse".
- **Rating:** critical is right. Values are filed under the wrong subject and treatment, and nothing in the file says so. The test as deposited comes out wrong (SAL against DIS p = 0.147, against 0.0047 restored).

**Finding 3, dorsal DRN c-Fos column, day 2 (`finding-ddrn-cfos-pairing`, cell 15)**
- **Shown:** yes. Cell 15 prints 10 of 19 mice off by more than 30%, a worst mismatch of 10.42-fold, a day 5 maximum of 1.26-fold, and 1.07-fold for CON and DIS after re-pairing.
- **Wording:** the finding does not mention SAL, where the notebook prints 1.32-fold. With the rank pairing in section 2 it is 1.17-fold, which fits the finding better. "Appear to be shuffled within treatment" is suitably cautious.
- **Rating:** critical is right. Values are beside the wrong mouse with no note, so any mouse-by-mouse analysis comes out wrong. Group means and the paper's ANOVAs are unaffected, as the finding says.

**Other ratings**
- I agree with major for finding 2 (ACC order). The evidence is the match with Table 2, and the record cannot settle which order is right.
- I would not raise any other finding to critical.
