**Checker:** `claims/grootswagers-2024.yaml: 33 claims, 29 quotes, 88 statistical values, 0 problems`, both before and after my edits.

**The file is ready for an attempt (`ready: true`).** No statement, quote, statistic, expected value or claim id was changed. I checked the file against:
- the full text and Table 1
- the authors' code at the cited commit
- the repository's images of Figures 2 to 6 and two supplementary figures

I also recomputed the model correlations from the stimulus design alone. They match the paper: r = -.0076, p = .171 and r = -.0073, p = .189. I did not open the dataset's data or the authors' result files.

**Changes by claim**
- **Opening comment:**
  - The Results cite Fig 6C for what panel D shows.
  - Cut-offs for partial results that are not cited to the paper are the registry's.
  - The S7 and S8 legend remark about the 36 contrasts has no claim, because the paper gives no measure for it.
- **`fig2a-central-occipital`:**
  - The Methods and legend (5 channels) decide over the code's neighbour count of 4.
  - The plotting code indexes the two rates in opposite orders, so the printed head maps may be swapped. The criterion now uses each rate's own maps.
  - The two sensor sets are now labelled as the registry's readings.
- **`fig2a-double-peak`:** when a time range holds several local maxima, the highest is taken.
- **`disc-prolonged-decoding`:** the "more than half" threshold is now labelled as the registry's.
- **`s6-interactions-20hz`:**
  - The 100 ms contrast window is now justified from the Methods' rule as well as the code.
  - The BF > 10 test is from the code, because the 20 Hz figure marks no reliable pairs.
  - The absences seen at 6.67 Hz are shown at 20 Hz but do not decide.
- **`fig6d-neural-behaviour-timing`:** the source now notes the panel mis-citation.

**Still open** (the readings or variants stay in the file)
- The text says all four onsets are below 90 ms, but Table 1 gives 92 and 96 ms for orientation.
- The paper gives no rule for judging a "stage" in the time generalisation maps. Its code uses 2 folds where the Methods imply 40.
- For individual participants, the legend and the code use different baselines, and "highly reliable" has no stated count.
- The paper does not say how decoding durations were measured.
- Intervals called 95% are the 5th to 95th percentiles in the code. This affects only `fig2a-onset-overlap`.
- The S1 to S8 image files were not supplied. I viewed the repository's versions of only the 6.67 Hz searchlight and the 20 Hz interaction peaks.

Nothing was committed or pushed.
