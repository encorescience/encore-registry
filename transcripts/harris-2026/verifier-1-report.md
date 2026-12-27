**A. Outcomes** (36 claims in the claims file; the notebook tests 34 on 9 of its 58 kept sessions and marks 2 as blocked)

| Claim | Outcome | Reason |
|---|---|---|
| session-selection | reproduced | With per-area boundaries and rolling d′ > 1, 58 sessions from 37 mice, both within tolerance (cell 7). Whole-session d′ gives 55/35, also within. The pooled-boundary readings give 41 to 44 sessions and fail. Genotype×sex is close to Table 1 (wt 10M/6F against 11/5; Sst 7/9 against 6/9; Vip 5/0 against 4/1). |
| fig2ab-spectral-peaks | partially_reproduced | Theta peak is 6.8 to 7.0 Hz in every area and residual > 1 over all of 30 to 100 Hz (cell 14). The "VISp only" gamma test fails because every other area has a peak at exactly 60.0 Hz, which is mains/screen refresh (problem 3). VISp's peak is at 53.3 Hz. |
| fig2c-theta-power-depth | partially_reproduced | Knee readings: all six taus positive with p < 0.01, but VISam 0.58 to 0.61 is outside [0.15, 0.34] and VISl/VISrl/VISal are above 0.484. Code readings (fixed fit): VISal and VISam are not significant (cell 16). |
| fig2e-theta-hierarchy | partially_reproduced | Fixed/theta1: positive at all 20 depths, maximum at 0.225 (L2/3), but significant at 19 of 20 (depth 0.025, q 0.056). Knee/theta3: negative at depth 0.025 and maximum in L6 (cell 19). |
| fig2-gamma-depth-hierarchy | partially_reproduced | 2 of 4 parts hold (cell 21). Part (2) fails (VISpm |τ| 0.40, VISrl 0.255). Part (4) fails: spontaneous τ is negative at all 20 depths, but q is 0.010 to 0.03 at most of them, so only 1 depth passes q < 0.01. |
| fig2f-exponent-depth | reproduced | Holds under the code's fixed 3 to 300 Hz fit: VISp 0.181, VISam 0.558, all others in range, all p < 0.01. Fails under the knee fit (VISp τ 0.00, p 0.34) (cell 23). |
| fig2h-aperiodic-hierarchy | reproduced | 3 of 3 parts hold only with the fixed fit and the z-scored intercept. The other three readings give 2 of 3 (cell 25). |
| supp1-exponent-hit-miss | not_reproduced | Largest |hit−miss| is 0.086 in VISal; VISp's largest is 0.071 (cell 27). Only the mean-spectrum reading was run. |
| theta-negative-frequency-rare | reproduced | Fraction is 0.0156, below 0.022 (cell 29). |
| fig3a-bidirectional-wavenumber | reproduced | Median pre-onset 0.10, onset −2.10 (p 0.004), offset 1.59 (p 0.004). The mean over sessions agrees (cell 32). |
| fig3b-miss-weaker-onset | reproduced | Miss is less negative than hit in 9 of 9 sessions, p 0.0039 (cell 34). |
| fig3c-flash-downward | reproduced | Positive at 18 of 20 depths; no negative onset k in L5/L6 (cell 36). |
| fig3e-flash-order-parameter | not_reproduced | VISam (−0.12, p 0.004) and VISrl (−0.09, p 0.027) are significantly below zero at onset. The offset part holds for VISp and VISl (cell 38). The criterion has no partial outcome. |
| fig3d-onset-order-parameter | reproduced | VISal −0.279 and VISl −0.274 are the two most negative. VISpm and VISam (−0.085, −0.092) are weaker than VISp (−0.135) (cell 41). |
| fig3d-offset-order-parameter-hierarchy | partially_reproduced | Group τ −0.563 is within tolerance, p ≈ 1e-6. Individual τ −0.733 is 0.133 from −0.60, just outside the 0.13 tolerance, p 0.02 (cell 43). |
| fig3f-lda-pre-offset | reproduced | Main null (a): accuracy 0.680, null 0.503, difference 0.170, p 0.002, all within tolerance and stable over 5 seeds. The null is 0.50, matching the paper's 0.5. The Results' "probe-shuffled" reading (c) fails: null 0.608 (cell 46). |
| fig3f-lda-post-offset | reproduced | 0.658, within 0.68 ± 0.10 (cell 47). |
| fig3f-lda-order-parameter-beats-lfp | reproduced | LFP 0.604, difference 0.055, p 0.004 (cell 48). |
| fig3g-lda-weights | reproduced | All four normalization × aggregation readings hold (cell 50). |
| supp3-task-engagement | partially_reproduced | Part 1 holds. Part 2 is reversed: active minus passive is negative at onset and positive after offset in all six areas (cell 52), which agrees with the main text and not the legend. |
| supp2-offset-theta-frequency | blocked (other) | Not run. "too_large" is not justified (see section 4 below). |
| fig4b-anatomical-switch | blocked (other) | Signs and magnitudes hold (−1.35, 0.87). The required BH q < 0.001 cannot be reached with 9 sessions (minimum exact Wilcoxon p is 0.0039; cell 53 says so). The observed minimum q is 0.62. |
| fig4d-functional-switch | not_reproduced | −0.81 and 0.56 are both outside ±0.05 of ∓0.5. Significance cannot be reached at n = 9 (cell 56). |
| supp16-flash-no-interareal | blocked (other) | The absence test has no power: the same test finds nothing in the task condition either (cell 55, minimum q 0.62), so "no significant point" (cell 57) carries no evidence. |
| supp13-15-band-and-filter-variants | partially_reproduced | Part 1 holds (0.659 and 0.608 are below 0.681). Part 2 is met only because significance is unreachable at n = 9. Part 3 fails: the lag is 91 ms (cell 59). |
| fig5a-packet-duration | not_reproduced | 29.6 ms (reading a) and 26.6 ms (reading b), against 40 ± 5.5 (cell 62). |
| fig5b-packet-width | not_reproduced | Mean width 118 µm against 457. Onset packets are wider than offset packets in 9 of 9 sessions, the opposite of the claim (cell 63). |
| fig5b-width-hierarchy | not_reproduced | Individual τ −0.467 but p 0.176 with the claim's seed; group τ −0.318, p 0.0008. The widths themselves are about 4 times smaller than the paper's (cell 64). |
| supp9-comodulograms | blocked (other) | Not run. "too_large" is not justified (see section 4 below). |
| fig5c-pac-layers | partially_reproduced | Fails under the main reading (spontaneous: VISl maximum in L6). Holds under the code's Natural_Images variant (cell 66). |
| fig5d-gamma-preferred-phase | partially_reproduced | Fails under spontaneous (VISl at 11°). Holds under Natural_Images (cell 67). |
| fig5e-spatiotemporal-pac | partially_reproduced | The higher-area part holds. The lower-area part fails: VISp offset maximum in L6, VISl onset maximum in L2/3 (cell 68). |
| fig6ab-spike-coupling-superficial | reproduced | Superficial PPC and SAC are above deep in VISp and VISl (p ≈ 0), and above VISpm/VISam, for both unit sets (cell 71). |
| fig6c-spike-preferred-phase | not_reproduced | 1 of 6 areas. Infragranular units also prefer near-trough phases, 123° to 171° (cell 72). |
| fig6d-hit-miss-phase | not_reproduced | L2/3 is significant in 0 of 4 areas under either sensitivity rule. The largest rank-biserial is in VISal L4, not VISl L4 (cell 73). |
| fig6eg-hit-firing-rate | partially_reproduced | All four low areas have significant bins in 75 to 105 ms. Under no reading are both effect sizes in tolerance: (a) VISp 0.61; (b) VISrl 0.58. Unit counts from 9 sessions cannot be compared with 504/346/271 (cell 74). |

**B. Problems**

1. [affects a conclusion] Cells 8 to 10 analyse only 9 of the 58 kept sessions. This makes BH q < 0.001 unreachable for fig4b, fig4d and supp13-15 part 2, and it leaves the absence claims (supp16, supp13-15 part 2) with no power. It also probably accounts for near-misses in fig2-gamma part 4 (q 0.010 to 0.03) and fig5b-width-hierarchy. At the measured 13 to 19 min per session with 3 workers, all 58 sessions would take about 5 h.
2. [affects a conclusion] Cell 14 (`rel_peaks` window 49.5 to 60.5 Hz). Every non-VISp area peaks at exactly 60.0 Hz, which the paper names as mains and screen refresh. The claims file's tolerance window includes 60 Hz, which misreads the paper. The notebook applied it without excluding 60 Hz, so the "VISp only" failure is an artefact.
3. [affects a conclusion] Cells 26 and 27: the per-trial exponent reading that supp1's criterion requires was not run.
4. [affects a conclusion] Cell 68: the pooled-over-sessions reading for fig5e was not run. Cell 21: fig2-gamma was run only with knee/theta3, although fig2c shows the fit reading changes the outcome. Cell 19: only 2 of the 4 fit × denominator combinations were run for fig2e.
5. [affects a conclusion] `gamma_packets`: the zero level is taken from `find_peaks` left/right bases (the lowest point out to the next higher peak). The Methods and Fig. 5a say "closest/smallest adjacent minimum". Width is the bounding box of FWHM time masks, while the legend says "contiguous channels with a connected local maximum". 47% of packets are one channel wide (cell 63). Reading (b) takes the last component by onset; whether Julia's `component_lengths |> last` means that was not checked. fig5a, fig5b and fig5b-width-hierarchy rest on this.
6. [affects a conclusion] `laplacian_at`: the value of the CCF Laplacian potential is used as normalized streamline depth (a stated assumption). That potential is not linear in distance along the streamline. Every depth binning, the span check (< 0.1, > 0.9) and the layer-of-maximum claims (fig2e, fig5c, fig5e) depend on it.
7. [affects a conclusion] Cell 4: the CCF voxel's area matches the file's structure label for only 60.2% of cortical channels. This was not investigated, yet layers come from those voxels and feed the selection (layers present, boundary IQR) and every layer claim.
8. [affects a conclusion] Cell 64 (`individual_tau`): one probe shuffle per session makes the individual p swing from 0.012 to 0.176 across seeds. The fig5b-width-hierarchy outcome depends on the seed.
9. [affects a conclusion] supp2 and supp9 are marked too_large without a measured cost (see section 4 below).
10. [does not affect a conclusion] `hier_order_param` (Eq. 15 as printed) is unbounded. A perfect feedforward ordering gives 4.09 on a synthetic test, and the VISl–VISrl pair has weight 23 out of about 122. "Approaching ±1" is therefore not a coherence fraction. The claims file says the paper's code uses the same form, so the values are on the paper's scale.
11. [does not affect a conclusion] `dprime`: the rolling d′ is not limited to engaged trials as AllenSDK's `mean_dprime` is. Both d′ readings fall within tolerance.
12. [does not affect a conclusion] Cell 7: 4 of the 6 hand-excluded sessions were already removed by the automated filters (d′ step 60, manual step 58), so the kept set probably differs from the paper's even though the counts agree.
13. [does not affect a conclusion] fig3d-offset: with 6 areas τ moves in steps of 0.133, so −0.733 is one step from −0.60. The partial outcome is a step-size effect.
14. [does not affect a conclusion] Synthetic checks passed:
    - wavenumber sign (a downward wave gives k = +3, R = 1)
    - group and individual τ tests
    - LDA null (0.49)
    - Tort MI preferred phase (−170° for trough coupling)
    - rank-biserial
    - a single packet (39 ms, 400 µm)
    - the causal 3 to 10 Hz Butterworth (order 4) has about 100 to 130 ms group delay at 5 to 8 Hz, consistent with the paper's 125 ms. The notebook's filter-order reading is reasonable.
    
    I found no train/test leakage: features are standardized on the training folds.

**C. Not checked, and outputs that would have settled it**

- fig2ab: residual peaks in 45 to 58 Hz per area with 60 Hz excluded or notched.
- fig4d: `FFscore_grating_10.npy` area order (`read_ff` assumes it). Printing the file's area labels or the raw matrix would settle this.
- Problem 7: a crosstab of the file's structure label against the CCF voxel area, with the distance to the nearest boundary.
- Problem 6: the Laplacian value against a distance-normalized depth for a few probes.
- fig5a and fig5b: one example trial's packet mask and the distribution of channels per component.
- fig4b, fig4d: per-session real and null A at the extreme points, to show how consistent the sign is across sessions.
- Session selection: which sessions the abnormality step drops, and whether the 6 manual exclusions pass the automated filters.
- A_θ normalization, filter order and packet details in SpatiotemporalMotifs.jl and its dependencies: I had no code, so these were not checked.

**4. Blocked claims, checked against the archive**

The DANDI API for 000713 v0.240702.1725 shows 4293 assets with LFP and Units. Each session has one LFP NWB per probe (about 4.2 to 4.9 GB each), and the notebook already streamed the spontaneous, flash and change-trial LFP for 9 sessions.

- **supp2:** Prony fits are small least-squares problems, about 120 channels × 250 trials × 9 model orders per session, so they can run on the same 9 sessions.
- **supp9:** the comodulogram is heavier (37 × 101 bands) but can be done on those sessions with a channel subset or a coarser band grid. That tests at least the location of the comodulogram maximum.

Neither claim is blocked by the data.
