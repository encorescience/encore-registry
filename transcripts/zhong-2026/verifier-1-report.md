**Verification report, round 1: Zhong, Katkov & Tsodyks 2026 on DANDI:000207 0.220216.0323**

I counted 13 claims in `zhong-2026.yaml`: 1 link claim and 12 paper claims. No attempt record was in my materials, so the counts below come from the claims file only.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| link-zheng-table-s2 | reproduced | Cell 11 matches all 19 table subjects on CBID, age and sex. No file holds more units than the table's all-cells count. |
| methods-subjects-included | partially_reproduced | Under reading (a), cell 17 excludes exactly the four subjects TWH103, TWH109, TWH111 and TWH125, and keeps P64CS and TWH120. But cell 3 finds 19 subjects with encoding data, while the claim expects 18 with tolerance 0. "18 kept, 14 included" only holds after the notebook drops TWH138 because its spikes are on a different clock, which is the notebook's own exclusion. Under the re-selection readings (b), only 5 to 9 subjects are kept. |
| fig3a-dip-after-boundary | blocked (metadata_insufficient) | The archive gives no unit labels and [41] names no units, so reading (1a) cannot be run. Reading (1b) gives 8 to 10 boundary plus event cells, against 76 in [41]. Its shuffle chance rate is 0.02% and 0.25%, against 2.11% and 2.26% in [41] (cell 15), so it is not [41]'s selection. Its results (cell 19: 5 of 128 readings reproduced, the rest mostly partial, lags 75 to 490 ms) also rest on spike arrays that the notebook found unsorted (problem 1). |
| fig3b-individual-subjects | blocked (metadata_insufficient) | Same selection problem as fig3a. Under every (1b) reading, P64CS is excluded, so the named-exception test cannot be run (cell 26, `P64CS_ramp=None`). The rank-matched variant is the author's own and not a reading. Even there, P64CS has a ramp and TWH120 has a dip, the opposite of the paper. |
| fig3c-onset-control | blocked (metadata_insufficient) | The onset selection has the same problem, and onset counts barely track [41] (per-subject r = 0.15 to 0.17, cell 13). Across readings, the non-onset trace passes in 0 to 6 of 8 readings (cell 28). The test is also degenerate here (problem 5). |
| fig1d-basic-capacity-four | blocked (other) | Simulation, with no recorded data. Table I and the model equations are lost and no code is published. |
| fig1d-chunking-retrieves-six | blocked (other) | Same as above. |
| eq1-new-magic-number | blocked (other) | A derivation, which the claims file puts outside the dataset. I enumerated the claims-file constraint by hand for C = 4: K=1 gives 4, K=2 gives 6, K=3 with c=(2,2,2) gives 8, and K=4 is infeasible. So M*=8 holds arithmetically, but nothing is tested on data. |
| fig2b-hierarchical-retrieval | blocked (other) | Simulation, same gaps as fig1d. |
| figs2-delayed-hebbian-binding | blocked (other) | Simulation. Eq. (15) and Table I are lost. |
| fig4a-universal-slope | blocked (data_missing) | Published recall tables, not in any archive. |
| fig4b-plateau-near-eight | blocked (data_missing) | Same. |
| fig4b-three-languages | blocked (data_missing) | Same. The Hindi source also has no DOI. |

**Chance level.** Zhong et al. state none. [41] gives 2.11% (boundary) and 2.26% (event). The notebook's re-selection gives 0.02% and 0.25% by chance (20 shuffles), and 0.18% and 1.28% observed, against 7.24% and 6.20% in [41]. The selection is about 10 times stricter than [41]'s, or it is broken.

**Archive check on the blocked Fig. 3 claims.** The API lists 19 assets of 1.4 to 5.2 MB, one per subject, matching cell 1. The linked example code (rutishauserlab/cogboundary-zheng@60f7ece) reads only `spike_times`, electrodes and the encoding table, and classifies no cells. That is consistent with cell 2's report that the units table has no classification column. I did not open the files, so I confirm that column list only indirectly. The subject-exclusion part could be tested from Table S2, and was.

### B. Problems

1. **[affects a conclusion]** Cell 3 prints `spike times sorted within every unit: False`, and the notebook carries on. `window_counts`, `unit_rates`, `clock_population_t` and `clock_decoding` all use `np.searchsorted`, which assumes sorted input. On synthetic data, moving one block of spikes out of order changed 93 of 203 window counts and 47% of binned rates; a single swapped pair changed nothing. The MATLAB example code uses boolean masks, so it is unaffected. The notebook never reports which units are unsorted or how badly. If only TWH138 is affected (spikes near -7e12), this is harmless; otherwise every selection, clock check and trace is suspect. The fix is one `np.sort` in `load_session`.
2. **[affects a conclusion]** Cell 7 shows no population response at clip onset in 11 of 18 sessions. Several of these have 5 to 7 onset cells in [41]'s table (TWH101, TWH110, TWH116, P64CS, TWH113), and TWH101, TWH110 and TWH113 do respond at recognition onsets. This points to an encoding-clock or spike-order problem (see 1) in those sessions. The notebook reports a "clock shown" subset but still uses all sessions as "included", and searched offsets of only ±12 s.
3. **[affects a conclusion]** Reading (1b) fails the chance-level comparison with [41] (cell 15), so it does not reproduce [41]'s selection. The notebook rightly declines to base fig3a/b/c outcomes on it. Its own summary still shows partial verdicts under (1b), which should not be read as evidence either way.
4. **[does not affect a conclusion]** The NB-reference control (cell 22) is uninformative. The NB "peak" falls at about 1.0 s, so the ramp window from the dip to 1 s is empty, the slope is NaN and the ramp is set to False mechanically. The dip test also passes in 32 of 32 NB readings, so the claims-file dip measure has no specificity. In cell 19, many dips sit at the edge of the 500 ms search window (lag about 490 ms), which suggests no local minimum.
5. **[does not affect a conclusion]** Cell 28 / fig3c criterion: onset peaks fall at 635 to 1995 ms, mostly about 850 ms. The ramp window therefore runs from a dip at or after the peak to 1 s, often under 150 ms or empty, which produces slopes of 50 to 70 or NaN. As applied to these data, the claims-file measure is degenerate. A peak at about 850 ms after `start_time` is also unexpectedly late for onset cells, and was not examined.
6. **[does not affect a conclusion]** `ZHENG_S2`: the all-cells column sums to 943 against the 985 in the table header (cell 11). Either the transcription or the header is off. The link criterion still passes by a wide margin (largest units/all_cells ratio about 0.65).
7. **[does not affect a conclusion]** Cell 19 adds an "all cuts" vs "first cut" trial reading that the claims file does not name. Both fall within the claims file's "cuts of clips with a cut" and are stated, so this is reasonable.
8. **[does not affect a conclusion]** The rank-matched variant (cells 24 and 26) is the author's own ranking and is labelled as such. It is not used for any outcome.
9. **Claims-file issue (report only).** methods-subjects-included expects 18 subjects in the dataset's encoding sessions. The claims file's own link claim, and the archive, have 19. The paper's "eighteen in [41]" fits only if one subject (probably TWH138, whose clock is broken) was already dropped, which the paper does not say.

### C. What I could not check

- **How unsorted the spike times are.** An output listing, per session, the number of units with `np.diff(x) < 0` and the number of out-of-order spikes, or a rerun after sorting, would settle problem 1.
- **Whether `start_time` is clip onset or an earlier event** (the onset peak at about 850 ms). An output of `start_time` against `fixcross_time`, and the onset-aligned PSTH of the 7 clock-shown sessions, would show it.
- **Whether the 11 sessions without a clear clock have an offset beyond ±12 s.** A wider offset scan, or a check on recognition-table alignment, would show it.
- **The units-table column list and the transcription of Table S2**, because I did not open the NWB files or [41]'s supplement. Printing `nwb.units.colnames` per file, and a scan of the table, would let me confirm both.
- **The plotted figure in cell 20**, which I saw only through its printed ranges.
