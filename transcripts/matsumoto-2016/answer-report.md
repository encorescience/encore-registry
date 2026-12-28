Both questions are answered (`answered: 2026-12-25`), and the claims file changed for both, in the criterion only. Statements, sources, quotes, statistics and expected values are unchanged.

1. **`fig5s2c-late-discrimination-share`: changed, yes in part.** Neither the legend nor the Results names the test for a single neuron. The criterion had fixed the unpaired t-test alone and left out the Methods' rule that a normality test decides "whether parametric or non-parametric tests were required".
   - It now names two readings: (a) the unpaired t-test, and (b) the t-test or rank-sum test chosen for each neuron by that rule.
   - Reading (a) stays the best supported. It is the only test the paper names for two trial types within a neuron (Figures 2C and 3B; Figure 3, figure supplement 1B; the monotonicity rule in the Methods).
   - The outcome is the one both readings give. When they differ, it is that of (a), marked as resting on an assumption.
   - The rank-sum test for every neuron stays a variant that does not decide, since the paper never names a rank test within a neuron.

2. **`fig5s1h-air-puff-below-nothing-share`: changed, yes in part.** Its legend gives only the chi-square test between contexts, so the criterion now has the same two readings, variant and rule for the outcome.

I also updated the note on tests in the claims file's opening comment to match.

The paper does not say on which values, or at what level, normality was tested. The author must choose this for reading (b) and record it as a deviation.

**Check:** `tools/claims_check.py` finds all 42 quotes. It exits with the same two warnings as before my edits, for p = 0.0002 (`fig2h-mixed-cs-population`) and p = 0.0007 (`fig6-anticipatory-blinking`). Both are in the legends, as 2.0 × 10⁻⁴ and 7.0 × 10⁻⁴.

I did not open the dataset or the attempt's notebooks, and nothing was committed or pushed.
