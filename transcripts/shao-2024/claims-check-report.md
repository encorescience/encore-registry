**Checker result:** `claims/shao-2024.yaml: 39 claims, 36 quotes, 181 statistical values, 0 problems`

This is with the supplement's text, extracted from the docx, given as a second text. With only the paper's `.txt` it lists 127 values as not found, because they appear only in the supplementary tables. I also read those tables against the file, and the values, interval half-widths and sources match.

## Changes by claim
- **`fig2a-parietal…`, `fig2d-hippocampus…` (criterion):** the threshold age of 19 now counts towards the outcome. It had been left out because of a doubtful CI, but that CI belongs to the slopes only.
- **`fig2b-temporal…`, `fig2c-mtl…`, `fig2e-phg…` (criterion):** now tests "females show no significant decline", which the statement claimed but nothing checked.
- **`fig2-cbf-att-rates-similar-between-sexes` (statement):** reworded from "do not differ in any region" to the paper's "largely consistent", with a term detected only for hippocampal CBF.
- **`fig3-cbf-lower-males…`, `fig3-kw-lower-older-males` (tolerance):** changed from 2 points to 10% of the value. The reason given for 2 points holds only for ATT.
- **All three `fig3` sex-difference ANOVA claims (ATT, CBF, kw):** the p < 0.05 cut-off is now marked as the registry's, since the paper prints only p < 0.001.
- **`figs3-1c-kw-difference-not-from-att`:**
  - The statement is softened to "not predominantly driven".
  - CBF is removed as a simulation input, as the legend says.
  - An unchanged kw no longer passes.
- **`fig4-kw-decrease-with-cbf-att-change` (quote):** now includes the ATT half of the sentence.
- **`fig4a-kw-age-decrease-regions` (criterion):** parietal clusters, named only in the Figure 4 legend, are to be reported.
- **Opening comment:**
  - M4 notes the overlapping age limits in the Figure 3 legend.
  - M5 marks the cluster-overlap rule as the registry's.
  - M6 names the outcome variable, units, separate models and threshold as readings, because the paper does not state them.

## Still open
- **ANOVA unit (Figure 3):** the printed means, SDs and n cannot give p < 0.001 for kw and ATT in the oldest group if participants are the unit.
- **Female slope CIs:** those for parietal and hippocampal kw and hippocampal CBF do not fit their estimates. This and the ANOVA unit are questions for the paper's authors.
- **Methods the paper leaves open:** how age x sex is coded without a threshold age, which AAL labels form the lobes and MTL, and how GM and WM are defined. The file lists the readings.
- **Figures:** no images were supplied, so anything shown only in a figure is unchecked.
- **Regional CBF and ATT slopes:** those outside gray matter and the hippocampus have no claim of their own. The text draws no separate finding from them.

**Ready for an attempt: yes** (`ready: true`). No claim ids changed, no claim comes from outside this paper, and nothing was committed.
