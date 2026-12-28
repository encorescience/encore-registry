The claims file for `wijngaarden-2020` is **ready for an attempt**. I corrected it against the paper and added the `checks` entry with `ready: true`.

**Checker result:** `claims/wijngaarden-2020.yaml: 71 claims, 71 quotes, 99 statistical values, 2 problems`

The two problems are p-values the checker could not match: 9.0e-8 (`fig2e-boundary-emd-rises-with-wall`) and 4.0e-5 (`fig5o-cell-body-inhibition`). Both are in the Results, printed as 9.0 × 10⁻⁸ and 4.0 × 10⁻⁵, so neither needed a change. No existing statement, quote, expected value or claim id was changed.

**Changes, by claim**
- **Header:** added the 5 min laser session, the session order of the laser controls, and the before and after design of the DREADDs experiments.
- **`figs1-3ab`:** its test is now marked as an assumption, because the legend names none.
- **`fig2e-wall-emd-falls-with-wall`:** the printed signs of z do not follow the medians, so direction is judged on the medians.
- **`fig4g-head-direction-cells-rotate`:** the criterion now includes the paper's test that the shift is less than the full rotation.
- **`fig4h-spatial-cells-rotate`:** the sessions used to select cells were cited to passages that do not name them. The choice is now given as a reading.
- **`figs3-1-trimming-direction-tuning`:** the binomial variant is now specified. It gives z = 1.06 on the printed counts, against the paper's 1.05.
- **`fig6c-mec-decodes-far-distances`:** the partial outcome is now unambiguous.
- **`fig6h-rsc-precedes-ipsilateral-turns`:** the p-value and test come from the Figure 6 legend's key, which names no panel. The entry now says so.
- **`fig6i-mec-not-locked-to-turns`:** the 1 s span is now marked as an assumption.
- **New claims:**
  - `figs3-1i-s1-correlation-drops-with-object`
  - `figs6-1e-distance-tuning-similar`
- **`depends_on`:** added to 27 claims that use another claim's cells or cut-off.

**What remains open**
- **EMD ground distance:** neither the paper nor the linked code gives the ground distance or its scaling. Every EMD claim rests on the readings listed in `fig1e-null-cutoff`.
- **Figures not available:** numbers printed only in a figure could not be read (Figure 1, supplement 2C; Figure 6B), nor could the panels carrying the Figure 6 stars.
- **Possible copying error in the paper:** the same z = 1.16, p = 0.25 is printed for both areas in Figure 2I. It is recorded as printed.
- **Wording without numbers:** the bounds for "a small fraction", "nearly all" and similar phrases are readings, and the criteria say so.
- **Left without a claim:** the whisker responses of S1 cells under anaesthesia, which only check probe placement.
