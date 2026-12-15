**A. Outcomes**

The claims file holds 39 claims. The two notebooks I was given test 23 of them: 12 in `maze_subspaces.ipynb` and 11 in `sleep_membership.ipynb`. Of those 23, 8 reproduced, 5 partially reproduced and 10 did not reproduce. Where a criterion requires several parts and defines no partial outcome, I used partially_reproduced when some parts hold.

| Claim | Outcome | Reason |
|---|---|---|
| methods-cell-counts | reproduced | Maze cell 9: CA1, CA3, CA2 and DG labelled pyramidal, with RSC counted as "not narrow" (reading b), match exactly or within tolerance in every group: 1171/676/708, 275/74/119, 191/42/41/56. |
| fig1e-weight-overlap | reproduced | Maze cell 12: pooled r > 0 for 6 of 6 pairs (r 0.39 to 0.74). Per session, CA1 10 of 10 sessions are positive and significant. The paper's bound of P < 1e-20 is not met for NP RSC (9e-15) or the two SiNAPS CA1-DG pairs (4e-12, 5e-9). |
| fig1f-gini-decrease | not_reproduced | Maze cell 14: no reading gives Page p < 0.05 (lowest 0.061). In most readings the median RSC Gini is above CA1. |
| fig1g-rotation-within-vs-across | not_reproduced | Maze cell 16, n = 13 sessions from 6 mice (the legend's count). Within is significantly larger than across under readings (a) p = 0.010 and (c) p = 0.005. Under (b), within < across in 9 of 13, p = 0.13. The median across angle is 67.9°, so the subspaces are not near orthogonal. |
| ed5a-min-angle | reproduced | Maze cell 18: within < across under (a) p = 0.014 and (b) p = 0.002, n = 10. This may be caused by the dimensionality mismatch in problem 3. |
| ed5b-ca3-rsc-rotation | not_reproduced | Maze cell 20: under (b), CA3 p = 0.82 and RSC p = 0.25. Under (a) and (c), within is significantly larger than across. |
| ed5c-hippocampus-rotates-more | not_reproduced | Maze cell 22: CA1 > RSC p = 1.0 (n = 9). Two sessions have CA1 and CA3 angles of exactly 0.0°, an artefact (problem 2). |
| ed6-cca-same-rotation | partially_reproduced | Maze cell 24: parts (2) (r ≥ 0.98) and (3) (pCCA < CCA in 12 of 12, p = 0.0005) hold, and the CCA and pCCA across angles differ by a median 0.00°. Part (1a) fails as in fig1g (reading b p = 0.13). |
| ed11a-first-dimension-variance | reproduced | Maze cell 26, reading (b): CA1-CA3 p = 0.012 and CA1-RSC p = 0.0005, both positive. Reading (a) fails (0.084 and 0.55). |
| fig2c-weights-across-mazes | reproduced | Maze cell 28, reading (a): R = 0.472, p = 3e-28, within 0.46 ± 0.046. See problem 5: this pooled R is close to what cell-count differences alone produce. |
| fig2d-cross-maze-generalization | partially_reproduced | Maze cell 30: the decrease is significant for all 3 pairs (rank-sum p ≤ 0.011). Not distinguishable from MUA holds for CA1-RSC (p = 0.31) and CA3-RSC (p = 0.063). It fails for CA1-CA3: all 6 values are below MUA, p = 0.031, which is the smallest p possible with n = 6. |
| ed8de-rates-and-information-stable | partially_reproduced | Maze cell 32: rates hold (signed-rank p = 0.95; log-rate r = 0.75). The median change in MI is 75% under (a) and 42% under (b), well above the 10% threshold. |
| fig3b-members-fire-more | not_reproduced | Sleep cell 8: CA1 and CA3 hold (p ≤ 1e-5). RSC p = 0.26 with only 54 cells per group. |
| fig3b-members-burst-more | reproduced | Sleep cell 10: the claim holds under 6 of 8 readings, for example 6 ms ISI with fraction of spikes in bursts: CA1 p = 2e-4, CA3 p = 0.009, RSC p = 0.12. |
| fig3c-members-deep | not_reproduced | Sleep cell 12, reading (a): CA1 holds (members from CA1-CA3, p = 0.015). CA3 p = 0.61 and RSC p = 0.51. |
| fig3d-deep-spatial-superficial-odor | partially_reproduced | Sleep cell 14: in navigation, deep (larger y) > superficial, p = 0.003. In the odor sessions there is no difference, p = 0.45. |
| ed10-odor-vs-maze | reproduced | Sleep cell 16: every rank-sum p ≥ 0.20. Power is low (4 odor sessions). |
| fig5b-post-sleep-reactivation | partially_reproduced | Sleep cell 18: CA1-CA3 rises in NREM (p = 0.002) and in ripples (p = 0.001), and the CA1-RSC ripple test gives p = 0.42 as the claim expects. The CA1-RSC NREM increase fails (p = 0.38). |
| fig5b-pre-sleep-near-zero | not_reproduced | Sleep cell 20: t = 1.21, 1.49, −2.63, 1.47 against the paper's 0.58, 1.95, −4.56, 2.54; none is within tolerance. The signs match, but CA1-RSC ripples is not significant (p = 0.18), so the significance pattern does not match. The n is 11 and 10, against the paper's 10 and 12. |
| ed17c-weights-stable-ca1-rsc | not_reproduced | Sleep cell 22: p = 0.15, and 0.064 with partner weights included. |
| ed17d-ca1-ca3-aligns-after-maze | not_reproduced | Sleep cell 24: CA1-CA3 p = 0.064 (CA1 weights) and 0.052 (partner weights). |
| ed17g-rsc-rates-stable | reproduced | Sleep cell 26: over entire epochs p = 0.68, median change −4%. |
| ed15-sorting-quality | not_reproduced | Sleep cell 28: members have higher refractory violations in 2 comparisons, CA3 in CA1-CA3 (p = 0.008) and CA1 in CA1-RSC (p = 0.029). |

The other 16 claims (ed7, fig1i, ed9, ed10d, fig3d-visual-deep, ed13, fig4c, ed14c, ed16, fig4e, fig5d, fig5e, fig5f, ed3b, ed12, ed8c) are in no notebook I was given. The maze notebook's table says only "in the other notebooks, or blocked", and the attempt record is not available to me, so I give no outcome for them. On the archive, the API lists 22 assets and 6 subjects. The variables the helper reads (spike times, cell type and area, unit positions, waveforms, 25 Hz position and speed, a sleep-state table with Ripple intervals, and an odor table with stimulus identity) cover every one of these claims except the two Allen claims (fig3d-visual-deep, ed13), whose data are outside the dandiset but public. Trials and run direction can be derived from position. In sub-M05 20240729 the position values are about 100 times too small; that session can be rescaled or excluded. ed10d is a methods_underspecified case, not missing data. `subspace.LAGS` and `lag_profiles` exist, so ed7 was apparently run in a notebook I don't have.

**B. Problems**

1. [affects a conclusion] **RSC population.** `Session.cells` / `build` use the rule `rule="pyr"` for RSC, which gives 207 novel-maze and 24 two-maze RSC cells against the paper's 708 and 119. The Methods say "For RSC recordings, cells were divided into pyramidal cells and narrow interneurons", the claims-file header gives the code's not-narrow rule, and the notebook's own count check (cell 9) matches the paper only under not-narrow. Some sessions are left with 3 RSC cells (M02 20240312, M05 20240731). This affects every claim involving RSC, including RSC as the conditioning set Z for CA1-CA3: fig1f, ed5b, ed5c, ed6, ed11a, fig2c, fig2d, ed8de, fig3b-fire (RSC n = 54), fig3c, fig5b, ed17c/d/g, ed15 and ed10. The claims-file header is ambiguous here: it calls the not-narrow rule "the code", where the Methods make it the paper's definition of RSC pyramidal cells.
2. [affects a conclusion] **`matched_angles`, `k = min(fits k, nmin)`.** When the smallest region has 3 or 7 cells, the subspace fills the whole subsampled space and the angle is exactly 0. A synthetic check confirms this: a 3-dimensional basis in R³ against any 2-dimensional subspace gives 1e-14°. This produced the 0.0° CA1 and CA3 values for M03 20240623 and M05 20240731 that decide ed5c. Without those two sessions, CA1 > RSC gives p = 0.22 (n = 7).
3. [affects a conclusion] **`rotation_table` / `window_angles`: unequal dimensionality.** The within angle uses all k significant dimensions of one pair (k up to 13). The across angle has only min(k1, k2) angles (often 1 to 4). The largest of more angles is larger and the smallest is smaller, which biases fig1g and ed5b toward within > across and ed5a toward within < across. The paper does not fix the window-fit dimensionality, but no matched-dimension reading (for example first dimension only) was run.
4. [affects a conclusion] **fig2d, maze cell 30.** MUA here is the equal-weight sum of z-scored activity, not summed spike counts. The CA1-CA3 "not distinguishable from MUA" failure depends on this, and the raw-sum reading was not run. Halves are of running time, not of trials; this is stated and reasonable.
5. [does not affect a conclusion under the criterion] **Pooled weight correlations, fig2c and fig1e reading (a).** Weights are unit-norm, so cells in regions or sessions with few cells have larger magnitudes in both subspaces. In a synthetic test, independent magnitudes pooled across N = 3 to 120 gave r = 0.42 (p = 2e-12), close to the reported 0.47. The criterion prescribes pooling, but the fig2c value cannot be told apart from this artefact with the outputs shown. fig1e is supported by the per-session results.
6. [does not affect a conclusion] **Seed sensitivity, maze cell 34.** k changes between 0 and 1 across seeds in M01 20240312, so the inclusion of borderline sessions depends on the seed. It was checked on one session only.
7. [does not affect a conclusion] **Stated deviations.** Matched-subsample and sleep fits (ed5c, ed17d) keep the maze k with no surrogate test of their own. fig3d and some variants fall back to the first dimension when k = 0. These are stated and minor.
8. **Verified correct on synthetic data:** `pcca_from_cov` matches the regress, ridge and eigen route (ρ and weights to 1e-7); `lagged_cross` matches np.roll; `gini`, `members` and the Page column order (RSC, CA1, CA3 tests CA3 > CA1 > RSC) are correct. The `hill_fp` form and the sleep and ripple covariances also look right.

**C. What I could not check**

- The 16 claims above. Their notebooks, which would include a lag notebook for ed7, were not supplied.
- Every RSC-dependent result under the not-narrow RSC rule (problem 1). Rerunning cells 14 to 32 and the sleep notebook with `rule="not_narrow"` for RSC would settle it.
- ed5c with the `min(k, nmin)` cap removed (for example, leave out a region when k ≥ nmin).
- Within and across angles computed with the same number of dimensions (first dimension only, or min(k1, k2) for both).
- The fig2d MUA computed from raw summed spike counts.
- fig2c R per region and per session.
- Whether the files contain an `intervals/trials` table. The notebook never lists the file groups, and the API metadata does not show them. A printout of each file's top-level groups would answer this.
- That spike times and position share one clock. The notebook says it is not shown directly; a place-field printout for one session would show it.
