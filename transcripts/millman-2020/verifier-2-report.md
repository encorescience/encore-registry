**Verifier report, round 2: Millman et al. 2020 (DANDI:000039, version 0.230223.1216)**

Cell indices are 0-based positions in the re-executed notebooks. "main" is `reproduce_millman_2020.ipynb` and "ssn" is `ssn_model.ipynb`. Several indices have moved by one since round 1.

## 1. Outcomes

The claims file has 31 claims and the attempt record has 31 outcomes: 14 reproduced, 13 not reproduced, 3 partially reproduced, 1 blocked.

I agree with all 31 stated outcomes. Comments on four of them:

- **fig2d-vip-suppressed-by-contrast (now reproduced).** Agree. Bonferroni over each line's cells gives Vip 0.111 against 0.006 to 0.018 for the other lines (main [38]). Holm and Bonferroni over all 1495 cells agree, and so do all five seeds. Without the correction the outcome fails (Cux2 0.160, Rbp4 0.154).
  - So the outcome rests on the attempt's own choice of family, which the legend does not name. The choice is reasonable, and the deviation says what it is.
  - The outcome should still carry `assumed: true`. It does not.
- **fig5g-isn-transition-and-critical-weight (blocked, methods_underspecified).** Agree. The four readings of G_EE(0) disagree: 3.0–5.1, none, none and 54.0 (ssn [13]). The summed-profile reading is the one grounded in the code, and it fails.
- **fig5i-gain-enhancement-low-input** and **fig5jl-pv-sst-ratio-robust** both have `assumed: true`.
  - fig5i takes the critical scale from the rates. This is stated and reasonable, and the result does not depend on it: the peak gain difference falls after scale 0.6 whether the critical scale is 1.04 or 1.1.
  - fig5jl uses the attempt's own discontinuity rule. This is stated and reasonable. Neither the rate jump (0.97) nor the transition-input jumps (0.94 and 0.98) come near 0.72–0.88 (ssn [19]).
  - In ssn [19], the pyr_at_80 test cannot be evaluated in the 0.95–1.00 window because the run at 1.0 diverges. This does not change the outcome.

The other outcomes rest on thresholds fixed in the claims file, not on assumptions of the attempt. Their deviations say so.

## 2. Sentences the printed outputs do not support

- **fig2e-layer4-both-preferences**, main [53] and the record's notes: "0.290 … low and 0.629 high", "0.310 and 0.614", "by mouse low 0.243 to 0.325, high 0.587 to 0.679".
  - Main [44] and [52] print LP 0.297 and HP 0.623, (b) HP 0.616, and by mouse LP 0.257–0.330 and HP 0.583–0.664.
  - The outcome is unaffected.
- **fig2e-pyramidal-layer-progression**, main [50]: "Rorb 0.629". The record's notes have "Rorb 0.629 (448)" and "without 60%: … 0.614". Main [49] prints 0.623 and 0.616.
- **fig3-low-contrast-enhancement-specific**, main [82]: "code's responsive cells … difference Vip 0.0090, Cux2 0.0055, Rorb 0.0026, Sst 0.0006". The record adds "ratio Vip 7.33, Cux2 3.00, Sst 2.73, Rorb 1.91".
  - Main [81] prints 0.0105, 0.0079, 0.0035 and 0.0007, with ratios 6.37, 3.28, 2.81 and 1.99.
  - These are stale numbers; the outcome is unaffected.
- **fig2e-vip-low-sst-high**, main [47] and the record: "over five seeds Vip 0.941". In main [46], seed 3000 under reading (b) gives Vip 0.912. That is still at least 0.9, so the outcome stands.
- **fig3-running-increases-activity**, record notes: "Included: … Sst 8 (63)". The same note later says Sst 7, and main [64] prints 7 contributing sessions.
- **ssn [14]**: "Only the 30 sqrt(2/pi) reading matches the figure." Under that reading ssn [13] prints "above it, positive for every input above 20 at every scale: False", because the crossing is at 21.9. Whether 21.9 counts as "about 20" is not discussed.
  - The record's narrower wording is supported: it says this reading matches the legend's transition and critical value.
- **Main Summary [98]**: "The code's responsive cells (O1 variant) are run for every claim that uses responsive cells." Main [44]/[49], [52], [61] and [84] use `resp_m` only. So the O1 variant was not run for fig2e-pyramidal-layer-progression, fig2e-layer4-both-preferences, fig2-transition-near-20-percent or the four GLM claims.
- **README**: "trial counts … are as the Methods describe".
  - Main [9] prints 11 to 15 trials per condition in the 720-trial sessions, and 24 to 30 blank trials.
  - The Methods say "15–24 times" and "30 … blank trials".
- **README table**: it has 30 rows for 31 claims (fig4b and fig4c share one row). This is not a numbers problem.

Everything else in the Result cells, both Summary sections, the README and the record's notes and findings matches the printed outputs.

The attempt record gives my round-1 reasons in my own words, taken from my table, with my B-numbers renamed "Problem n" and attached to the right claims. Point C (print the paper's code beside the ports) is recorded under `reviewed`.

## 3. Round-1 points

**Resolved:**
- **B1:** the fourth reading of G_EE(0) was run.
- **B2:** a finer ratio grid and a new discontinuity rule are used, and the number of finite values per reading is printed.
- **B3:** the family-wise correction is run.
- **B4:** a no-event cell now gets p = 1, and there are no such cells.
- **B6:** the Sst GLM was fitted without the 250 µm session.
- **B7:** convergence diagnostics are printed.
- **B8:** sessions now count only when they contribute a condition, and 18 of 32 Vip cells is stated.
- **B9:** the count over the 5 sessions with a defined direction is given.
- **C:** the ports are printed in main [97]. The chi-square test matches (resampling with replacement, strict ">"). The code-reading SbC test (the maximum of the eight direction percentiles) matches the code's `test_SbC` argmax.

**Partly resolved, B5 (the O1 variant):**
- It was run for fig2s1a, gOSI/DSI and the Figure 3 claims, and the margins do not reverse.
- It is still missing for fig2e-pyramidal-layer-progression, fig2e-layer4-both-preferences, fig2-transition-near-20-percent and the GLM claims.

**What remains that bears on a conclusion:**
- **fig2d:** the outcome turns on the reading of the family-wise error, and the outcome is not marked as assumed.
- **B5:**
  - Unlikely to matter for fig2e-pyramidal-layer-progression or fig4-glm-sparse-weights: Rbp4 0.714 and Ntsr1 0.811 are well below 0.9, and Cux2 keeps at most 10 terms against 10.8 needed.
  - Not run all the same, and the Summary says it was.
- **fig5g:** under 30·√(2/π) the claim falls short only on "above about 20" (21.9). The critical weight, −0.635 on the finer grid, is within −0.6 ± 0.06. If a reading were adopted, this one would come out close to reproduced. Blocked stands, but the text should say this.

## 4. Critical findings

No finding is rated `critical`. Severities are 1 minor, 2 minor, 3 major, 4 major and 9 minor; findings 5–8 have no severity.

Two findings are close to the line:

- **Finding 4** (the files do not mark ROIs imaged in an earlier session; rated major).
  - Its `output: sanity` tag fits three cells: main [4], [9] and [13].
  - Main [9] shows 21 ROIs dropped in 4 sessions, 17 of them Vip, leaving 63 Vip cells. Main [7] shows 80 Vip cells in the files.
  - Under the definition this is "one unit deposited as two" with nothing in the files to show it, and an analysis that pools sessions gets the wrong n (80 against 63).
  - The cell_id check behind "nothing in the files shows it" was not run in the notebook.
  - I would rate it critical once that check is a notebook output. On the current evidence, major is acceptable.
- **Finding 3** (session 795892214 labelled VISp, really VISpm; rated major). Main [5] shows it. The file's own subject description says VISpm, so something in the files does show it. Major is right.

The findings list `versions` of 0.210902.2328 and 0.230223.1216. Main [3] shows the two versions hold identical blobs, so every finding applies to both. No finding gives `fixed_in`.
