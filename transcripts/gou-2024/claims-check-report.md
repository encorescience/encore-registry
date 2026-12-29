I made the corrections and the file is ready for an attempt. Only `claims/gou-2024.yaml` changed, and nothing is committed.

**Checker result:** `claims/gou-2024.yaml: 42 claims, 42 quotes, 23 statistical values, 0 problems`. Before my changes it was 41 claims, 0 problems.

**Figure check:** poppler isn't installed, so I installed PyMuPDF under `$TMPDIR` to render the PDF figures. Every significance mark the file reads from a figure matches the PDF: 1H, 1M, 3C, 5D, S4D–L, S6B, 7B and S7C–D. The shaded analysis windows and the Figure 7H values match too.

**Changes, by claim**
- **Header M7:** the figures settle the normalization (dividing by the absolute first peak), so it is no longer listed as open. I also noted that the S6B bars for Tm1 and Tm2 plot the window means with the opposite sign to their traces. That does not affect the test.
- **Header M8:** two-sided tests are now marked as a standard choice, since the paper doesn't say.
- **fig1b-natural-sparsity-varies:** the statement claimed variation "across spatial scales"; the paper says across scenes, shown at three scales, so I reworded it. The criterion now cites the r = 0.136 printed in Fig S1C, and the correlation type and window stride are named as open.
- **figs1k-mi1-uniform-noise:** the criterion called the contrast bins open, but the S1J/K keys give them (width 0.2, from -1 to 1). It now uses those bins.
- **figs2b-dense-gain-varies-with-contrast:** the S2 axis label "Max gain" defines the measure, so I dropped the L2-norm variant the agent had added.
- **fig2de-impulse-shapes-across-contrast:** the criterion had set contrast 0.1 aside, which narrowed the paper's claim. It now requires all five contrasts, with four of five counting as partial.
- **fig1h, fig1n, fig4d, fig4ef, fig4-delayed-nc, fig7a:** thresholds, measures and tests the paper doesn't give are now labelled as choices made here.
- **figs6b-moving-bar-filters-reversed:** added the bar-sign note. I confirmed in Fig 6E–F and S6B that Tm1 and Tm2 also show the reversed trend.
- **fig7gh-t4-t5-sum:** for sparse stimuli the legend doesn't say whether the baseline was removed. The criterion now names both readings.
- **New claim `figs5-spatiotemporal-impulse-responses`:** the Results state a Figure S5 finding (sparsity alters the impulse responses in the receptive-field surround) that had no claim.

**Still open**
- **Code not read:** the GitHub repo returned 404 and the Dryad files need a login, as in the first pass. The method details the code might settle stay open, with the readings listed in the header (M1, M3–M7 and the ArcLight filter method).
- **fig4ef-tm1-tm2-adapt:** the paper gives no measure for "Tm1 stronger than Tm2", and the S4H–I bars show no clear gap, so the outcome may depend on the measure chosen.
- **figs4a-l3-amplitude-not-shape:** the text says L3 lacks the adaptation, but Fig S4J marks the window test p < 0.01. The criterion settles this by reading the text one way.

**Ready:** yes (`ready: true` in the new check entry).
