**Verifier report, round 1: Fiorilli et al. 2024 (bhae002) on EBRAINS AM91-2D v1**

The claims file has 36 claims. The notebook tests 16; 10 are blocked as `methods_underspecified`, 1 as `metadata_insufficient` and 9 as `too_large`. I fetched only the archive's file list and its small documentation files (data descriptor PDF, `code/Io.py`, `load_data.ipynb`, `sessions_df.csv`), and ran the helper functions on synthetic inputs.

### A. Outcomes

| claim | my outcome | reason |
|---|---|---|
| unit-counts | not_reproduced | The archive holds 25 sessions (`sessions_df.csv`, 25 pickles); the claim needs 27 with tolerance 0. Single units under area labels A are 88/129/302/124, with only S1BF in tolerance. Under labels B they are 88/243/188/124, with HPC and V2L out (cell 12). |
| fig1d-above-chance | reproduced | Against 0.5: V/T/VT give T(24) = 14.03/15.29/26.07, p×4 < 1e-11; catch gives T(20) = 0.61, p = 1 (cell 14). This is close to the paper's 14.80/16.33/26.93/0.34. |
| fig1d-multisensory-better | reproduced | ANOVA F = 28.63 (paper 31.37). Tukey VT vs V p = 0.0008 and VT vs T p = 0.0043 with catch included; p < 0.001 without it (cell 16). |
| fig1e-multisensory-regardless-of-touches | reproduced | The VT fit lies above the T fit at every touch count from 0 to 21: by 0.09 to 0.19 with trials pooled, 0.11 to 0.18 per session (cell 18). |
| fig2d-per-no-sampling-preference | not_reproduced | PER is 8.9% (axis a) or 13.9% (axis b), against 6.7 ± 0.67. It is also significantly above the notebook's chance under every reading (Z 3.5 to 5.0) (cell 20). The paper's implied sampling chance is about 0.12; the notebook's is 0.025 (a) or 0.040 (b), because the data's median sampling epoch is only 0.32 s. |
| fig2c-sensory-choice-phase | partially_reproduced | S1BF and V2L are above chance under every reading (Z 6.1 to 9.2). No reading puts both in tolerance: on axis a, S1BF is 0.420 (in) but V2L is 0.457 (out); with labels B, V2L is 0.350 against a lower bound of 0.351 (cell 22). |
| fig2e-per-post-npr-preference | not_reproduced | PER is above chance, but S1BF is too, and with a higher fraction (23.9% and 25.0%, corrected p 0.0007 and 0.014). PER is 19.2% or 23.2%, outside 28.1 or 29.4 ± 10% (cell 24). The PER-specific contrast, which is the claim, fails. The notebook calls this partial. |
| fig3d-light-onset-v2l-hpc | partially_reproduced | V2L and HPC are significant for both contrasts only under the convolved-rate reading (HPC p×4 0.017 and 0.0008). With spike counts, HPC p×4 = 0.092. V2L VT>T is 15.5 to 17.8%, against 34.0 or 31.0. HPC VT>T is 16.9%, against 13.7 ± 1.37 (cell 27). |
| fig3d-light-onset-absent-s1bf-per | not_reproduced | PER V>T is 14.2 to 18.1% with Z 4.1 to 5.4, significant under every reading, both area variants and every seed (cells 27 and 29). |
| fig3e-v2l-touch-suppresses-light | partially_reproduced | The significance pattern holds: V2L suppression significant, the other three not. Percentages are far off: V2L suppressed 33.3% or 40.5% (expected 10.9), HPC enhanced 0% (expected 10.5) (cell 31). |
| fig4c-touch-s1bf-hpc | partially_reproduced | S1BF and HPC are significant, but at 46.6 to 48.9% and 37 to 44%, against 18 to 19% and 28 to 30% (cell 33). |
| fig4c-touch-absent-v2l-per | not_reproduced | V2L is 21.8 to 45% and PER 25 to 46%, all with p×8 ≈ 0, under both windows and both area variants (cells 33 and 35). |
| fig4e-touch-onset-s1bf-only | partially_reproduced | At the claim's seed, S1BF is significant and the other areas are not. All four percentages are out of tolerance (36.4/10.1/7.6/5.6). V2L becomes significant at 3 of 5 seeds (p 0.02, 0.02, 0.007) (cell 37). |
| hpc-subfields-pooled | reproduced | No pair has corrected p < 0.05 (cell 39). Only rat-16 is tested (108 cells), and only one reading of each measure. |
| fig8b-per-no-choice-at-turn | not_reproduced | PER exceeds 5% at 93 to 99 of 100 steps, and 57 to 60% of PER cells are significant at some step against p0 ≈ 38% (Z ≥ 6.6). This holds across all seeds and all rats (cell 41). |
| fig9a-licking-defines-iop | partially_reproduced | Licking starts alike (median first lick 0.305 s rewarded vs 0.314 s unrewarded). But lick rates already differ inside the initial outcome period (IOP) under all four combinations, from 0.075 to 0.275 s (cell 51), which fails the criterion. |
| fig5f-v2l-visual-object-cells, fig5f-no-object-cells-other-areas, fig8d-choice-peaks-after-npr-in-per, per-choice-cells-around-npr, fig10d-per-outcome-earliest, fig10f-per-outcome-in-iop, fig10g-per-omission-majority, fig10h-per-choice-and-outcome-in-iop | blocked (methods_underspecified) | With shuffled labels, the share of units the GLM test flags is 40 to 60% with rates in Hz and about 0 to 1% with rates ×0.1 (cell 45). The paper's Z values imply 0.05. My synthetic test confirms this: under the null, the Wald test flags 29% at each time point in Hz and 0% for counts. Every reading run fails the criteria. The block is provisional, because the reading the Methods text supports was not run (problem 1). |
| v2l-object-auroc-control | blocked (methods_underspecified) | It depends on the fig5f cell selection. |
| v2l-object-a-preference | blocked (metadata_insufficient) | Agreed. Objects are coded −2, −1, 1, 2. Code −1 is correct on the left in every session, although the paper counterbalances objects over rats, so the code marks the rewarded side rather than object A or B. The data descriptor names no objects. |
| fig6a-v2l-population-visual-object, fig6b-s1bf-population-tactile-object, fig6c-per-hpc-no-object-decoding, fig6f-hpc-amodal-object-after-npr, fig6e-modality-decoding, fig6e-choice-decoding-all-areas, fig7b-hpc-crossmodal-object, fig7c-no-crossmodal-object-other-areas, per-no-object-multisensory, fig8c-per-choice-decoding-after-npr | blocked (too_large) | The data needed is in the archive (spikes and trial events for all 25 sessions). The full protocol is costly, but a reduced run was feasible (problem 7). |

Totals: 4 reproduced, 6 partially reproduced, 6 not reproduced, 20 blocked.

### B. Problems

1. **[affects a conclusion]** `vita.glm_perm_pvalues` is never called (cells 45 and 49). It implements the Methods' own description: "Z-statistics by comparing the explained variance against a model fit in which the tested predictor had no relation to the firing rates", with permuted labels (500 permutations). Because it is permutation-based, its chance level is set by construction, which is the property whose absence was the reason for blocking. Ten GLM-dependent claims were blocked without trying it. Separately, the shuffled-fraction chance level (the claim's second reading of the chance level) is tabulated but never turned into a test. That omission does not change anything, since the percentages fail anyway.
2. **[affects a conclusion]** `vita.light_count` and `light_conv` align every trial type on `sample_start`. The Fig. 3 legend says "Multisensory trials are aligned to the light onset", and the files carry a separate `visual_start` event. The notebook never compares `visual_start` with `sample_start`, so the window for the VT>T and VT-vs-V contrasts (fig3d, fig3e) may be misplaced.
3. **[affects a conclusion]** The area assignment (`vita.unit_area`, variant B in `prepare`) is not checked against the archive's data descriptor:
   - The descriptor's tetrode table gives rat-26 2 PER and 12 V2L tetrodes, yet the files assign it 96 PER units and 58 V2L units.
   - It gives rat-14 4 PER and 8 dorsal-HPC tetrodes, against 92 PER and 40 HPC units in the files.
   - The 48 rat-16 units left out include hippocampal labels (CA1 Ventral, HC_DV). Rat-16's HPC count of 180 plus about 48 would match Table S1's rat-2 figure of 229.
   - Cell 6 lists only `tetrode_area`, `area` and `tetrode`. It does not list all unit annotation keys (`Io.py` names `location_notes`), and it never prints the block's `unit_criteria`, which was loaded.

   Every per-area result depends on these labels.
4. **[affects a conclusion]** Noise trials are kept. The archive's `Io.py` excludes trials with more than 0.1 s of noise between sample start and poke, or with sample-to-poke over 5 s. The notebook loads `noise_epochs` but never uses them, and it warps trials with sampling epochs up to 75 s (cell 20). fig2c misses tolerance by 0.001 (V2L 0.350 against 0.351), so a different trial set could change its outcome.
5. **[does not affect a conclusion]** In cell 51 (fig9a), the first lick is the first lick after the poke anywhere in the session, so it is not bounded to the trial. Per-session 95th percentiles reach 1284 s. The markdown says each session's own IOP is used, but the code uses the median across sessions. The early significant bins lie inside the IOP under any of these readings.
6. **[does not affect a conclusion]** fig4e (cell 37) depends on the seed: V2L is significant at 3 of 5 seeds with the paper's 100 permutations. Also, 16 of the 32 significant S1BF units *decrease* after touch onset, which is unexplained. The alignment of video frame times with spike times was never checked.
7. **[affects a conclusion]** The `too_large` estimate in cell 66 assumes the full protocol: 100 repetitions × 100 shuffles × every 10 ms step, one fit at a time. A reduced run would cost roughly 1/100 of that and could have given a qualitative test of fig6a/6b/6c, per-no-object-multisensory and fig8c. Examples: 10 repetitions, 50 ms steps, or the 4-split trees of fig6f.
8. **[does not affect a conclusion]** `alpha_kernel` centres the kernel on its median, so the rate peaks about 50 ms *before* a spike (synthetic test: a spike at 1.00 s peaks at 0.95 s). This moves fig2 peak times across the 0.32 s sampling boundary at the margin. It is stated as elephant's default.
9. **[does not affect a conclusion]** hpc-subfields-pooled uses only rat-16 (108 of 179 cells), and only the count reading for light and window a for touch. That is weak power for a claim of absence.

Checks that passed:
- `ztest_prop` gives Z = 3.286 for 18 of 23 against 0.5.
- `bh` matches statsmodels' Benjamini–Hochberg.
- `auroc` and `auroc_perm` match sklearn and centre on 0.5.
- `rates_aligned` recovers a 20 Hz rate.
- The IRLS GLM matches statsmodels (cell 43).

### C. What I could not check, and the output that would settle it

- **GLM reading:** V2L, S1BF, PER and HPC proportions, real and shuffled, under `glm_perm_pvalues` (cell 45).
- **Light-onset alignment:** the distribution of `visual_start − sample_start` by trial type, and fig3d/3e rerun with VT trials aligned on `visual_start`.
- **Area labels:** all unit annotation keys and values (including `location_notes`), the block's `unit_criteria`, and a units-by-tetrode-by-area table compared with the descriptor's tetrode counts. Also the labels of rat-16's 48 left-out units.
- **Noise trials:** the count of trials flagged under `Io.py`'s rule, and the fig2 and fig3 tables with those trials excluded.
- **Per-rat breakdowns:** fig3d, fig4c and fig4e per rat, especially PER in rat-14 and rat-26, whose labels are unambiguous.
- **Decoding:** a reduced decoding run, at least V2L and S1BF for V and T trials, with a shuffled 95th percentile.
- **IOP:** fig9a's first-lick latency restricted to the trial (before the next trial start), with the per-session IOP applied as the markdown states.
