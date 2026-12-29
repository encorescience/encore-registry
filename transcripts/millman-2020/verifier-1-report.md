**A. Outcomes (31 claims in the claims file)**

| Claim | My outcome | Reason |
|---|---|---|
| manifest-sessions | reproduced | Cell 15: all 35 of 35 manifest VISp sessions are found with matching genotype and depth. Mouse counts match per line (Vip 3, Sst 5, Cux2 4, Rorb 3, Rbp4 3, Ntsr1 4). |
| fig2a-majority-responsive | reproduced | Cell 19: the pooled fraction is 0.645 under the Methods test and 0.647 under the code's. 5 of 6 lines are above 0.5 (Ntsr1 0.444). Stable across the five seeds. |
| fig2b-vip-low-contrast-front-to-back | not_reproduced | Cell 21: 0.706 of 34 responsive Vip cells count (0.667 with the code's test), below the 75% floor. No responsive Vip cell peaks at 45°. The variant gives 0.882, which is reported only. |
| fig2c-vip-greatest-bias | not_reproduced | Cell 24: Vip has the largest r_bias under every reading. Its direction is −26.3° at 5% and −42.7° at 10%, outside the criterion's 22.5° bound under every reading and both O1/O2 variants. |
| fig2s1a-vip-bias-consistent | not_reproduced | Cell 27: the counts match (6 sessions, 3 mice). Only 3 of 6 session vector sums lie within 45° (−47°, −63°, and an undefined angle with r=0 from n=2). Partial needs 5 of 6. |
| fig2s1b-running-not-direction-selective | reproduced | Cell 29: the Vip mean is 0.124 under reading (a) and 0.125 under (b), against chance 0.125 with balanced classes, so within 0.05. Same for all seeds and all lines. |
| fig2d-vip-suppressed-by-contrast | not_reproduced | Cell 31: Vip has the largest fraction under both readings. Code reading: Vip 0.190 is short of 2 × Cux2 (0.098). Legend reading: Cux2 0.160 and Rbp4 0.154 exceed 10%. See B3. |
| fig2s2-vip-fluorescence-suppression | reproduced | Cell 33: n = 63 (expected 63 ± 6.3). Reading (a): +0.149 ± 0.024 at 5% and −0.042 ± 0.012 at 80%. Reading (b) passes as well. |
| fig2e-vip-low-sst-high | reproduced | Cell 37: Vip LP 0.941. Sst HP 0.952 to 0.968 under both readings, all seeds and both O2 variants. |
| fig2e-pyramidal-layer-progression | not_reproduced | Cell 39: Cux2 HP 0.433 is the lowest and p < 0.05 against both deep lines. But Rbp4 (0.714) and Ntsr1 (0.811) are below the 90% "almost exclusively" threshold under both readings. |
| fig2e-layer4-both-preferences | reproduced | Cell 41: Rorb LP 0.290 and HP 0.629 under (a); 0.310 and 0.614 under (b). |
| fig2c-l23-bias-low-contrast | partially_reproduced | Cell 25: Cux2 exceeds the bound at 5% (6.8°) and 10%, but the 10% angle is 24.9° (> 22.5°). No exceedance at 20 to 80%, and no deep line exceeds the main (2994d41) bound. This is the "one of 5% and 10% only" clause. |
| fig2-sst-weak-selectivity | not_reproduced | Cells 43 and 44: Sst median gOSI and DSI are below all four pyramidal lines. But the Sst vector sum exceeds the null bound at 60% (0.317 vs 0.272) and 80% (0.365), with and without the 250 µm session. |
| fig2-pyramidal-selective-tile-directions | not_reproduced | Cell 45: tiling holds. Median DSI of Rbp4 (0.468) is below Vip (0.494). See B5. |
| fig2-transition-near-20-percent | reproduced | Cell 47: 5 of 6 lines have their largest change at 10–20 or 20–40%. Vip's is at 5–10%. |
| fig3-running-increases-activity | reproduced | Cell 51: running exceeds stationary in all 4 lines under reading (b), but only 3 under (a), where Vip reverses. The Vip difference is not significant (Wilcoxon p = 0.42, 18 cells with data). |
| fig3-vip-running-front-to-back | reproduced | Cell 53, responsive cells: the running peak is 0°/5% (0.0103). Stationary there is 0.0020, above 0 and below running. No other stationary condition exceeds 2 SE. The all-cells variant peaks at 315°. |
| fig3-sst-running-high-contrast | not_reproduced | Cell 55: running exceeds stationary at high contrast. With the 250 µm session the tuning peaks at 0°, but min/peak is 0.468 (< 0.5). Without it the peak is at 45°. |
| fig3-cux2-low-over-high | reproduced | Cell 58: low > high, running and stationary, under both readings. All 8 directions are above 0 at low contrast while running. |
| fig3-rorb-comparable-across-contrast | not_reproduced | Cell 59: (a) ratios are 2.20, 1.11 and −0.52; (b) 1.00, 0.71 and 1.80. Neither reading has all three in 0.67–1.5. |
| fig3-low-contrast-enhancement-specific | reproduced | Cell 61: Vip and Cux2 enhancement each exceed Sst and Rorb under both the difference and the ratio. |
| fig4-glm-sparse-weights | not_reproduced | Cell 66: no combination of readings passes for all three lines. Cux2 has 5 to 10 non-zero terms everywhere, below 10.8. |
| fig4b-vip-glm-terms | partially_reproduced | Cell 68: 7 or 8 of the 8 groups are non-zero under every reading. The named terms are the largest only in the statsmodels fit, which has 7 of 8 groups. |
| fig4c-sst-glm-terms | partially_reproduced | Cell 69: the high-contrast and dir0 terms are non-zero everywhere. At least 6 running × direction terms appear only in the statsmodels fit, and there the named terms are never the largest. The O2 variant was not run (B6). |
| fig4d-cux2-glm-terms | not_reproduced | Cell 70: at most 3 of 8 direction terms are non-zero under every reading, so even the partial clause fails. |
| fig5c-model-reproduces-tuning | reproduced | ssn cell 4: VIP at input 80 is below its zero-input rate for all 6 directions. The VIP maximum is at 0° and input 9.5, below the SST peak input (80). |
| fig5d-vip-sst-ablation-gain | not_reproduced | ssn cell 6: the VIP peak at 9.5 is within 10 ± 1, and the ablation lowers Pyr, PV and VIP. But Pyr and PV gain peak at 5.6 and 5.7, more than 1 a.u. from the VIP peak. |
| fig5e-pv-weak-sst-strong-inhibition | reproduced | ssn cell 8: PV dominates at 0.1 and SST at 80 (crossover at 13). From 15 to 80, the added inhibition is 0.967 of the added external input. |
| fig5g-isn-transition-and-critical-weight | blocked (methods_underspecified) | ssn cell 10: the critical scale lies between 1.0 (−0.61, stable) and 1.1 (−0.672), consistent with the paper normalising the critical value to 1.0. The ISN transition depends on G(0), which is garbled in the text. None of the three readings run lands near 52.5, but a fourth, untried reading probably does (B1). |
| fig5i-gain-enhancement-low-input | not_reproduced | ssn cell 12: the peak gain difference rises to scale 0.6 (0.434) and then falls (0.219 at scale 1.0), so it is not monotonic. |
| fig5jl-pv-sst-ratio-robust | not_reproduced | ssn cell 14: instability at ratio 1.0 is within tolerance (0.855 to 1.045). No bifurcation is found near 0.8: the first rate jump is at 1.0. The rule for "discontinuous" is the author's own, and the result could change under B1. |

**B. Problems**

1. [affects a conclusion] ssn cell 10 and `ssn.run` (stability): the three readings of the flattened "G = 30 2 π" leave out 30·√(2/π) ≈ 23.94, which fits the flattened text as well as 30/√(2π) does. With W_EE·2k = 0.00296 (from the printed coefficients), this reading gives 0.0709 per unit input. The printed requirement for a crossing at 52.5 is 0.0717. From the printed currents, the pyramidal input I reaches the needed 14.11 near input 54, inside the tolerance and close to the legend's "~55". This could move fig5g to reproduced and change the transition-input part of fig5jl.
2. [affects a conclusion] ssn cell 14: "bifurcation" is defined as a factor-2 rate jump between neighbouring ratios. This is the author's assumption and is too coarse for a 0.05 grid. The "decreasing below the bifurcation" check is also vacuous for two of the readings, which have at most one finite value. The fig5jl outcome rests on these choices.
3. [may affect a conclusion] fig2d, cell 31: the legend asks for family-wise error < 0.05. The legend reading uses an uncorrected per-cell 0.05. Only the "no other line above 10%" part fails (Cux2 0.160, Rbp4 0.154), while Vip is already ≥ 2× every other line. A corrected threshold could flip the outcome and was not run.
4. [does not affect a conclusion, as far as can be seen] `chisq_pvalues` / `_chi`: a cell with no events gets obs = 0, and every shuffle is 0, so p = 0 and the cell counts as responsive. I confirmed this on synthetic input. The strict ">" with tied statistics also pushes p down for very sparse cells: a single-event cell gets p = 0.0075 under the Methods form. The notebook never reports how many cells have no events.
5. [may affect a conclusion] The O1 code variant (`resp_c`) was not run for fig2s1a, fig2-sst-weak-selectivity, fig2-pyramidal-selective-tile-directions or the Figure 3 claims. The O1 rule is that a claim holds if it holds under either reading. The pyramidal claim fails on margins that the code's set (36 Vip cells instead of 34) could reverse: DSI Rbp4 0.468 vs Vip 0.494, and gOSI(θ) 0.303 vs 0.311. fig2s1a hangs on sessions of 2 to 5 cells.
6. [does not affect a conclusion] Cell 69: the Sst GLM without the 250 µm session was not fitted, although the fig4c criterion asks for both O2 readings.
7. [does not affect a conclusion] Cells 63 and 64: the penalty is chosen with the notebook's own proximal solver but then applied to statsmodels (maxiter 200). The two disagree a lot: Vip has 24 vs 15 non-zero terms, and Sst has 3 vs 8 running × direction terms. The statsmodels fit is probably not converged. The partial outcomes of fig4b and fig4c hold under every reading, so the outcomes stand, but the term sets are solver-dependent.
8. [does not affect a conclusion] Cells 49 and 51: sessions with no condition meeting the 4 running / 4 stationary rule still count toward `sessions`. Only 18 of 32 Vip cells contribute, which is not stated.
9. [does not affect a conclusion] Cell 27: one session's angle (90°, r = 0, n = 2) is undefined but is counted as a failure.

**C. What I could not check**

- Whether the ports match the paper's code: `chisq_categorical`, `test_SbC`, `contrast_model_selection`, `direction_bias_across_sessions`, `model_by_cre_CI_plot`, `contrast_GLM` (including its maxiter), and `SSN_flexible_size.py` (W normalisation, so the G(0) arithmetic in B1 rests on `ssn.normed_sum` being right). The repository is not among my materials. A cell printing the ported functions next to the originals would settle this.
- Outputs that would have let me decide, if added:
  - the full I(x) and E-E stability at scale 1 and per PV ratio under the 30·√(2/π) reading (B1, B2);
  - the number of cells with zero events, and their p values (B4);
  - the fig2d legend reading at a family-wise corrected threshold (B3);
  - the fig2s1a, gOSI/DSI and Figure 3 tables with `resp_c` (B5);
  - the Sst GLM without 788395529 (B6);
  - statsmodels convergence flags at the chosen penalty (B7).
- Archive check: the API lists 100 NWB files and nothing else, so no model output is held there. The only claim treated as blocked, fig5g, is a simulation, and the archive cannot help with it.
