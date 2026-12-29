**A. Outcomes** (22 claims in the claims file)

| Claim | Outcome | Reason |
|---|---|---|
| recorded-and-analysed-neurons | reproduced | Cell 21: exactly 1244 cells are recorded. Selection (b) gives 729 (xy_total), 731 (xyH_total_dropH) or 703 (xy_visit), all within 697 ± 69.7. |
| fig1a-spatial-information | blocked (data_missing) | The circular spike-time shift needs spike times. The archive listing (below) confirms the dataset has none. |
| fig1a-place-variance-small | reproduced | Cell 24: median VE is 10–19% under every non-degenerate reading, and 97–99% of cells are below 50%. The cells with significant spatial information are replaced by the top cells ranked by spatial information. That does not matter here, because at most about 1% of cells exceed 50%. |
| fig1d-hd-tuning | blocked (data_missing) | Cell 26: the share above the 95th percentile ranges from 8% to 98%, depending on the unknown number of spikes per frame. Burst 1 gives 87–98%, burst 3 gives 25–38%. The data cannot settle it. |
| supfig3-angular-sampling | not_reproduced | Cell 30: the top 10% of bins gives 0.370 against 0.423 for all bins under reading (a), and 0.341 against 0.423 under (b). Spearman ρ = +1.0. Tuning rises as bins are added, which is the opposite of the claim, under both readings and the variant. |
| supfig4-time-shift | blocked (data_missing) | Cell 32: with burst 1 or 2 the criterion holds; with burst 3 it fails (0.451 > 0.424). The outcome rests on spike timing the file lacks. |
| fig1f-not-behavioural | blocked (data_missing) | It needs the heading shuffle on frame-level spikes. Nothing was computed, so the paper's 5% chance level could not be compared. |
| fig2b-rh-tuning | blocked (data_missing) | Cell 28 shows correctly that RH strength under reading (a) is identical to HD strength (difference 3e-16). Reading (b) and the shuffle need frame-level spikes. |
| model-fit | reproduced (method claim, reported not judged) | Cell 34: 729 cells fitted and 538 (73.8%) converge. 53% of reference points sit on a bin centre, and non-converged fits run off to about 1e13 bins. |
| fig2cd-variance-increase | not_reproduced (provisional) | Cell 36, reading (a): mean fractional increase 0.22–0.24 against 0.12 ± 0.012, and maximum 3.7–6.4 against 0.6, in all four fit variants. Reading (b) was not run, although it can be computed (problem 1). |
| other-environments-similar | blocked (data_missing) | The four percentages need the heading shuffle. |
| fig3b-preferred-angle-zero | reproduced | Cell 38: the bin centred on 0° is the most populated, and the V-test gives p ≈ 0 in all variants. But see problem 3: this fit procedure produces the peak even when the true θp values are uniform. |
| fig3a-negative-modulation | not_reproduced | Cell 40: 59.0–60.5% of g values are negative against 38 ± 3.8, in every variant and in converged-only fits (59–62%). |
| fig3c-reference-point-locations | not_reproduced | Cell 42: inside 74.5–80.4% against 64 ± 6.4, near 8–13% against 7 ± 0.7, distal 10–14% against 29 ± 2.9, under both distal bounds. |
| significant-cells-same-parameters | blocked (data_missing) | It needs the shuffle significance from fig1d and fig2b. |
| fig3f-distal-south-east | blocked (metadata_insufficient) | Whether +y is north or south is undocumented. Under +y south the main fit has a distal bin at bearing 180°; under +y north the bins are at 0° and 324°. The dropH and dropxy fits give 216° and 252°, which are not S-E under either orientation. |
| fig3e-no-central-clustering | not_reproduced | Cell 46: 21–40 of 100 bins lie above the per-bin 95th percentile (about 5 expected by chance), stable over 5 seeds, with central/edge ratio 2.1–2.6. |
| fig3g-no-place-reference-correlation | partially_reproduced | Cell 48: reading (b), all fitted cells, gives r = −0.003 and −0.023, both inside the band. Reading (a), points inside the box, gives r = 0.285 (p = 4e-12) and 0.246 (p = 3e-9), in every variant. The paper's p-values imply n ≈ 450–500, which matches reading (a) (about 64% of 697), not (b). |
| supfig9-distal-all-environments | blocked (metadata_insufficient) | The same orientation problem as fig3f applies. The fits in B and C themselves could have been run. |
| supfig9c-global-remapping | not tested (wrongly blocked) | It needs only fits and centres of mass in two environments. Cells are the same across A, B and C (cell 3; Methods: clustering over the 12 sessions of a day). |
| supfig9d-reference-point-stability | not tested (wrongly blocked) | Same as supfig9c: it can be computed from model fits in A, B and C. |
| cutoff-robustness | blocked (data_missing) | It depends on the fig1d and fig2b percentages. |

**B. Problems**

1. [affects a conclusion] Cells 35–36: reading (b) of fig2cd was declared impossible ("needs spike counts per frame"). The fractional increase only needs differences of frame-level sums of squares, in which the sum of nₜ² cancels. So it can be computed exactly from per-bin spike counts k_b and frame counts N_b; I checked this on synthetic per-frame counts and it matches to 1e-15. The not_reproduced outcome for fig2cd therefore rests on one of two readings.
2. [affects a conclusion] Cell 0 table: supfig9c and supfig9d are marked blocked only because of a `depends_on` link. Their analyses use only model fits and place-field centres, which the binned data support in B and C. They could have been tested.
3. [affects a conclusion, interpretive] `hc22.fit_model`, as the paper specifies it (start θp = 0, fminsearch's 0.00025 initial step), pulls θp toward 0. In my synthetic test (no noise, true θp uniform), 42–50% of fitted θp fell within ±18° against 10–23% of the true values. About 30% of fits stuck near 0 with errors over 30°. The "centre" fit also snaps 23–38% of reference points onto bin centres. The fig3b outcome is therefore weak evidence, and the paper's own result may share this artefact. None of this was checked in the notebook.
4. [affects a conclusion] Every distal reference point comes from a non-converged fit: cell 42 reports distal = 0.0–0.9% among converged fits. The fig3c distal share and the fig3f direction test are measuring runaway fits that stopped at 800 evaluations. The notebook prints this but does not discuss it.
5. [may affect a conclusion, unverified] Cells 10–11 and 25: the file holds `StdRateBigBinsXYDirectionAnimalDay`, which the notebook never inspects. If it is a standard deviation across frames, it gives the sum of nₜ² per bin, which would constrain the spikes-per-frame ("burst") assumption behind blocking fig1d, fig2b, fig1f and supfig4.
6. [does not affect a conclusion] `shuffle_cell` draws headings per spatial bin with replacement (multinomial), while the paper permutes without replacement. Separately, my synthetic test of untuned cells with one spike per frame gave 13% false positives at the 95th percentile, against 5% nominal. This comes from heading-sampling bias within bins and is a property of the shuffle itself.
7. [does not affect a conclusion] Cell 34: the starting centre of mass uses `plain`, an unweighted mean over occupied heading bins of all occupied spatial bins. The claims file specifies the rate-weighted centre of mass of r(x, y).
8. [does not affect a conclusion] Cell 5: in some sessions the min-to-max binning differs from the file's `JointProb` by up to 0.006 per bin (the mean bin probability is 0.001). The sessions affected are not listed.
9. [does not affect a conclusion] Cell 46, reading (b): the surrogates are uniform over the extended 20 × 20 grid, whereas the criterion places them uniformly in the box. Reading (b) fails either way.
10. Claims-file readings (reported, not corrected):
    - fig3g leaves the neuron set open, but the paper's p-values (0.27 and 0.52) fit n ≈ 470, i.e. the points inside the box.
    - fig3f/supfig9 use an S-E window of 90–180°, but the Results say the door is "almost due south", which sits on the window's edge.
    - The fig3e rule ("no bin above the per-bin 95th percentile") is the paper's own, but with 100 bins it would fail by chance alone (about 5 bins expected).

**C. What I could not check, and what would have let me**

- **Archive:** listing the `hc-22` bucket shows only `live/RatesNew10BinsEnvABC.mat`, the docs, and `old/ver061/v0_61_RatesNew10BinsEnvABC.mat.zip`. There are no spike times anywhere, so data_missing is confirmed for the shuffle-based claims.
- **StdRate array:** what it measures (across frames, or across visits). A printout of it next to the counts for a few bins would settle whether the burst assumption can be bounded.
- **fig3e:** where the significant bins are (centre or edges). A printout of the `act > p95` map would show it.
- **Parameter recovery:** a synthetic recovery test in the notebook for `fit_model` (θp, sign of g, reference point) would show how much of fig3a/3b/3c reflects the fit procedure rather than the data.
- **fig1f chance level:** the notebook has no estimate to compare with the paper's 5%. A run of the existing `behaviour_corr` path under burst 1 and 2 would give one, at least as a bound.
- **fig2cd and supfig9:** fig2cd reading (b) and the supfig9c/9d analyses are not in the notebook, so I could not give final outcomes for them.
