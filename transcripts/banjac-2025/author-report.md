I tested all 35 claims: 33 are reproduced, two of them on an assumption, and 2 are not reproduced. None is blocked. The entry check gives 0 errors, the notebook runs from a clean environment, and the handover package is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| `fig2a-basal-calls-fewer-in-wky` | reproduced |
| `fig2b-basal-line-by-type-interaction` | reproduced (F = 7.51, printed 3.71) |
| `fig2b-basal-type-order` | reproduced |
| `fig3a-calls-line-effect` | reproduced |
| `fig3a-calls-line-by-treatment-interaction` | reproduced |
| `fig3a-amph-increases-calls-both-lines` | reproduced |
| `fig3a-wky-fewer-calls-each-treatment` | reproduced, **assumed** |
| `fig3a-wky-fewer-calls-first-and-fourth-amph` | reproduced |
| `calls-wky-first-to-fourth-amph` | reproduced (interaction F = 31.28, printed 8.52) |
| `calls-w-no-change-first-to-fourth-amph` | **not reproduced** (paired p = 0.0005, 0.0014 corrected; 12 of 12 rats rise) |
| `calls-w-raised-by-first-amph` | reproduced |
| `calls-wky-not-raised-by-first-amph` | reproduced |
| `calls-morph-no-effect` | reproduced |
| `fig3b-locomotion-line-effect` | reproduced |
| `fig3b-locomotion-treatment-effect` | reproduced |
| `fig3b-locomotion-interaction-trend` | reproduced |
| `fig3b-amph-increases-locomotion-both-lines` | reproduced |
| `locomotion-first-to-fourth-amph-both-lines` | reproduced |
| `locomotion-morph-no-effect` | reproduced (W rats, first against fourth: p = 0.048 uncorrected, 0.14 corrected) |
| `locomotion-wky-raised-by-first-amph` | reproduced |
| `tables3-call-types-under-amph` | reproduced |
| `table1-trill-overall-treatment-only` | reproduced |
| `table1-fm-overall-line-only` | reproduced |
| `flat-overall-no-predictor` | reproduced |
| `table2-trill-fourth-treatment` | reproduced |
| `trill-first-no-treatment-association` | reproduced |
| `fm-flat-no-predictor-by-administration` | reproduced |
| `cpp-morph-wky-15min` (OSF data) | reproduced, **assumed** |
| `cpp-no-other-preference` (OSF data) | **not reproduced** (W rats, 5 min: F(2,66) = 3.72, p = 0.029) |
| `fig6-spt1-wky-less-sucrose` | reproduced |
| `fig6-spt2-wky-less-sucrose` | reproduced |
| `spt2-no-drug-effect` | reproduced |
| `supp-anticipatory-calls-line-only` | reproduced |
| `supp-anticipatory-locomotion-line-effect` | reproduced |
| `supp-anticipatory-trill-flat-no-predictor` | reproduced |

- **Place preference result:** the W result at 5 min is weak. It has p = 0.088 corrected over the three times, and 0.053 with compartment as a repeated factor.
- **"No predictor" claims:** the FM, flat and first-administration trill models pass because Wald tests cannot find an effect when every rat in a group calls. Likelihood-ratio tests find strong treatment effects in those models.

## 2. Dataset, assumptions and questions

**Problems in the data**
- **Critical:** the `FM` column in `USVs_FINAL.xlsx` has the wrong count for the rat in 15 of 216 sessions. The OSF counts, listed with annotation filenames, give the paper's Table S3 means. No outcome changes.
- **Major:**
  - `other` includes FM calls, although the paper defines it as excluding them.
  - `Distance_moved` covers less than 590 s of the 600 s in 30 sessions, 29 of them WKY and one only 6 s long.
  - Rat W8's 246 g water reading is not flagged. Leaving W8 out gives the paper's printed SPT1 statistics.
  - The place preference data are missing from Zenodo.
- **Minor:** some labels are garbled (`Amphetamineetamine`), and three rats have wrong or empty totals in the sucrose table.

**The paper should also be listed on OSF:ekxm2.** The authors deposited data for this paper there, including the only place preference tables. In those tables the drug side is the left compartment for 11 of 12 AMPH rats in each line, although the Methods say it was counterbalanced.

**Assumptions**
- The printed Figure 3a post hoc p-values are uncorrected, because p = 0.0249 matches exactly. With the correction, the SAL comparison has p = 0.075 and the claim would be partially reproduced.
- The place preference post hoc test is the Welch test, which the Methods name. The corrected paired test gives p = 0.069.

**Questions for the paper's authors**
1. Are the printed post hoc p-values corrected, and over which comparisons?
2. Which post hoc test was used for place preference?
3. Which test supports "no change" in the calls of W rats?
4. How were F(2,140) = 3.71 and F(2,60) = 8.52 computed?

I asked no reader questions.

## 3. Protocol points

1. **A second deposit by the same authors:** the protocol says to list it under `inputs`, but findings can only be filed against listed datasets. I recorded problems on the OSF side as `about: paper`.
2. **OSF in `entry.yaml`:** the OSF page asks for an entry relation, while the protocol asks for `inputs`. I used `inputs` and put the file hashes in the notebook header.
3. **A faulty column in the pinned dataset:** the protocol does not say whether to test on it as deposited or corrected. I tested it as deposited and showed the corrected result beside it.
4. **Severity of a partly visible error:** the FM error shows in the file only where FM exceeds the total. I rated it critical.
5. **"No effect" claims that pass because the test cannot detect one:** the rule gives "reproduced". I followed it and said so in the notes.
6. **Assumptions when readings disagree:** the claims file prefers one reading but still lists both. I marked the outcome `assumed`.
7. **Breakdown by animal:** this does not apply when each rat is one data point. I plotted every rat.

## 4. Runtime and failures

The notebook takes 25 to 40 s, and the session about 20 minutes. No run failed and nothing was cut for time. I did not see main Figures 1 to 6, because only the text and the supplement were supplied.
