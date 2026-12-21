**Verifier report, round 2: Rauscher et al. 2026 (DANDI:001543 @ 0.260130.1715)**

The claims file has 28 claims, and the attempt record has 28 outcomes: 12 reproduced, 11 partially reproduced, 5 not reproduced. Cell numbers below are notebook cell indices: "main" is `reproduce_rauscher_2026.ipynb`, "runs" is `runs_rauscher_2026.ipynb`, "blocker" is `blocker_rauscher_2026.ipynb`.

### 1. Outcomes and assumptions

I agree with all 28 outcomes. The only one I disagreed with in round 1 was fig1ef. I now accept it as partially reproduced: the value fails and the test holds, and I gave "partial" to the mirror case in fig2de, fig2fi, ext2dh and ext5, whose criteria also have no partial clause.

Outcomes now decided on 27 runs (runs notebook):
- **fig1g:** reproduced. Cell 13 gives −0.249 under the code's NE windows, and cell 11 gives −0.475 for Thy1_332; both are within tolerance under the same reading, as the criterion requires. The margins are thin: the example value is 0.005 inside its tolerance, the Methods reading of it is −0.519, and Thy1_332 has a between-run SD of 0.237 over only 8 of its 31 runs.
- **fig1h:** reproduced. Cell 16: SSp-bfd is −0.014 (Methods windows), which passes, but only barely.
- **fig2b:** reproduced. Cell 13: Thy1_280's mean B is −0.061, the mean of 3 positive and 4 negative runs.
- **fig2g:** reproduced, on Thy1_280's mean B of −0.002 (cell 13). The criterion is met, but by a hair.
- **ext4, fig3def, fig3g, fig3h:** agree (cells 13 and 16).

Outcomes still decided on one run per mouse: ext6 (blocker cell 5: pre 0.320 is outside under both fits, and the undershoot is present) and the others are unchanged from round 1. I agree with them.

Assumptions:
- **Standard FOV read as the right-hemisphere Allen masks:** stated and reasonable. The orientation is now checked (main cell 17).
- **Multi-start timing fit:** stated and reasonable. Global from the code's start ends at a higher cost in 5 mice (main cell 23), which shows that start stops short of the least-squares fit. fig2fi is the one outcome that rests on this assumption: from the code's start the Double IRF gives 0.558, outside tolerance, and the claim would become not reproduced. The record should say so.
- **Missing `assumed: true` flags:** fig2c, ext6, ext9 and discussion carry the "Assumption" deviation without the flag. None of these outcomes depends on it, because the code-start variants give the same results. The labelling is inconsistent but harmless.

### 2. Text against the printed outputs

- **Attempt record, fig2de notes:** "the mean of the per-mouse means is 0.573, just outside the tolerance." This is wrong. 0.573 is the mean of runs cell 13's LR_perf column and is not printed anywhere. It lies within 0.60 ± 0.03, whose lower bound is 0.57. The outcome does not change, because the KS test against Variant still fails.
- **Runs cell 0:** "the Global, SSp and Variant IRF models (code start, as in the main notebook)". `nvc.light_run` calls the fits with the default `multistart=True`, which is the main notebook's main reading. Its values agree with that reading: Thy1_280 Run02 gives LR B 0.440 and Double IRF B 0.051 in both main cells 53/65 and runs cell 8.
- **Main cell 15:** "positive lag means behaviour follows Ca2+". `xcorr_norm` computes r[lag] = Σ Ca(t+lag)·beh(t), so a positive lag means Ca²⁺ follows the behaviour. Read correctly, whisking leads Ca²⁺ by about 0.1 s and pupil follows it by about 1 s, which is plausible. The clock conclusion stands. In Thy1_110, 152 and 301 the accelerometer correlation is at most 0.06, so that series says nothing about the clock in those mice.
- **Main cell 30, and the assumption text:** "below its own Global fit in 2 mice, which a least-squares fit of the larger model cannot be". This overstates the case. The Variant timing is fitted on 32×32 bins, while performance is r on 2×2 pixels with a timing that differs from the Global fit's, so lower performance does not prove the fit is suboptimal. The cost comparison in cell 23 is the valid evidence.
- **Attempt record, fig2fi notes:** an earlier run "gave degenerate Ca2+ kernels ... the search was bounded before the runs used here". No output shows this. Bounding did not remove the degenerate kernels in the Global and SSp fits:
  - Global (cell 23): A = 2e15 for Thy1_207 and B = 1e29 for Thy1_280, the same values I reported in round 1.
  - SSp (cell 26): Thy1_110 A = −4e10, Thy1_152 B = 3e13, Thy1_296 A = 1.4e5.
  - Upper bound (cell 26): Thy1_332 has τC = 100 in the SSp fit.
  
  The fig1d notes mention only Thy1_288 at the upper bound.
- **Attempt record, discussion notes:** "so in these runs ACh does add to Ca2+". This is not supported. As I said in round 1, the comparison is confounded by model structure, and there is no Ca²⁺-only Linear regression control. It is uncounted, but it should not be stated as a conclusion.
- **Everything else checked agrees with the outputs:** all other "Result:" cells (main, runs cells 6/9/14/17, blocker cell 6), the three Summary sections, the README sentences (HbO–HbR r −0.85 to −0.98, binning 0.002 to 0.008, orientation) and the other notes.
- **Verification entry:** it states my round-1 reasons faithfully. It leaves out my "provisional, one run per mouse" note on fig3def and fig3h, and problem 3's bearing on the KS tests in fig2fi and ext5 (the fig2fi response does address it).

### 3. Round-1 points

Resolved:
- 2 (binning): runs cell 5 shows −0.002 to −0.008.
- 3 (optimizer): code-start variants are shown, and outcomes are unchanged except the fig2fi dependence noted above.
- 4 (mixed-model p values now use t).
- 5 (Morlet width follows f_morlet.m).
- 6 (ext9: two one-change variants, main cell 95).
- 7 (band FC follows MAIN.m, with a variant).
- 8 (orientation, main cell 17).
- The Thy1_280 and spread requests in section C.
- 10 and 11 needed no change.

Remaining points that bear on a conclusion:
- **Problem 1, for fig1c, fig1d and fig1ef:** these remain one run per mouse, and more runs move the values. On 27 runs the NE mice's Global performance averages 0.311 (from runs cell 13's global_perf column), against 0.357 on one run. With the one-run ACh value the 16-mouse mean would be about 0.351, still outside tolerance, so the outcome holds, but the values are provisional. The KS comparisons in fig2de and fig2fi use these one-run values.
- **Problem 9:** fig2bf reading (a) was not run. The registration-free variant gives a weak B relation (0.059, 5 of 8 mice), which tempers the reading (b) pass.
- **fig2fi:** its outcome rests on the multi-start assumption (section 1).

### 4. Critical findings

Finding 1 (region labels, `finding-region-labels`) is the only one rated critical. Main cell 5 shows what it states:
- 9 of the 12 file labels differ from the Methods order.
- The mask labelled SSs sits 71 columns from the midline at row 285 (posterior medial).
- The mask labelled VISpm is the largest posterior mask (2931 pixels).
- The mask labelled VISl is medial (70 columns).

Main cell 3 shows the labels are identical in all 196 files. The evidence for positions comes from one run, which is adequate since the labels are the same everywhere. `critical` is the right rating: the labels are valid Allen names, nothing in the files shows they are wrong, and anyone selecting regions by label analyses the wrong areas. The finding gives no `versions` or `fixed_in`.
