**Checker:** `claims/tang-2016.yaml: 43 claims, 43 quotes, 8 statistical values, 0 problems`, both before and after my edits.

**Ready:** yes (`ready: true`). I found no wrong expected value, statistic or quote. Every main finding has a claim, and no claim comes from outside this paper. No claim ids changed.

**Changes, by claim**
- **Header:** added two places where the paper rounds differently: the DSI and OSI upper quartiles (Results against the Figure 8 legend), and the low50 lower quartile (Results against Table 2).
- **`on-off-proportions`:** added the Discussion's own wording of ON and OFF. The lag of the spike-triggered average is now an assumption, not a "standard choice", because it can change a cell's sign.
- **`sf-well-fitted`, `fig9c-mostly-transient`:** the whole-trial rate and the response-onset rule are now named as assumptions, because the paper gives neither.
- **`fig7e-contrast-gain`:** "about twice" is now "almost twice the 0.47 +/- 0.05" of the earlier study, with the Discussion passages cited.
- **`fig7e-contrast-gain`, `fig7f-c50`:** the criteria now cover units whose baseline is too high to have a 20% or 50% point.
- **`fig10e-high50-comparable`:** the rule for choosing among readings is now marked as this file's, not the paper's.
- **`on-off-overlap-size-rates`:** the paper says only that the groups "overlapped considerably". Reading that as no significant difference is now named an assumption, with quartile overlap shown as a variant.
- **`fig11h-nonlinear-regions`:** noted that the legend calls the panel "linear cells", while the Results cite it for non-linear cells.

The stored text drops Eq. 6 and garbles the others, so I compared all six equations with the publisher's XML. They match the file.

**Still open**
- The paper does not explain 4 against 7 non-linear cells, or 58 against 57 temporal frequency units.
- The paper does not define several details, so the criteria list the possible readings:
  - response amplitude
  - the units behind Figure 10C to 10F
  - the contrast unit of the gain
  - the spontaneous period
  - the scaling of F1
- The four contrast response types have no rule in the paper, so `fig7ad-contrast-response-types` may end up blocked as `methods_underspecified`.
- No figure images were available, so figure-only findings were checked against legends and text. I did not open the dataset or its sample MATLAB code.

Nothing was committed or pushed.
