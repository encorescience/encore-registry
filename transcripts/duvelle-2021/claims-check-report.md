The claims file `claims/duvelle-2021.yaml` is ready for an attempt (`ready: true`), after 11 corrections and with 5 problems I could not settle.

**Checker:** `claims/duvelle-2021.yaml: 35 claims, 34 quotes, 72 statistical values, 0 problems`. That was the result before my edits and again after them.

I checked each claim against the main text, Tables 1 to 3 and S1 to S4, the Methods, and the figures rendered from the PDFs (Figures 1, 2 and 4, S3 and S5). The quotes, sources and recorded statistics hold up, and the statistics are results, not thresholds used to count cells. Every main finding has a claim, and every claim comes from this paper.

**Changes, by claim:**
- **fig1e-one-way-pushes:** the quote says pushing was equal across doors in O1 and O2, and Table 1 row E supports it (all other p > 0.15). I added this to the statement and the criterion.
- **fig1i-time-per-box:** the criterion only required the session effect to be non-significant. The text says "p > 0.05 in all cases", so now every term must be non-significant.
- **fig1j-speed-after-bell and fig1k-door-push-after-bell:** the criterion let one session in five fail. Tables 1 J and K give post hoc p < 0.001 in every session, so all five sessions are now required.
- **fig1l-optimal-first-door:** the criterion passed on a single significant condition, which does not test "tended to". It now also requires the proportion to be above 0.5 in most of the nine conditions, and gives the pattern from Figure 1L. I also noted that Table 1 row L lists 10 p-values for 9 plotted conditions.
- **fig1m-correct-first-foraging:** the criterion required no significance at distance 2 in any session. But the paper's own result for O1 at distance 2 is significant (Figure 1M, Table 1 row M, p = 0.002), so that condition is now reported but not used to judge.
- **figs3-no-task-remapping:** added the legend's limits on the share of cells that remap in O2 (under 37% Closed-Door, under 30% One-Way).
- **figs5-field-shift:** the criterion said the shift comparison had no test. Figures S5B and S5E mark it significant, though the test is never named. It is still judged on the means, with a one-way ANOVA plus Tukey-Kramer shown as a variant.
- **figs4-non-place-cells:** the criterion picked cells using a 5 Hz cap the paper does not apply to these cells. I replaced it with the paper's definition (sorted putative pyramidal units that fail the place cell criteria), with two readings: all of them, or only those with waveform width above 300 µs.
- **fig4gh-decoding-global:** the criterion listed the quadrant boundaries as open, with two readings. Figure 4F draws them as the box diagonals, so the diagonals are now used.
- **Opening comment:** added the two new open details to its list.

**Still open** (recorded under `checks`):
- **sample-counts:** the reported chi-square (0.021, p = 0.89) does not fit the printed counts.
- **fig2c and fig2i:** the text says O2-C1 and O1-O2 correlations "were not different", but Table 2 prints p = 0.015, and row I repeats row C exactly.
- **fig2n:** 13 cells is given as 4.5%, which matches no total in the paper (13 of 261 is 5.0%).
- **tables2-cluster-quality:** the tolerances are 10% of each value. Table S2's standard deviations describe the spread across cells, not the uncertainty of the mean, so I did not use them.
- **The paper's MATLAB code** is stored inside the dataset, so neither the writer nor I read it. The author should check it against each detail listed as open.

Nothing was committed or pushed.
