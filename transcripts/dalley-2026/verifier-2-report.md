# Verifier report, round 2: dalley-2026-01

R = `recordings.ipynb` and T = `published_tables.ipynb`, with cell indices as handed over this round. I checked against printed outputs and code. I did not re-run anything or open any recordings. `docs/protocol.md` was not among my materials.

## 1. Outcomes and assumptions

The claims file and the attempt record both hold 101 claims, with the same ids. The record gives 47 reproduced, 10 partially reproduced, 11 not reproduced and 33 blocked. Without the registry's own link check, that is 46, 10, 11 and 33 of 100, as the README says.

**I agree with all 101 stated outcomes**, with these remarks.

**Outcomes changed since round 1**

| Claim | Now | My view |
|---|---|---|
| `fig1d-lobes`, `res-acute-culture` | reproduced | Agree, under reading (a) only (R18). |
| `fig5h-l5it-fi-slope` | reproduced | Agree. It is fragile, and the record says so (R92). |
| `fig6f-l6-passive-top` | reproduced | Agree (R107). |
| `res-morphology-no-covariate-effect` | not reproduced | Agree (T5). |
| `fig3m-l3-ephys-top-features` | partially reproduced | Agree. I had blocked it. ETA sets no minimum group, and 3 of 4 features are in the top four (R26). |
| `fig3m-l3-updown-ratio` | partially reproduced | Agree. The order holds, with q 0.16 (R27). |
| `figs6d-l3-burst` | reproduced | Agree by the letter. It is weak, with 13 cells (R28). |
| `fig4e-l4it4-broad-ap` | reproduced | Agree by the letter. It rests on two cells, 1.20 and 0.82 ms (R31). |
| `fig4e-l4-ap-kinetics-top` | not reproduced | Agree. Ranks are 9, 1 and 17 (R32). |
| `figs5g-l4-discriminability-ephys` | not reproduced | Agree by the letter. It rests on one pair (R65). |

**Agreed with a reservation**
- **`figs10c-np-latency`, `figs5h-across-l2-l3`, `fig7f-rin-basal-length`, `figs12-rin-apical-length`:** partial rests on the protocol's general definition, which I could not check. The strict reading, not reproduced, is now disclosed.
- **`fig1c-supertype-coverage`:** blocked is defensible, because the criterion ties the electrophysiology side to the deposit. But part 1 of the rule (R0) lets "a claim on the sample" use the metadata table, as its two siblings do. On that table the counts are 726, 45 and 318, with 39 supertypes among E cells or 40 with E or M (R15). The record should say why this claim is treated differently.
- **`fig6d-l6-classifier-ephys`:** blocked is right, since five seeds span 0.33 to 0.89 on 9 test cells (R98). See section 3 for how the rule came about.

**Assumptions (`assumed: true`, 10 claims).** All are stated and reasonable.

| Assumption | Claims |
|---|---|
| Time constant is the IPFX value | `fig2e-passive-subclass`, `fig6f-l6-passive-types`, `fig6f-l6-passive-top`, `fig3m-l3-ephys-top-features` (this one also assumes AP features from the long square alone) |
| Paper's features computed without the sweep criteria | `figs5g-l23-widest-range`, `figs5g-l4-discriminability-ephys`, `figs10f-l5it-ephys-heterogeneity`, `fig7e-l5it-rin-sag` |
| Both lobe tests count | `res-morphology-no-covariate-effect` |
| Glutamatergic background | `figs11d-l6b2-orexin` |

- In `fig6f-l6-passive-types` the assumption does not decide the outcome. The claim fails on input resistance (q 0.12), not on the time constant.
- `figs5g-l23-widest-range` also turns on the feature definitions. It is reproduced with the table's F-I and ISI definitions, and with the paper's own values for the same cells (R61). Neither its conclusion nor its record says so.

## 2. Sentences the outputs do not support

**Contradicted or overstated**
1. **R12:** "In the two cells that differ, baseline and input resistance still match, so the cell is the right one". For 591455711 the table's input resistance is NaN, so nothing can match. Its baseline is −84.56 against −85.66 mV, 1.3% apart (R10). The sentence holds only for 592485368.
2. **R0:** "The first column, "deposit", follows the Methods and decides." It does not apply the Methods' sweep criteria, as R131 itself says.
3. **R0:** "Below each table are the outcome with each donor left out, and the outcome in 100 random draws". The d' claims have 40 draws and no donor analysis (R61, R63, R65).
4. **README:** "Each outcome with every donor left out in turn, and under four versions of the features." This is untrue for the d' claims. It is also untrue for several claims in T, for example T5, T17, T32 and T76, and no claim in T has four feature versions.
5. **Record, `fig2f-l6b-ap`:** "This reflects the sample size more than the paper." Only 30 of 100 draws fail, and 70 reach at least partial (R41). "Weak evidence", as R42 says, is supported; "more than the paper" is not. My own B6 grouped this claim with the others and was too strong.
6. **Finding 15:** "L6 IT is the slowest subclass under both." R50 supports this for the mean over shared bins only. In the paper's table other subclasses are lowest in several bins. L5 ET is absent from both F-I tables.
7. **README:** "no file holds a cell identifier or type". 30 of 163 files name their cell in the source file name (R8, R125). Finding 2 words this correctly.
8. **Response to `figs10c-np-a-type`:** "The ratio is now computed for the seven files." R120 gives it for five files, four of them at +70 mV.

**Omissions that matter to a reader**
- **R131, "Differences":** it lists outcomes that change with the sweep criteria and with AP averaging, but not with the table's feature definitions. Three change: `figs5g-l23-widest-range` to reproduced (R61), `fig5h-l5-firing-features` to partial (R80) and `fig5h-l5it-fi-slope` to partial (R92).
- **R81, `fig5h-l5-firing-features`:** it does not say that 63 of 100 draws fail, or that the paper's full table is only partial (R80). The record does.
- **R66 and the record, `figs5g-l4-discriminability-ephys`:** neither says that the paper's full table also fails at the deciding setting, with L6 IT Car3 1.88 against L4 IT 1.87 (R65).
- **R84, `fig5h-np-excitability`:** it does not say that L5 ET, one of the three subclasses compared, is absent.
- **R131 and README, "about as large" for shuffled d':** fair for L2/3 IT (0.82 against 1.03). In L5 IT the observed mean is about twice the shuffled one (1.27 against 0.58, R60).

**Stated but not printed in either notebook**
- What the dataset's description says (finding 1).
- That the NEMO page lists no download (R121).
- That no file gives depth, lobe or paradigm. R125 prints truncated field lists for five files only.

All other "Result" sentences, both summary tables, the README counts and the remaining notes match the outputs.

**My round-1 reasons.** All 101 are present. The table reasons are verbatim, with 20 extended from section B. Two gaps:
- **`figs10b-l5-supertypes-harder-ephys`:** my B4 also said that the result is "partially reproduced" by the letter, because the order holds. That sentence was dropped.
- **B12:** its point on `fig7e-l5it-rin-sag`, `fig7f-rin-basal-length` and `figs12-rin-apical-length` is answered in the responses but missing from the reasons.

For the six claims moved from blocked to tested, `agrees: true` refers to the round-1 outcome. My agreement with the new outcomes is given above.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 tested or blocked | Largely resolved by one stated rule. See below. |
| B2 partial rules | Resolved by disclosure (R56, R63, R113). |
| B3 lobes, cultures | Resolved. |
| B4 layer 5 supertype classifier | Resolved. It was run: 0.400 at seed 42 (R22). |
| B5 noise in d' | Resolved, with shuffled labels (R60 to R65). |
| B6 sample size | Resolved, except the wording for `fig2f-l6b-ap`. |
| B7 F-I current axis | Resolved (R50). |
| B8 claims file misreads the code | Handled in the analysis by running both binnings. The criterion still attributes binning above rheobase to `electrophysiology_utils.py`. The record says a question was filed, which I cannot see. |
| B9 type III | Resolved (R35, R36). |
| B10 chirp features | Resolved by disclosure (R4, R131). |
| B11 omnibus gate | Resolved in the code. The sweep-criteria variant of `fig7e-l5it-rin-sag` is now partial (R110). |
| B12 source of values | Resolved in the conclusions. |
| B13 imputation leak | Resolved as finding 6. |
| B14 missing outcome, 326 cells | Resolved (T5, T18). |
| C1 to C5 | C2, C3 and C5 resolved. C1 is partly met by three example cells (R6). C4 is met where the ratio can be read. |
| C6, C7 | Open: the protocol and Table S2 were not supplied. |

**What remains that bears on a conclusion**
1. **Timing of the rule.** R0 says only that part 3 was adopted after its results were seen. Part 2's limit on one test cell was also written down after round 1, when the 0.889 for `fig6d-l6-classifier-ephys` was known. The record says this part "does not depend on the result", but not that it came later. This does not change my view that the claim is blocked.
2. **Part 1 of the rule is applied loosely.** It asks for at least one cell of every type the criterion needs. L2 IT_7 is absent from `fig3g-l2it1-2-excitability`. L5 ET is absent from claims that compare all subclasses, such as `fig5h-np-excitability` and `fig2f-l6it-slowest`. I accept these as tested, but the rule should say that a missing comparison group does not block.
3. **`figs5g-l23-widest-range`** should state that it also depends on the feature definitions.
4. **R12** needs correcting. The link itself is not in doubt, given the agreement of dates, sexes, donors and the other features (R8, R9).

## 4. Critical findings

**No finding is rated `critical`.** Of the 15 findings, 1 to 3 are `major`, 4 is `minor`, and 5 to 15 have no severity. None gives `versions` or `fixed_in`.

I would not raise any to `critical`:
- **Findings 1 to 3 (missing cells, no identifier, few voltage-clamp files):** `major` is right. They block or change main analyses, and a user would notice. The outputs are R123, R125 and R127.
- **Finding 4 (200 kHz, PLACEHOLDER):** `minor` is right. The rate is correct in the files (R129).
- **Finding 5 (supertype column of `ephys_features.csv`):** this is the nearest candidate, since the labels are wrong (T86: 958 of 1044 differ). But it concerns the authors' repository, not the dandiset. The file's own subclass column also exposes it, because only 28% of supertypes fit their subclass. If rated, I would say `major`.

R130 found no recording deposited twice: no shared feature values, spike waveforms or start times.

Finding 10 names no cell. It rests on the paper's text and figures, and no output shows it.
