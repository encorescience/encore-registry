**Verifier report: gardner-2022, round 1** (28 claims in the claims file; four executed notebooks plus `gardner.py`)

### A. Outcomes

| claim | outcome | reason |
|---|---|---|
| recording-link | reproduced | OF session times agree within 0 to 6 s (nb1 cell 10). Every figshare module cell has a best-matching dataset unit, and each module's majority cluster holds 66 to 95% of its cells. Some non-OF session times are off by more than 10 s (problem 8). |
| recordings-yield | not_reproduced | 4,056 units deposited (3,876 after selection) against 7,671 ± 767. Grid cells per session 123–650 against 140–544. 7 grid clusters against 6, because rat R has a grid_4. Largest module 215 against 189 ± 19 (nb1 cell 12). |
| ed2f-grid-scores-of-above-ww | not_reproduced | Q2 is not significant under any reading or variant (P = 0.11 to 0.15). S1 has no WW file. Main-reading means are 0.416 / 0.166 against 0.677 / 0.360 (nb1 cell 15). |
| ed4a-six-principal-components | partially_reproduced | With the persistence preprocessing, the largest drop is PC6→PC7 in 4 of 6 modules under both readings (Q1 and Q2 fail). With the visualization preprocessing it holds in 2 of 6 (nb1 cell 17). |
| fig1b-umap-torus | not_reproduced | By eye the R2 cloud is a filled blob with no hole. The extents along its three axes are nearly equal (2.37, 2.17, 2.11), and 2.8% of points lie near the centre against 4% for a filled disk (nb1 cell 19). The run used half the points and half the neighbours (deviation). |
| fig1e-barcodes-of | partially_reproduced | Reading (b) holds in 5 of 6 modules; Q2 has no H2 bar above threshold (1.40 against 1.82). Reading (a) holds in 0 of 6. The thresholds come from 1 shuffle for H2 and at most 5 for H1, not 1,000 (barcodes_awake cells 5 and 8). |
| fig1f-barcodes-ww | partially_reproduced | Reading (b) holds in all 5 testable modules. S1's WW is not in the archive (confirmed from the file list), so at most 5 of 6. Same weak thresholds (barcodes_awake cell 10). |
| fig2a-hexagonal-torus | partially_reproduced | R2 holds on day 1 (65.1°, 0.735 and 0.759 m) and on day 2 (58.8°, 0.666 and 0.685 m). Q2's angle is 0.7°, outside 50 to 70° (decoding cell 6). |
| ed5c-rhombus-consistent | blocked (other: not run) | No output. The archive and the notebook's existing parametrizations (decoding cell 4) allow it for every combination except S1 WW. |
| ed4f-single-toroidal-field | blocked (other: not run) | No output. The toroidal maps are already computed (`maps_and_centres`), so it is testable. |
| fig2c-information-torus-over-space | not_reproduced | Significant in 3 of 5 modules in OF (R1, R2, R3; Q1 P = 0.08, Q2 P = 0.16), where the paper expects all five testable modules. WW gives 3 of 5 (R2, R3, Q1; the paper also has Q2). S1 cannot be tested (decoding cell 16). |
| fig2d-deviance-torus-over-space | blocked (other: not run) | No output. The data are present; only S1 is untestable, since it has no WW parametrization. |
| fig2f-preserved-field-distance-of-ww | partially_reproduced | All 5 testable modules have P = 1/1001. Shuffled mean 136.8° is within 135.8 ± 1.7. Observed mean 38.1° is just outside 31.5 ± 6.3 (limit 37.8); Q2 alone is 84° (decoding cell 10). |
| fig2g-preserved-rate-map-correlation-of-ww | reproduced | r = 0.735, within 0.79 ± 0.07. Shuffled r = 0.011, within 0.01 ± 0.01. All 5 testable modules have P < 0.001. S1 untestable (decoding cell 10). |
| fig2fg-common-parametrization | not_reproduced | P < 0.001 everywhere, but no reading meets the means. (a) 23.2° and r 0.831; (b) 24.0° and 0.793; (c) 22.4° and 0.868; expected 16.0 ± 3.4° and 0.95 ± 0.02 (decoding cell 12). |
| fig3a-sleep-barcodes | not_reproduced | Reading (b) marks all 6 modules toroidal in both REM and SWS. S1 has H1 and H2 bars above threshold, and R1 is toroidal in SWS. This result rests on single-shuffle thresholds: S1's second H1 bar is only 1.05× (REM) and 1.19× (SWS) the threshold (barcodes_sleep cell 8). |
| fig3b-sleep-toroidal-tuning | blocked (other: not run) | No output. The sleep data and parametrizations are in hand. |
| fig3de-sleep-preservation | not_reproduced | P < 0.001 in all 9 module–state pairs. Separate parametrizations miss every mean: REM 52.3° and r 0.605, SWS 67.7° and r 0.464, against 31.5 / 29.8° and 0.80 / 0.83. The common-OF variant meets the distances and correlations, but its shuffled r (0.025) is outside 0.01 ± 0.01 (decoding cell 14). |
| fig4bd-three-cell-classes | not_reproduced | ToMATo finds only 2 density modes in all four readings (e.g. 576 and 285 cells), so there is no third class (nb1 cell 21). |
| fig4fg-class-spike-width | partially_reproduced | Only B and T exist. They differ in width (Dunn P = 5.5e-26) and latency (P = 0.028). There is no N class, and Q's 189 waveforms are unreadable (nb1 cells 27–28). |
| class-t-conjunctive | not_reproduced | Conjunctive cells in T: 84.9%, within 80 ± 8. Pure cells in T: 18.9%, outside 11 ± 1.1. Built on the 2-cluster classes (nb1 cell 23). |
| ed8b-sws-correlation-within-classes | partially_reproduced | With pure and conjunctive cells, within-class r exceeds between-class r in R1 and S1 under both binnings. With pure cells only, R1's medians are equal (0.035 vs 0.035) or lower (0.049 vs 0.050). Classes are B and T only (nb1 cell 25). |
| fig4c-bursty-torus-in-sws | blocked (other: not run) | No output. R1 SWS B cells exist (95 pure, 103 with conjunctive), so it is testable. |
| ed8d-class-preservation-of-sws | blocked (other: not run) | No output. Testable for B and T; the N class is absent upstream. |
| ed8e-bursty-most-toroidal | blocked (other: not run) | No output. Testable for B against T. |
| ed8fg-t-cells-head-direction-ring | blocked (other: not run) | No output. R1 and S1 T cells and the SWS spikes are present. The sleep files hold no head direction (per `mat_files.md`), so the match has to be made by applying the SWS parametrization to OF activity, where head direction exists. Partly testable. |
| ed4e-cells-needed | blocked (too_large, partly) | 1,000 subsamples × 14 sizes is about 100 h. The criterion allows fewer subsamples as a recorded deviation, so a reduced run was possible. |
| ed7-simulated-tori | blocked (other: not run) | Needs only rat R's trajectory, which is in the archive (though speed-filtered). Testable. |

### B. Problems

1. **[affects a conclusion]** `run_barcodes`, `report` (barcodes_awake and barcodes_sleep): the H2 threshold comes from one shuffle and the H1 threshold from at most five, against the paper's maximum over 1,000. This is recorded as a deviation, but it decides outcomes:
   - fig3a's S1 and R1-SWS "toroidal" calls have second-H1-bar ratios of only 1.05 to 1.42.
   - Reading (a) fails everywhere because 4 to 14 H1 bars clear the threshold.
   - Running about 50 to 100 dimension-1 shuffles (8 s each) plus more dimension-2 shuffles was affordable.
2. **[affects a conclusion]** Module cell sets (all notebooks, `cells` / `pure_ids`): the notebooks use the dataset's clusters rather than the paper's cells, which the link step had already matched.
   - The sets differ substantially: R2 has 196 pure cells against 149, R1 66 against 93, S1 57 against 73.
   - 10 of figshare's 66 Q2 cells are "nongrid" in the dataset, and 25 of R3's are in grid_4.
   - No variant uses the matched figshare cells. This could change Q2 (the failure in fig1e, fig2a and ed2f) and the fig1b shape.
3. **[affects a conclusion]** `align` (decoding cell 8): the 'Separate' alignment picks a torus automorphism and offset by best fit. That is the author's assumption, not the Methods' procedure (orientation from the box fits, then the 60° shear rule, then origin subtraction). For OF against WW, where both sessions have positions, the Methods' procedure could have been run. fig2f misses the expected distance by only 0.3°, and fig3de's means depend on this choice: the separate means fail while the common-OF variant meets them.
4. **[affects a conclusion]** Speed filter (all claims): the dataset keeps only samples and spikes above 5 cm/s; the paper uses 2.5 cm/s and, for autocorrelograms, no filter. This is unavoidable, but it is never tested as a cause:
   - About half of each cell's spikes are gone (nb1 cell 10).
   - Autocorrelograms are built from gapped spike trains, which may suppress a non-bursty class in fig4bd.
5. **[affects a conclusion]** fig1b (nb1 cell 19): the UMAP uses 2,500 neighbours on 10,000 points instead of 5,000 on 20,000, and 196 cells instead of 149. The "no hole" verdict is therefore not under the Methods' settings.
6. **[affects a conclusion]** Readings the criteria require but that were not run:
   - fig1e: rat R day 2 and the k = 1,000 variant.
   - fig3de: the R1 bursty-cell SWS variant.
   - 10 claims have no output at all (table A), although the data exist for all of them.
7. **[does not affect a conclusion]** `fit_cosine`: it uses `g = linspace(0, 1, nbin)` for bin centres that actually span 0.005 to 0.995, which inflates periods by about 1%. On synthetic stripes it returned 0.606 m for 0.6 m and 0.809 m for 0.8 m. R2's sides stay within tolerance after correction.
8. **[does not affect a conclusion]** recording-link (nb1 cell 10): the 10 s rule is checked by eye on OF sessions only. Other sessions differ by more:
   - Q WW starts 90 s apart (18977 vs 19067).
   - R day 1 WW ends at 19791 in the dataset against 20704 in figshare, and figshare's wagon_wheel_2 is absent.
   - R day 2's first sleep session starts 171 s apart (225 vs 396).
   - A "match" needs only one shared spike; R3 day 2's 5th percentile of shared spikes is 0.05.
9. **[does not affect a conclusion]** Sleep notebook cell 3: the comment says `Dsleep.params` equal the Methods' sleep criteria, but the values are never printed. The shortest epochs (at least 20 s) are only consistent with that.
10. **[does not affect a conclusion]** nb1 cell 28: `dunn` multiplies P by 3 although only 2 classes exist (conservative). Latency is the global maximum of the autocorrelogram, not the first peak (B cells range up to 196 ms). Some spike widths are implausible (0.026 ms).
11. **[does not affect a conclusion]** Helper checks on synthetic inputs behaved as expected: `grid_score` (≈1.4 on hexagonal maps, below 0 for stripes and noise), `torus_distance`, `mvl`, `temporal_acorr` (peak at 125 ms for an 8 Hz train), `toroidal_count`, and `fit_cosine` angles. `skaggs_info` gives 0.035 bits for uniform Poisson firing, a small positive bias that applies equally to torus and space.

### C. Not checked, and which outputs would have settled it

- **Thresholds at 1,000 shuffles.** I could not tell whether fig1e, fig1f and fig3a outcomes would hold. Needed: the per-dimension shuffle-maximum distribution over many shuffles, or at least the H1/H2 thresholds from 100 or more.
- **The paper's own cells.** Needed: barcodes, PCA, decoding and grid scores run on the figshare-matched units for each module, plus per-module counts of pure and conjunctive cells among those matches.
- **Every session in each file.** `load_session` keeps only the first `sessions.startTime` / `endTime`. Needed: a printout of every entry, and of `25953_4.mat`'s sessions, to confirm rat S's WW is truly absent.
- **Sleep classification parameters.** Needed: a printout of the `Dsleep.params` values.
- **fig4bd.** Needed: the full ToMATo diagram (the number of raw modes before merging), and a run with a symmetrized k-NN graph, to judge whether two clusters comes from the data or from the graph construction.
- **fig2f under the Methods' alignment.** Needed: OF against WW aligned by the box-fit procedure.
- **fig1b.** Needed: the UMAP at the Methods' settings, or at least more viewing angles and a numerical measure of the hole.
