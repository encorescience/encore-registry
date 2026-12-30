**Round 2 verification, taylor-2025-01**

Counts from the claims file and the attempt record: 33 claims, 33 outcomes. 17 are reproduced, 5 partially reproduced, 7 not reproduced and 4 blocked. The README table and the notebook summaries give the same outcomes.

Cell numbers are 0-based. R = `reproduce_taylor_2025`, I = `ica_and_distance_checks`, G = `geometric_variants`.

## 1. Outcomes

I agree with all 33 outcomes as the criteria are written. One is lenient.

| Claim | Outcome | Agree | Basis |
|---|---|---|---|
| preprocessing-epochs-kept | not reproduced | yes | Mean 8.67 (a) or 8.53 (b), limit 8.217 (R16) |
| preprocessing-channels-interpolated | reproduced | yes | 1.533, max 5 (R20) |
| supp-c-no-exclusions | reproduced | yes | At most 12 errors and 5 bad channels, at least 20 epochs (R23) |
| supp-b-ica-64-components-fail | partial | yes | 0.00% against 96.08%; eye component only with 32 (I5) |
| supp-b-ica-lowpass-similar | reproduced | yes | 0.376 µV, below 0.861 and 0.914 (I8) |
| fig2d-model-rdm-correlation | reproduced | yes | 0.614, limit 0.627 (R26) |
| fig4-h1-wasserstein-positive | reproduced | yes | 0.0363, BF 508 (R29) |
| fig4-jaccard-correlation | not reproduced | yes | 0.0402, above Wasserstein's 0.0363 (R32) |
| fig4-partial-wasserstein | partial | yes, lenient | Only the median passes (0.0146, limit 0.013). The HDI includes zero and Jaccard is higher (R35) |
| fig4-partial-jaccard | not reproduced | yes | +0.0228, wrong sign (R38) |
| fig4-h2-wasserstein-above-jaccard | not reproduced | yes | Both BFs 0.54 (R41) |
| fig4-noise-ceiling | partial | yes | 0.235 to 0.387; only the order holds (R44) |
| supp-f-prior-sensitivity | not reproduced | yes | Pattern holds for 0 of 50 values. The robustness itself does hold, and the notes say so (R47) |
| supp-d-controls-do-not-explain | not reproduced | yes | -0.0143 against +0.0229 (R65) |
| supp-d-visual-size-early | reproduced | yes | All five HDIs above zero, partials smaller (R68) |
| supp-d-letter-frequency-late | reproduced | yes | Both readings hold (R71) |
| supp-d-no-phonological-effect | reproduced | yes | All four HDIs include zero (R74) |
| supp-d-all-channels-similar | partial | yes | Jaccard partial +0.0015, so (b) fails; no phonological effect (R77) |
| fig5a-early-peak | reproduced | yes, marginal | Jaccard 0.1204, limit 0.12 (R50) |
| fig5b-partial-peaks | partial | yes | Jaccard peak at 290 ms (R53) |
| fig5a-poi-difference | reproduced | yes | +0.0117 (+0.0104 with the 220 ms bin), largest at 140 ms (R56) |
| fig5c-evidence-periods | reproduced | yes | Lowest BF 753.7, later median 1.23 (R59) |
| fig5a-jaccard-negative-late | reproduced | yes | 57 and 44 of 60 bins (R62) |
| fig7-invariance-no-gain-poi | not reproduced | yes | Jaccard RS lies above "-" by 0.005 to 0.006 (G7) |
| fig7a-p1-gromov-lowest | reproduced | yes | Reading (b) only (G10) |
| fig7b-p1-jaccard-variability | reproduced | yes | 0.113 against 0.051; S best (G13) |
| fig7b-jaccard-translation-worst | reproduced | yes | Second lowest (G16) |
| fig7-wasserstein-outperforms-jaccard | reproduced | yes, weak | Reading (b) only, 10 of 16; the planned window gives 4 of 8 (G19) |
| fig7a-gromov-later | reproduced | yes | All three parts hold (G22) |
| fig8, three claims | blocked, other | yes | The six networks' RDMs were not obtained |
| supp-g-ann-letter-accuracy | blocked, data missing | yes | No deposit is known |

**Assumptions**
- **Font.** Stated for every claim that uses it, and reasonable as a substitute. It is not neutral: the main stand-in is the only one of five fonts that puts Jaccard above Wasserstein in the planned window (R29). The choice by ink per letter, "before it was compared with neural data", is stated in `letter_models.py`. No output shows it.
- **Similarity measure for the low-pass claim.** Stated and reasonable.
- **Phoneme transcriptions.** Stated and reasonable.
- **Visual size.** The assumption about shared variance is in the notes but not among the deviations.
- **fig7-invariance.** The outcome also rests on reading "did not seem to greatly increase" as a comparison of HDIs. The conclusion says so; the record's deviations do not.

**Claims file.** I found no misreading of the main text. All main-text quotes are in the supplied text. I did not recheck the supplement quotes.

## 2. Sentences the numbers do not support

**Attempt record**
1. fig7a-p1-gromov-lowest: "Gromov-Wasserstein distance is the lowest of the nine (0.109)" and "The notebook's conclusion text says 0.111, from the development run; the executed output has the value given here." The output is 0.111 (G5, G10). The conclusion is right and the note is wrong.
2. fig7a-gromov-later: "0.138 against at most 0.098" and "64 of the 83 bins". The output is 0.137 and 65 (G22). The claim that these are the executed values is false for both.
3. fig5a-early-peak:
   - "0.1205" and "0.0005 above its lower limit". The main fit gives 0.1204, so 0.0004 (R50).
   - "The five seeds give Jaccard heights of 0.1205 to 0.1207". The output is 0.1204 to 0.1206; 0.1207 is V1.
   - The notes omit that V1+V2, the code's full treatment of the neural RDMs, also fails (0.1118).
4. Responses for the six Figure 7 claims: "aligned at 250 pixels". Those letters are drawn at 75 pixels, or 50 for Roboto (G3, G4). The record's own deviations say 75.

**Notebook conclusions and text**
1. R30: "the Bayes factor is 506". Output 508 (R29). The record discloses this.
2. R51: "0.1205" and "0.0005 above". As above.
3. G14: "the Wasserstein medians 0.052". Output 0.051 (G13). Disclosed.
4. G23: "at most 0.097" and "62 of the 83 bins". Output 0.098 and 65 (G22). The record's correction is itself wrong.
5. G26: "0.056 against 0.098". Output 0.099 (G25).
6. I4: "V6 was not run for 64 components, for lack of time." It was run (I3, I5), and I6 relies on it ("with or without the breaks").
7. G3: "An optimised distance that came out above the default one is replaced by it". One pair still exceeds it for the top-left Jaccard variant T (G4). No outcome is affected.

**Attribution to text and code**
- R36: "This difference probably reflects the paper's text and code disagreeing, not the data." This is not established for fig4-partial-wasserstein. With the Methods' concatenated samples, all four other fonts meet the full criterion: partial 0.0247 to 0.0404, HDI above zero, above Jaccard (R29). The font alone can explain this failure. The text gives those numbers but never says the outcome would be "reproduced".
- R33 and R43 have the same weakness in part, since the other fonts would lift both claims to partial.
- R43, R80 and finding 5 cite a V1 Bayes factor of 34 as near the paper's 23.37. That holds for the main font only. With the others, V1 gives 8.1, 754, 1,110 and 1,332 (R29). This must be stated.
- R66 says that with V1 "the paper's pattern returns". With Open Sans Light, part (b) still fails (R65).
- The noise ceiling, which needs no font, remains good evidence for V1.

**Summary (R80)**
- The table is correct.
- "The outcomes of … supp-f-prior-sensitivity … would be better with another font" is an inference. No eta sweep was run with another font (R47).
- "The outcomes for Figure 4 that fail therefore probably reflect the paper's text and code disagreeing" sits badly with the next paragraph, which says the order depends on the font.

**README.** The table and stated facts hold. "Most differences follow from one choice" should add that several also follow from the font.

**Round-1 reasons.** All 33 match my report word for word.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Real font | **Open.** One request from my machine today also returned HTTP 403, so I can no longer say it is obtainable from here. |
| 2. 250 pixels | Resolved. Error at most 0.054% on eight pairs; blocks of 3 against 2 give ρ = 1.00000 (I16). |
| 3. Figure 8 | Resolved as far as access allows. The reason is now `other`, and two public networks are shown without deciding an outcome. |
| 4. Text against code | Resolved in substance, but now overstated (section 2). |
| 5. Marginal outcomes | Resolved. Fonts, seeds, reading (b) and the bin shift were run. |
| 6. 64-component fit | Resolved. Cause and convergence are shown and V6 was run; the sentence in I4 is stale. |
| 7. Bayes factors not specific | Resolved (R60). |
| 8. Optimiser | Resolved for all main variants (G4). |
| 9. Missing variants | Resolved. |
| 10. ICA components | Resolved. Classes, probabilities and excluded epochs are listed (R12, R17), and the compiled infomax matches MNE's (I13). |
| 11. Labels | Resolved in R0. The table in G27 still says "dataset" without naming the stand-in letters. |

**What remains that bears on a conclusion**
- **The font.** It decides fig4-jaccard-correlation, fig4-partial-wasserstein, fig4-h2 and supp-d-all-channels-similar, and probably supp-f. It also puts fig4-h1 and fig5a-early-peak at risk.
- **The attribution sentences.** They should name the font as a second cause, and give the V1 Bayes factors for all fonts.
- **Wrong numbers.** The record's values for fig7a-p1-gromov-lowest, fig7a-gromov-later and fig5a-early-peak need correcting. No outcome changes.

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to it. Four of the eight findings carry a severity:

- **Finding 1 (major).** R8 shows no stimulus, font or electrode files. The rating is right.
- **Finding 2 (minor).** R6 shows 869 trials, 82 in block 10, 1 in block 11, and no boundary marker. The README sentence it cites is not printed. The rating is right.
- **Finding 3 (minor).** R7 shows 25 rows in 11 recordings, and the undescribed event type. The rating is right.
- **Finding 4 (minor).** R7 shows 28 targets without a response, all with accuracy 0. The rating is right.

No finding gives `versions` or `fixed_in`.
