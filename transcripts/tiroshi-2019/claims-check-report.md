I checked the file against the full paper and fixed what was wrong. It is ready for an attempt (`ready: true`).

**Checker result:** `claims/tiroshi-2019.yaml: 17 claims, 17 quotes, 11 statistical values, 8 problems`. All 8 problems are p-values flagged "VALUE NOT FOUND". Each one is in the text, just printed as "1.2·10 −6" and the like, which the checker doesn't match. Every quote matches word for word.

**Changes, by claim:**
- **fig2e-phase-shift-full-field-larger, fig2f-amplitude-comparable, figs1-voltage-independence:** the source said paragraph 5. The quoted sentence is in paragraph 4, since the figure legend isn't a paragraph.
- **table1-cable-fit, figs1-rho-minus60:** the source said paragraph 6; it is paragraph 5.
- **table1-cable-fit:** the "partially reproduced" rule required the full-field rho to be at least 5 times the proximal one. That number isn't in the paper (it says about 9 times), and it follows anyway when both rho values are within tolerance. The rule now reads: both rho values within tolerance, and a tau outside it.
- **fig3c-rise-time-larger-full-field:** the formula for Eq 9 was credited to ref 47, which was never read. The criterion now says the author takes the formula from the typeset article, and the double exponential given is only a provisional reading.
- **fig3d-prc-type-one:** the rule that the PRC peaks after phase 0.5 read as if it came from the paper. It is now marked as a bound chosen by this file.
- **fig4c-psth-peak-delayed:** the criterion said nothing about the two sigma values listed as expected. It now says they are reported but not required.
- **fig5-current-entrainment:** the locking range 0.5 to 0.66 was described as a range the paper reports; no such range is in the paper. It is now built from the paper's example cell ("close to 0.5", "around phase 0.6"), widened by 10% at each end, giving 0.45 to 0.66.

The other claims check out: statistics, expected values, tolerances and the methods they cite. Every main finding has a claim, and none draws on another paper.

**Still open (recorded in `checks`):**
- Equations 2, 3, 4, 6, 7, 8 and 9 were lost when the text was extracted, and there is no PDF. The claims that use them depend on the author reading the typeset article.
- **fig2f-amplitude-comparable** says there is no difference, but the paper names no test for it. The RST and the Spearman correlation are this file's choices.
- **fig4b-rates-similar-across-conditions** doesn't say which steady-state window decides the outcome if the two windows disagree.
- The theory result in Fig 1B (phase bounded for band illumination, growing with distance for a point) has no claim. It comes from the model equations, not from data.

Nothing was committed or pushed.
