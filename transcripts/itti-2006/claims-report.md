I wrote `claims/itti-2006.yaml` with 21 claims. All 20 quotes check word for word and there are no schema errors. The checker still exits non-zero with 16 "VALUE NOT FOUND" lines, all for p < 10⁻¹⁰. The text extraction garbles the exponent's minus sign, and I confirmed those values on the rendered pages of Tables 1 and 2.

**Text read:** the version of record, main text with Methods. The paper has no supplement and links no code. I read Tables 1 and 2 and Figures 1, 3, 4 and 5 from rendered PDF pages.

| Claims with | Count |
|---|---|
| a quote | 20 (the other, on feature scores against chance, is `inferred` from Table 1) |
| statistics | 12 |
| expected values | 8 |
| a criterion | 21 |
| data `with_inputs` | 14 |

**Tolerances:** human scores get 10% of their distance from 100% (chance), because 10% of the value itself would cover all three model variants. Random scores get 0.1 points. Claims comparing variants are judged on order and test, following the paper's own Discussion.

**Details left open, with the readings named:**
- **Clips and traces:** a selection that follows the paper's rule and counts, or all 50 clips.
- **Valid samples:** blinks kept or dropped.
- **Clip onset:** the paper's 1206 ms, or the sample count given in each file.
- **Samples in the 48-pixel border:** kept or left out.
- **"Right at the edges":** 1, 16 or 48 pixels.
- **Three-humans model:** which observer is the fourth, and whether the blobs are summed or combined by maximum.
- **Feature values:** read before or after the temporal integration.
- **Foveation constant K:** coarsest level reached at the full frame diagonal, or at half the frame width.
- **Foveation and shift updates:** at every eye sample, or once per frame.
- **Model implementation:** left to the paper's references, with no software version named.
- **ANOVA on random scores:** the paper gives no significance level, so I took 0.05, which fits how it treats .02 and .12.

**Missing from the paper:**
- **Clip and observer list:** neither the 15 clips nor the observers are named.
- **Background photograph:** the third variant needs it, but it appears only in Figure 3, reduced and brightened. This is why 14 claims are `with_inputs`.
- **Model details:** the cited model papers were not supplied, so I did not read them.
- **Saccade transients:** the paper gives no measure for the claim that they are "seldom" seen in the saliency maps. The criterion says so and invents none.
