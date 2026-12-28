**Verifier report, round 2: Maffei et al. 2020, Zenodo 4575702**

The attempt record holds 42 outcomes for the 42 claims: 18 reproduced, 4 partially reproduced, 4 not reproduced and 16 blocked. Cell numbers below are those of the round-2 notebook.

## 1. Outcomes and assumptions

**I agree with all 42 outcomes.**

I recomputed the inference from the resels, FWHM and F values now printed in cells 3 and 44–61, using the helper's formulas.
- **Whole-brain clusters:** all eight deposited-settings p-values and all eight dependent-bins p-values match the notebook to rounding.
- **Small volumes:** the main peak and cluster p-values match to rounding: PMvs/PMd, PMvi, left FFA, right pITS and TVSA.

**Ten outcomes carry `assumed: true`.** All ten state their assumptions, and the assumptions are reasonable.

| Assumption | Claims | Assessment |
|---|---|---|
| Pooled t, 209 df | the nine time-course claims | Reasonable: it is allowed by the criterion and is the only form that can be computed exactly. It is the more liberal choice, and this is stated. |
| Bin 1 = first FIR bin | the same nine; it changes the outcome of fig5a and fig4d | Reasonable, and supported by the Methods ("one TR at stimulus onset"). |
| Sign of each contrast | the same nine | Reasonable and disclosed. Cell 100 shows 19 of 19 phases agree. |
| ±1 weights | fig4g-shifted, fig4h, fig5b | Reasonable. The similar residual variances in cell 3 support it. |
| Peak-level correction | roi-language-ffa-pits | Reasonable, but it favours "reproduced". The Methods define "p-corr" as cluster-level, and the cluster level gives partial. Both facts are stated. |

`roi-rendering-absent` is rightly not marked as assumed, since it fails at both levels.

**Claims file.** I found no misreading that changes a test. Every quote matches the paper's text. As in round 1, the fig4d statement says "at an uncorrected threshold only", while the paper says "at a lower statistical threshold (p-uncorr < 0.05)". "Only" is the reader's word.

## 2. Sentences against the outputs

The numbers in the "Result" conclusions, the Summary, the README and the record's notes agree with the printed outputs, apart from these points. None changes an outcome.

1. **README:** "It takes about five minutes, nearly all of it reading from Zenodo." The outputs do not support this. Cell 1 prints 102 s for loading, and the execution timestamps span about two minutes.
2. **Record, deviations of the nine time-course claims:** "the t-tests whose degrees of freedom the paper prints are t(19)." This is not quite true, because the motion-energy test is t(78). Cell 0 limits the statement to "IFG-triang, behaviour", which is correct.
3. **Record, responses for the time-course claims:** "The conclusion and deviations now say that the pooled t was chosen because it can be computed exactly, that the sign of the contrast is assumed…". The deviations and cell 0 say this. The conclusion cells (73, 76, 79, 82, 85, 88, 91, 94, 97) say only that the pooled t is an assumption. They give neither the reason nor the sign.
4. **Cell 91 and the fig4g-shifted note:** these say which bins fail under reading (i) at r = −1 and r = +1, but not the consequence. At either extreme one language has no significant bin of its set (cell 90), so reading (i) would give not reproduced.
5. **Cell 59 and the roi-rendering-absent note:** neither mentions the whole-extent column of cell 58, where six of the nine spheres are significant. Cell 53 does use that column in support of roi-language-ffa-pits. It would strengthen "not reproduced" here.

**My round-1 reasons.** All 42 are given in my own words, verbatim. Their cell numbers refer to the round-1 notebook, and the record does not say so. For example, "Cell 16" is now cell 16 only for the first claim, "Cell 55" is now cell 72, and "cell 74" is now cell 103. A note should be added.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Form of the t-test decides some outcomes | Resolved: cells 0, 76, 82, 88 and 104 |
| 2. Level of the small-volume correction | Resolved: cells 53 and 59 |
| 3. Bin numbering decides fig5a | Resolved: cell 82, and also cell 88 for fig4d |
| 4. Sign of the contrasts | Resolved as far as the record allows: cells 0, 6 and 99–101 |
| 5. Correlated bins | Resolved: cell 6 says the independence assumption fails, and a variant is shown throughout |
| 6. Reading (i) of fig4g | Resolved: the outcome rests on reading (ii). See section 2, item 4 |
| 7. Paired t-tests in PMvi | Resolved: cells 96–97 |
| 8. Lingual gyrus correlations | Resolved: cell 94 |
| 9. pITS mostly outside the mask | Resolved: cells 44, 53, 59 and 65 |
| 10. "Independently of rendering mode" | Resolved: cell 73 |
| 11. Table 1 is read from the authors' own maps | Resolved: cells 0, 13 and 104, and the README |
| Section C: resels, SPM.mat text fields and file sizes | Resolved: cells 3, 4 and 11 |

**What remains that bears on a conclusion.** These are limits of the deposit, and all are disclosed.
- **Pooled t:** with the approximate t(19), fig4-iog-ots-like-fga and fig4d would be not reproduced, and fig5a would be partial.
- **Independent bins:** in the dependent-bins variant, the precuneus, left FGb and right IPS clusters, PMvi for rendering mode and right pITS for language all lose significance. The two effects that count against `roi-rendering-absent` also disappear, so that claim would be reproduced.
- **One gap in disclosure:** the ninth finding, on the rendering-mode effect in posterior ROIs, is stated against the paper's text without that last caveat. The README row for the same claim also omits it. I recommend adding it to both.

## 4. Critical findings

**No finding is rated `critical`.** Of the ten findings, three are `major`, two are `minor`, and five are about the paper and carry no severity. None gives `versions` or `fixed_in`.

I agree that none should be critical. The outputs show no wrong data: the F-maps follow from the deposited estimates (cell 3), and Table 1 is matched at every peak. The three `major` findings (missing all-stimuli analysis, participant images, and behaviour and clips) block analyses in a way a user would notice. The two `minor` findings (undocumented contrast direction and duplicate record) are also rated correctly. The cells they name (8, 10, 9, 11 and 12) show what they state.
