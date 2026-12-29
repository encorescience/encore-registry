# Verifier report, round 2: Chu, Chien & Hung (2014) on CRCNS pvc-5

"[n]" is a cell index of the current notebook. The claims file and the record both hold 54 claims, in the same order. The record has 15 reproduced, 13 partially reproduced, 12 not reproduced and 14 blocked. I did not download the data or re-run the notebook.

## 1. Outcomes and assumptions

**I agree with all 54 stated outcomes, for M1 only.** The five where I disagreed in round 1:

| Claim | Now | My view |
|---|---|---|
| `fig6hi-raw-peak-declines` | partially_reproduced | Agree. |
| `fig6lm-cs-weak-decline` | partially_reproduced | Agree. The log result turns on the smallest strengths (p = 0.17, or 0.034 without those under 0.0002) [64]. |
| `table1-od-non-significant` | reproduced | Agree. The 3.5.4 quote is in the paper and supports the cross-validated test. |
| `firing-rates` | reproduced | Agree, if the protocol rule is as the record quotes it. `docs/protocol.md` was not among my materials. Only reading (b) matches, and its unit set is incomplete. |
| `fig8-od-pair-types` | partially_reproduced | I withdraw my not_reproduced. One of the two parts holds in every configuration [45]. |

**Claims file.** `fig8-od-pair-types` still misreads the paper. The paper says "many significant pairs are contra–contra"; the criterion asks for "the most". The record reports this and does not correct it.

**Assumptions (`assumed: true`, 11 claims).** All are stated, and all are reasonable.
- *OD sign* (`fig1de-od-depth`, `fig8-od-pair-types`, `fig8-layer4-od`): now has independent support from Figure 1D, r = +0.86 against −0.86 [41].
- *O4(a) p-values* (`table1-cs-single-factor-variance`, `cv-distance-single-factor`, `vertical-diagonal-distance`): the argument against O4(c) is sound.
- *Cross-validated test* (`table1-od-non-significant`): sound.
- *All pairs as the pair set* (`fig8-depth`): sound, and shown to matter.
- *20 fits* (`table3-reduced-betas`): sound.
- *Mixed variants count as partial* (`fig6hi-raw-peak-declines`) and *log and raw strength equally supported* (`fig6lm-cs-weak-decline`): both are judgement calls, stated as such.

**Missing or uneven marking.**
- `model-selection-three-factors` is not marked, and its notes omit a reading. Under O4(b), CP ends with STRF and color only, and CS with color only [141]. No model then ends with the three tunings, so the outcome would be not_reproduced. The finding on undefined p-values also omits this claim from its list of affected outcomes.
- `firing-rates` and `color-strongest-predictor` depend on the reading chosen but are not marked.
- "One matching reading is enough" is applied to `firing-rates` but not to `fig6lm-cs-weak-decline`, where the untransformed reading alone would give reproduced. The record should say why.

## 2. Sentences against the outputs

The outcome tables in [160] and the README match the record in all 54 rows, and the totals are right. The printed numbers support the "**Result:" conclusions, except as listed here.

**Not supported, or overstated**

1. **[160], Summary:** "It stays below the paper's with recomputed correlations and without the smallest strengths, though it is then positive for strength."
   - Without strengths under 0.0002 it is −1.41% [153]. It is positive only with the 0.0005 cut or recomputed strengths.
2. **[160], Summary:** "an outcome that depends on the choice is marked as resting on an assumption."
   - Not true of `firing-rates` [52], `color-strongest-predictor` [108] or `model-selection-three-factors` [141].
3. **[160], Summary:** "The claims that rest on differences in that measure fail with it."
   - Too general. `fig11ef-distance-adds-nothing` rests on such a difference and is reproduced. `fig11ad-order-of-factors` is partial.
4. **[124]:** "This holds for the deposited correlations only."
   - The deposited values are not uniform either. Without strengths under 0.0005, the likelihood ratio test finds distance for CS (p = 0.031), and model selection keeps it [153]. The paper's own test still finds nothing at any of the five seeds [154]. The `fig11ef-distance-adds-nothing` notes, the Summary and the README omit this.
5. **[139] and notes of `vertical-diagonal-distance`:** "Neither predicts strength (p 0.18 or higher)."
   - True only of the training-fit p-values. The fit to all pairs gives p = 0.031 for diagonal distance alone and 0.051 to 0.058 for vertical [138].
   - "Four other seeds … agree" was checked only for vertical distance alone and CP.
6. **[157], row `table3-reduced-model-variance`:** "not reproduced", with no qualification.
   - With "window, both" the CP value is 12.3% [153], inside 12.9 ± 1.29. CS still fails (4.8%), so the outcome need not change. The table and the notes should say so.
7. **Notes of `fig6hi-raw-peak-declines`:** "The effect has the paper's sign and size throughout."
   - The sign holds. The size does not: r = −0.049 in set (c), and −0.039 for the file's raw peak over the 428 pairs [58]. Both are outside −0.1 ± 0.05.
8. **Notes of `fig7-significant-fraction`:** "only plus or minus 25 ms in one train on different channels (443) is within the tolerance."
   - The same reading restricted to Tag = 1 gives 442, also within [55].
9. **Notes of `table1-cp-single-factor-variance`:** "The order of SF/phase/orientation and distance is the same in all pair sets and over five seeds."
   - True in [99]. In [105], at another claim's seed, sets (b) and (c) put SF/phase/orientation above distance, which would meet the partial rule. The margin in set (b) is 0.03 points. Set (a) is stable over all seeds shown.
10. **README:** "correlogram peaks match each unit to a sorted cluster on its channel."
    - This holds for 67 of 68 units; the unit on channel 127 has none [3].
11. **[0]:** "The MD5 sum of the file read is that of `crcns-pvc5.zip`".
    - [1] prints the published checksums only. No MD5 of the file read is computed.

**My round-1 reasons.** All 54 are given in my own words. The table reasons match my report exactly, and problems B1 to B11 are each attached in full to one claim. The record does not carry my section C, "Could not check".

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, log strength | Resolved. Both transforms are judged. |
| B2, deposited against recomputed values | Resolved as a check. Most model claims are rerun under all four O6 readings [153, 154, 156]. |
| B3, very small strengths | Resolved. They do drive the negative CS values, and this is now a finding [18]. |
| B4, OD sign | Resolved [41]. |
| B5, criterion wording | Open. Referred to a reader. |
| B6, power | Resolved. The conclusion says the CS test says little. |
| B7, seed dependence | Resolved for `fig11ef-tunings-add`: 5 or more of 6 occurs in 0 of 100 redraws [156]. The other affected claims are flagged. |
| B8, O4(a) | Partly resolved. The effect of O4(b) on model selection is not stated. |
| B9, `Tag = 0` | Resolved. Stated as an assumption. |
| B10, unit match | Resolved. Stated as inferred. |
| B11, train jittered | Resolved. Now stated in [15] and as a deviation. |
| C, unit placement | Resolved. Of eight placements, only the one used fits the spike files [5]. |
| C, STRF similarity definition, supplement, M2 | Cannot be resolved from the deposit. |

**What remains that bears on a conclusion**

- **The main claim depends on whose correlations are used.** With recomputed values, distance adds to CS on shared splits at every seed. The paper's test finds it in 15 to 30 of 100 redraws, and the likelihood ratio test finds it for both CP and CS [153, 154, 156]. The record, Summary and README say this openly. The result without strengths under 0.0005 should be added (item 4).
- **Several outcomes would change with recomputed values:** `cs-shuffled-near-chance`, `table1-cs-single-factor-variance`, `table1-best-predictors`, `cv-distance-single-factor`, `model-selection-three-factors` and `table2-likelihood-ratio`. `table1-cp-single-factor-variance` would change under one reading. These are disclosed in [157] and the notes. Keeping the authors' values as primary is reasonable.
- **Six model claims were not repeated on recomputed values,** as [157] says. They include `vertical-diagonal-distance` and `distance-equal-sampling`, which bear on the role of distance.
- **The wording of the `fig8-od-pair-types` criterion** is still open.
- **The Figure 6L axis limit (about 0.0002)** motivates one cut-off. I could not render the PDF this round, so I did not check it.

## 4. Critical findings

**No finding is rated `critical`.** Of the 16 findings, six are major, four are minor and six carry no severity. None gives `versions` or `fixed_in`.

I would not raise any to critical. The two nearest candidates are correctly `major`:
- **Finding 2, 39 zero heights [12]:** the output shows what it states. The zeros are visible in the values, and all 39 pairs have Tag = 0.
- **Finding 16, 31 significant pairs with very small heights [18]:** the output shows what it states, including at most 2 of 31 significant when recomputed. The problem can be seen by comparing the file's own variables.
