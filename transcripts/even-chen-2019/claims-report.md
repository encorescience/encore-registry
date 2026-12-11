I rewrote `claims/even-chen-2019.yaml` from the paper alone. It has 24 claims, every one has a quote, and the quote checker reports 0 problems.

**Text read:** the version of record from Europe PMC (PMC6402694), covering the Methods, Results, Discussion and the legends of Figs 1 to 4. There is no supplement: the PMC record says so and the text cites none. No PDF was available, and none was needed. The paper links no analysis code. It names scikit-learn for the SVMs, and its data link is a Stanford zip file.

**Counts:** 24 claims, 24 with quotes, none needing an `inferred` note. Statistics are recorded on 11 claims, 19 values in all. 22 claims have criteria; the other 2 (`r-trial-counts` is not one of them) rest on expected values alone.

**What changed:**
- **Rewritten from the paper.** The old file was written by an author who had already checked the data. I removed everything that came from that check: which units count as PMd ("units 96 to 191"), which sessions the dandiset holds, the outcomes that depended on those, and method choices fixed without the paper's support (10% of peak speed for movement onset, 20 ms smoothing, the time-course thresholds).
- **Ids kept** for the 20 findings that are the same. I added a provenance header, a description of the data the paper used, the methods the paper does fix, and a list of open details (O1 to O7).
- **New claims:** `direction-regression-same-structure`, `axes-nearly-orthogonal`, `distance-error-below-direction`, and `projected-distance-error-matches-direction`. The last of these is a claim of absence, judged on the Methods' default Welch t-test.
- **Claims gained content:**
  - `j-sessions-complete` now has expected values.
  - `session-configurations` now expects 120 conditions for J and 132 for R.
  - `delays-and-times` now checks the 10% no-delay fraction.
  - `on-greater-than-off` now uses the Methods' default test (two-sided Welch), with readings for which samples it compares.
- **Tolerance change:** the time-course tolerance is now 25 ms, because the paper gives those times to the nearest 25 ms.
- **Sources:** paragraph numbers are replaced by the opening words of each paragraph, because the flattened text loses paragraph breaks.

**Details the paper leaves open, and the readings named:**
- **O1, day-mean subtraction:** the mean over the whole day's recording, or over the day's analysed delay windows.
- **O2, which trials are analysed:** successful delayed trials, or all delayed trials. The trial counts have three readings: successful delayed, all delayed, or successful trials with and without delay.
- **O3, maximum speed:** raw finite differences, or Gaussian smoothing with SD 20 ms (a standard choice). The search window is from go cue to target acquisition.
- **O4, movement onset:** below 10% of peak speed, or above a fixed 5 cm/s.
- **Reach time:** acquisition minus onset, acquisition minus go cue, or end of the hold minus onset.
- **O5, on-axis direction for the neural state:** the target direction, or the direction of the condition's mean state from the origin.
- **O6, SVM hyperparameters:** the paper tuned them on held-out trials but reports no values. Readings are scikit-learn defaults, or a grid search on held-out 3-rings trials.
- **O7, unnamed tests:**
  - Reaction time against delay: Pearson or Spearman.
  - Plane-variance p: a label-shuffle permutation test.
  - Kinematic correlations: Pearson or Spearman, over all tasks or the 3-rings task only.
  - Relative deviation: Spearman, or Welch between the shortest and longest distances.
  - The arc-length "F test": a one-way ANOVA, with variance F tests shown as a variant.
- **Other per-claim readings:**
  - Channel regression: one regression on x and y together, or separate ones.
  - Plane-variance denominator: three readings.
  - Time-course bins and thresholds.
  - How speed is regressed out before the distance test.
  - Thresholds for "nearly identical" (Procrustes R² 0.9 or 0.8) and "nearly orthogonal" (within 10 or 20 degrees of 90).
  - Which conditions the ellipse test uses: the 3-rings task or all tasks.
  - How the distance accuracy is aggregated.
  - What the distance error is compared with: each ring or pooled.
  - The order of R's values in "2.78 cm v.s. 3.27 cm".

**Missing from the paper:** nothing the claims need is absent. What it lacks is the SVM hyperparameter values, the kinematic processing, the definitions of movement onset and reach time, and the names of several tests; all of these are listed as open above.

The working tree also shows changes to three `tools/runner/` files. Those were already there before this run, and only the claims file is kept.
