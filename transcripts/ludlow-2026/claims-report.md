I wrote `claims/ludlow-2026.yaml`, and the quote checker passes it: 20 claims, 20 quotes, 0 problems. Nothing is committed.

**Text read.** The paper is the eLife reviewed preprint, version 1, flattened from HTML. It includes the Methods and the legends of every figure and figure supplement; the paper has no separate supplement. No PDF was supplied, so I read no figure. The extraction lost:
- the contents of Table 1 (fly stocks) and Table 2 (simulation constants);
- every equation;
- everything shown only in figures: p-values, group medians, and the order of groups in Figures 1N-Q and 2J-K.

**Code read.** The paper links `itaicohengroup/Fly-Hull-Reconstruction`; I read commit a201b11 (August 2024). It is the lab's general toolkit, older than this paper, with no scripts for its figures. It does settle three things:
- **Roll controller fit:** the model form, the time-delay grid of 2 to 13 ms, the fit window, and stroke amplitude measured from one wing flip to the next.
- **Quasi-steady constants and force coefficients:** these stand in for the missing Table 2.
- **Wing area:** the Methods say an ellipse, the code uses a formula from Fry et al. (2005). I followed the Methods and named the code's formula as a variant.

**Claims.** 20 in all:
- **Quotes:** all 20 have one; none needed an `inferred` note.
- **Statistics:** none. The schema requires a p-value or an interval in each entry, and the text gives neither. The tests the legends name (Kruskal-Wallis with Bonferroni correction) appear in the criteria instead.
- **Criteria:** 19 claims have one.
- **Expected values:** one, the "about 2 to 4 times smaller" torque ratio, kept as the range 1.8 to 4.4 (10% widening of each bound).
- **Data:** the 2 connectome claims are `data: elsewhere`.

**Details the paper leaves open, with the readings named:**
- **Stroke amplitude per wingbeat:** (a) maximum minus minimum stroke angle; (b) the code's flip-to-flip difference, averaged over the two half strokes.
- **Peak wing pitch and wing pitch amplitude:** the maximum, and maximum minus minimum, within a wingbeat. This is the plain reading, labelled as a reading.
- **How the Kruskal-Wallis test with Bonferroni is applied:** (a) each group against its control, corrected over the comparisons; (b) one test over all groups, corrected over panels. Which control the b1 and b2 groups are tested against is also open.
- **Per-movie change in Figure 2:** whether the two wings are averaged or entered separately.
- **Body-angle measure in Figure 2:** the change at t = 50 ms, or the mean over 25 to 50 ms. The paper names no test for body angles; I used Mann-Whitney and said so.
- **Test for the control flies' changes (Figure 1I-J):** a signed-rank test, or a bootstrapped confidence interval excluding zero.
- **Representative movies for Figures 3 and 4:** they were picked by hand and are not identified. Readings: (a) every movie meeting the selection criteria, judged by majority; (b) the condition's average wingbeats.
- **Reading the torque heatmaps:** the contrast is averaged over the other axis, taken at 0%, or taken at 100%. "Little effect" means below one contour step (5×10⁻¹⁰ N·m) or below a quarter of the largest contrast.
- **Which ratio the "2 to 4 times smaller" torque refers to:** z torque, roll torque, or the larger of the two.
- **Control for Figure 2 supplement 1:** the legend gives one control (N = 345) for all three groups, but panel G names the CsChrimson control (N = 195). The paper also gives two GtACR1 control counts, 557 (Figure 2G) and 345.

**Missing from the paper that a claim needed:**
- **Table 2:** the quasi-steady claims use the code's constants, which cannot be checked against it.
- **The PI controller equation:** taken from the code.
- **Group order in Figures 1N-Q and its supplement:** only in the figures, which I could not read.
- **b1 and b2 data:** these come from Whitehead et al. (2022), and the paper gives no archive for them. The claims that use them drop to at most partially reproduced if the dandiset lacks them.
- **BANC connectome:** named with no version, link or identifier.
