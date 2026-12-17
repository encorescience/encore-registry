**Verifier report, round 1: Schnabel et al. 2018 on EBRAINS NHHM-1S5 v1**

The claims file has 24 claims. Of these, 8 are blocked, 10 reproduced, 4 partially reproduced and 2 not reproduced.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| beh-stage1-learning | blocked (data_missing) | I queried the archive API: 82 objects, all V1 MUA/LFP, single-unit (SUA) and code files. There are no touch-screen or behavioural files, and the paper says the data are available on request. |
| beh-stage2-no-cost | blocked (data_missing) | Same as above. |
| beh-stage3-no-immediate-transfer | blocked (data_missing) | Same as above. |
| beh-stage3-sessions-to-criterion | blocked (data_missing) | Same as above. |
| beh-size-generalization | blocked (data_missing) | Same as above. |
| beh-position-generalization | blocked (data_missing) | Same as above. |
| beh-phase-generalization | blocked (data_missing) | Same as above. |
| rf-size-and-centering | blocked (data_missing) | The file list has no receptive-field mapping or fitted-RF files. One caveat: the variables inside the FG `.mat` files were never listed, so RF fields stored inside them are not ruled out (see C). |
| fig2e-example-site | not_reproduced | Cell 21: the late ANOVA holds (p = 2.7e-12, or 1.3e-10 under the paired reading), and so does edge > figure. But figure > ground fails Bonferroni under both readings (p × 6 = 0.17 and 0.20; it is 0.013–0.26 across seeds). An early comparison is also significant: edge vs figure p = 0.0086, ANOVA of the three p = 0.027. The criterion's partial outcome needs every late result to hold, so it does not apply. The site itself is confirmed: exactly 66 figure and 66 ground trials, which fits F(3,195). |
| fig3b-edge-late | partially_reproduced | Cell 25: late t(20) = 13.18, p = 2.5e-11, against the paper's 13.7. The early test is significant under every meaningful reading: p = 0.0005 (primary), 0.0005 (700 µm span), 0.0033 (authors' code). The paper has p = 0.058. |
| fig3b-figure-late | partially_reproduced | Cell 24: late t(28) = 6.40, p = 6e-7. Early p = 0.0065 under the primary reading and 0.0004 with the 700 µm span. Only the authors'-code variant, which is not a claims-file reading, gives early p = 0.053. |
| fig3e-dprime | not_reproduced | Cell 27, per MUA site (which is how the paper's text puts it): edge 0.652 or 0.742, figure 0.245 or 0.264. All fall outside the tolerances of 0.711–0.869 and 0.279–0.341. Only the authors' code, which computes d' per layer per penetration and is not a listed reading, gives 0.796 and 0.304. |
| fig3a-hole-delayed-response | reproduced | Cell 33, reading (a): late hole response vs baseline, t(21) = 5.44, p = 2.1e-5. Hole latency is 73.3 ms against 74.6 ms for figure-ground modulation; the bootstrap CI of −11.8 to 9.9 ms contains 0. |
| latency-visual-before-modulation | reproduced | Cell 29: latencies 53.6, 70.7 and 74.6 ms, all within tolerance. Cell 30: both orderings hold with bootstrap p = 0.000 out of 500 resamples, whether penetrations or trials are resampled. |
| latency-edge-equals-figure | reproduced | Cell 31: −3.9 ms. Resampling penetrations gives p = 0.28–0.40 (CI upper bound 2.6–3.9). Resampling trials gives p = 0.08–0.16, a borderline result (problem 5). |
| fig4ab-single-units | reproduced | Cell 35, with 85 and 59 units: t = 1.17 (p = 0.25), 2.13 (p = 0.037), 5.61 and 5.02. These match the paper almost exactly. |
| fig4cd-single-unit-hole | reproduced | Cell 36, reading (a): 24 of 59 units (tolerance 22.5–27.5). Population t = 3.92, p = 2.4e-4. No early increase: p = 0.17. |
| fig5a-sustained-deep | reproduced | Cell 39: late responses L2/3 0.074, L4 0.148, L5 0.176, L6 0.216. Late/early ratios L2/3 0.40, L5 0.92, L6 1.33. Onsets spread 1.3 ms, inside the 10 ms bound. |
| fig5b-laminar-figure-ground | partially_reproduced | Cell 40: the layer effect holds under all four readings (GG p = 0.018–0.033). L5 < L2/3 never reaches significance (Bonferroni p = 0.083–0.16). L5 < L4 does so only with the shallower boundary rule (p = 0.028 and 0.038). The paper's exact numbers (F(1.36, 38.1) = 6.38, p = 0.017 and 0.025) appear only under the authors' code, which mean-fills missing cells. |
| fig5b-laminar-edge | partially_reproduced | Cell 41: the layer effect has GG p = 3e-6. But L4 vs L6 has p = 0.0024, above the required 0.001, and L6 < L5 has p = 0.74 or 1. Both hold only in the authors'-code variant. |
| fig5a-laminar-hole | reproduced | Cell 42, window (a): GG p = 0.001 and lower-bound F(1,21) p = 0.0096. L2/3 is below every other layer (p = 0.019, 3.6e-5, 4.9e-4). Holds under all readings. |
| fig6a-csd-feedforward | reproduced | Cell 45: significant sink in L2/3 and L4 from 45.7 ms, strongest at 62.8 ms. The L5 sink is strongest at 85–86 ms, while the upper layers turn to source (mean map). Same under all 4 readings × 5 seeds. |
| fig6b-figure-sink-l23 | reproduced | Cell 46: the figure-minus-background sink in L2/3 starts at 73–75 ms, with an L5 source from 79–88 ms. The edge-minus-background sink in L2/3 starts at 65–67 ms. All readings agree. |
| fig6d-hole-csd | reproduced (weak) | Cell 47: first sink in L5 at 56–59 ms, then L2/3 at 89–90 ms. The sink's centroid moves down from 146 to −168 µm between 100 and 200 ms. The criterion's lower-edge test passes literally (deepest later point is below the onset point), but the fitted slope of that edge is positive, i.e. upward (problem 6). |

### B. Problems

1. **[affects a conclusion]** `fig3e-dprime`, cell 27. The paper's d' values are matched only by layer-averaged d' per penetration, the authors'-code variant. Per-site d', which is what the text and the claims file both describe, is about 15–20% lower. The outcome rests on the claims file's per-site reading. The paper's text and the deposited code disagree; the claims file reads the text correctly.
2. **[affects a conclusion]** `fig5b-*`, cells 40–41. The paper's statistics come out only under the authors' pipeline: stored averages, `sr > 3` instead of the Methods' 2, L2/3 extended to 350 µm, and missing layer cells filled with the column mean. Mean-filling shrinks variance and inflates F and the post-hoc tests. Under the paper's stated rules the post-hoc results fail. The notebook reports this correctly; it is the reason both claims are partial rather than reproduced.
3. **[affects a conclusion]** `fig3b-*` and `fig2e`, cell 8. The deposited trials are not the trials behind the stored averages (correlation median 0.93, minimum 0.68). So the paper's trial set, i.e. its motion and eye rejection, cannot be recovered. That is the likely reason the early-window tests become significant. The notebook does run the stored averages as a variant, but no variant can restore the paper's trials.
4. **[does not affect a conclusion]** `fg.snr` with `reading="early"` (O2 b), cells 24, 25 and 33. Only 2 penetrations keep any channel, so this reading cannot be interpreted. Its results (for example late t = 65.22) are printed next to the other readings without being flagged as degenerate.
5. **[does not affect a conclusion]** `boot_summary` and cell 33: the two-sided p is `2*min(mean(d<=0), mean(d>=0))`. Latencies fall on the 1.31 ms sample grid, so ties at 0 are counted in both tails and inflate p. In cell 33 this produces p = 1.000. For `latency-edge-equals-figure` under trial resampling the CI upper bound is exactly 0.0 (seeds +2000 and +4000), so p = 0.08–0.09 could fall below 0.05 if ties were excluded or split. The outcome stands on penetration resampling (CI upper bound above 0).
6. **[does not affect a conclusion]** Cell 47 (fig6d): the lower-edge measure follows a cluster that merges the early L5 sink with the L2/3 sink. Its slope is +1.32 or +0.26 µm/ms (upward), which contradicts the centroid. The criterion's metric cannot separate the two sinks, so "moves down" rests on the binned centroid.
7. **[does not affect a conclusion]** Cell 45 (fig6a): the onset metric puts the L5 sink at 47.0 ms against 45.7 ms for L2/3 and L4, which is likely the same cluster crossing the border. "A later L5 sink" is supported by the peak times and the mean map, not by onset.
8. **[does not affect a conclusion]** Cell 21 (fig2e): the early-window comparisons were run only as two-sample tests across trials, not under the paired-by-order reading (b).
9. **[does not affect a conclusion]** Cells 5–7 and 21: depth alignment. The Shiftby alignment gives the example channel 165.6 µm, while `channeldepth.mat` gives 134.4 µm, which matches the 135 µm in the Figure 2E legend. The notebook calls `channeldepth.mat` sign-flipped, based on the spread of sink depths (SD 208 vs 92 µm). The authors'-code variant reproduces the exact fig5b F using the Shiftby depths, which supports the notebook's choice. The channel is in L2/3 either way.
10. **[does not affect a conclusion]** Cell 9 and `fg.load_session`: the files start at −100 ms, so the baseline is 100 ms instead of the Methods' 200 ms. This is stated and cannot be avoided.
11. **[does not affect a conclusion]** Cell 29: the paper's latencies use 20 penetrations; the notebook uses 21 because the twentieth cannot be identified. This is stated.

I tested the helpers on synthetic inputs. `rm_anova` gives the same F, epsilon and Greenhouse-Geisser p as pingouin. `csd` has the right sign (sinks negative). `cluster_test` finds no significant points in null data and recovers a planted sink. `latency_fit` puts a planted cumulative-Gaussian onset within about 1 ms. Both d' functions and both `layer_of` boundary rules behave as described. Unit selection matches the paper's counts (85 and 59), as do the penetration counts (29, 21 with edge, 22 with hole). Every number traces back to the loaded files.

### C. What I could not check

- **RF data inside the FG files:** the blocking of rf-size-and-centering is unconfirmed until the variable names in an FG file are known. A `scipy.io.whosmat` listing of one FG file and one UnitData file would settle this.
- **Faithfulness of the authors'-code variants:** I did not fetch the MATLAB files. The exact fig5b F match suggests the port is faithful, but a printed excerpt of the relevant `MUA_LFP_analysis.m` lines (normalization, d' per layer, mean-fill) would confirm it.
- **Bootstrap ties (problem 5):** I could not check whether the trial-resampling result survives other tie handling. Printing `mean(d==0)`, `mean(d>0)` and `mean(d<0)` for each bootstrap would settle it.
- **fig6a sinks (problem 7):** I could not check whether the L5 sink is a separate significant cluster. A per-cluster table (label, depth range, time range, sum of t) for the background CSD would show this.
- **fig2e under reading (b):** the early comparisons under the paired-by-order design were not run; adding their p-values would close this.
- **Trial counts:** whether the deposited trials are pre- or post-rejection could be judged from per-condition trial counts set against the stored averages, for example by finding the trial subset that reproduces `stored['fig']`.
