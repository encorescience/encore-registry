`claims/lee-2026.yaml` is **ready for an attempt**. I corrected 9 of its 29 claims and added a dated entry under `checks`. No ids changed, and nothing was committed.

**Checker:** `claims/lee-2026.yaml: 29 claims, 29 quotes, 8 statistical values, 0 problems` (the same result before and after my edits).

I read the full text, most of the figure panels from the PDF, and the paper's code at the commit the file names. The panel-only numbers and significance marks I checked agree with the file. I did not open the per-animal panels of fig. S3 or look at the dataset's data.

## Changes by claim
- **`fig1d-same-turn-sequences`**: two readings had no rule for which decides. Both must now give the outcome.
- **`fig2a-gain-examples`**: the statement claimed more than the paper, which says "often preserved" and "could also differ". The light-to-dark ratio test had no threshold, so the ratio is now only reported.
- **`fig2c-pii-correlated`**: removed a p < 0.05 condition, because the paper gives no p-value for this fit.
- **`figs4a-place-decoding-better-in-light`**: the code uses all curated units, so that reading decides. The other is a variant.
- **`fig3c-multiplicative-vs-independent`**: the code keeps the light offset (delta) with the target path, so that reading decides. Moving it is a variant.
- **`figs6c-three-way`**: the reading based on the code's count now says the gain is transferred without delta.
- **`fig4a-distinct-coactive-subsets`**: the V1 grouping was wrong. It now uses the "relatively strongest" partner (percentile rank in the code), not the highest raw peak. The CA1 ranking rule comes from the code, and I rewrote the decision rule to match.
- **`figs7c-vector-beats-mean`**: the statement is now limited to predictable V1 neurons, as in the Results.
- **`fig4f-predictable-more-path-invariant`**: the claim could pass under either comparison group. The code's group now decides.
- **Header, `fig3c-multiplicative-vs-additive` (citation only) and `fig4f`**: the numerical floors (1e-12 and 1e-6) are now credited to the Methods, where the PDF prints them.

## Still open
- **`figs1c-tuning-stability`**: I found no denominator for the 0.6 and 0.7 fractions in the paper or the code I read, so four readings stand.
- **Fig. 3 multiplicative model**: the Methods transfer the gain with delta and the code without it. The Methods decide, but the printed numbers may come from the code.
- **`figs6c-three-way`**: the text counts neurons and the code counts neuron-path pairs, so three readings stand.
- **Cut-offs that are readings, not the paper's numbers**: these are in `figs5b`, `figs7ab`, `fig2a`, `fig2c-pii-lower-in-light` and `fig4a`.
- **No claim**: the example cells of Figs. 3B and 4C, which are only illustrative, and the visual tuning of the 27% minimally active neurons, for which the paper gives no measure.
