**Checker result:** `claims/meijer-2020.yaml: 52 claims, 52 quotes, 62 statistical values, 4 problems`

The file is valid and every quote matches. The 4 problems are the p-values 10⁻⁵ (Figures 1E and 5E), 10⁻⁸ and 10⁻⁹ (Figure 4F), whose exponents the text file garbles. I confirmed all four from the PDF, so they are not errors in the claims.

## Changes
- **Opening comment, neurons of the modulation analyses (new O11):** this is the most important fix. The file limited these analyses to responsive neurons.
  - The legends of Figures 4E and S3E say all neurons, and the PDF of Figure 4E draws 735 AL dots, not 253.
  - Of those, 12 are modulated at both contrasts, which gives the printed 1.6%.
  - "All recorded neurons" is now the better supported reading, and "responsive neurons" is the other. This affects every claim built on the Figure 4E populations.
- **Opening comment, other:** it now says why d' is the better supported modulation index, and names the one exception to the tolerance rule.
- **`fig4e-separate-modulated-populations`:** the neurons and the denominator follow O11. "No more than chance" is now "does not differ from chance".
- **`fig4h-modulation-same-in-v1-and-al`:** the outcome is judged on the modulated neurons, which match the bar heights in Figure 4H. It no longer has to hold under every reading.
- **`fig4h-modulation-weaker-at-low-contrast`:** the figure was misread. It draws one comparison per area, so the test is now run pooled and in each area.
- **`fig3d-model-strong-input`:** the role of synaptic depression is worded as the paper's "may account", and marked as not tested.
- **`figs4hk-results-hold-in-300-ms`:** added the two marked bins of Figure S4I to the statistics, and the missing 4 to 12% test to the criterion.
- **`figs5eh-decoding-robust`:** now says what Figures S5G and S5H plot, and that the group sizes do not decide the outcome.

## Still open
- The paper names a signed-rank test for Figure 4H, which does not fit two separate groups of neurons. The criteria use the rank-sum test for these.
- Neither form of the binomial test in the Figure 5E criteria gives the paper's p of 0.011 or 0.0014 from its own counts.
- The paper contradicts itself on Figure 5F, on n = 8 mice for AL decoding, and on the significance rule for hit neurons. The file states each contradiction.
- The finding that a tone enhances some neurons and suppresses others has no claim of its own. The paper shows it only through examples and a histogram.

**Ready for an attempt: yes** (`ready: true`). Only `claims/meijer-2020.yaml` changed, and nothing was committed.
