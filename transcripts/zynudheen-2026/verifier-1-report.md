**A. Outcomes** (15 claims in the claims file; the notebook tests all 15 and treats none as blocked)

| Claim | Outcome | Reason |
|---|---|---|
| methods-units-bees | reproduced | Cell 16: there are 140 units flagged `included_in_analysis` in the 43 Table S2 bees. Over all 45 bees it is 146 units, also within 140 ± 14 and 43 ± 4.3. |
| supp-table-s2-depth | reproduced | Cell 18: the file depths equal Table S2 for all 43 bees (largest difference 0.0); minimum 108.3 µm, maximum 226.1 µm. I checked the notebook's hard-coded Table S2 against the supplement text and found no mismatch. |
| fig3c-response-categories | not_reproduced | Cell 20: at most 1 of the 5 quantities is within tolerance under any reading. Under the main reading (authors' kernel, R(b)): light 17.1%, odour 26.4%, bimodal 31 units (22.1%; paper 11%, or 18 units), non-responsive 27.1%, compound-only 10 units (paper 7). |
| methods-compound-responders | partially_reproduced | Cell 23: authors' kernel, R(b), "either" reading gives 28/3/17/31, so 2 of 4 counts are within tolerance, which meets the partial criterion. The "own element" selection used by every later claim gives 27/4/16/28, 0 of 4. |
| fig4a-bimodal-enhancement-suppression | reproduced | Cell 27, main reading: 54 contrasts, 33 below −0.05, 11 above +0.05, 18.5% in the band (< 24%). This holds under nearly every R(b) reading, but on 27 bimodal units rather than 15. |
| fig4b-bimodal-latency | reproduced (fragile) | Cell 29: authors' kernel, R(b), rows (c) gives Friedman p = 0.0009, light vs compound p = 0.44, odour slower than light (p = 0.0007) and than compound (p = 0.038). 50 ms (c) and 100 ms R(b) (a) also pass. The primary rows (a) at the authors' kernel fail (p = 0.07). Only 3 of 30 reading combinations pass, and the passing p sits just under 0.001. |
| fig5a-unimodal-contrast-counts | partially_reproduced | Cell 31, authors' kernel, R(b), A(b), pairs (a): band 18 and above 26 are within tolerance; below 20 (paper 29) and minimum −0.615 (paper −0.79) are not. No reading gets all three counts. Suppression does not outnumber enhancement, unlike the paper. |
| fig5a-unimodal-both-directions | reproduced | Cell 33: under every R(b) reading, both the light and the odour groups have contrasts above +0.05 and below −0.05 (main reading: light 8 up/7 down, odour 18 up/13 down). |
| fig5b-unimodal-light-latency | reproduced | Cell 35: on unit-and-set rows, Friedman p ≥ 0.05 for every kernel under R(b) (authors' kernel p = 0.157, n = 20, median difference +1.5 ms). Variant rows (c) give p = 0.02. |
| fig5c-unimodal-odour-latency | reproduced (rests on the kernel assumption) | Cell 35, authors' kernel and stored rates, rows (a): p = 0.12 / 0.22. The kernel readings disagree: 50 ms R(b) gives p = 0.027 and 100 ms R(a) gives p = 0.016. The compound is 3–13 ms faster than the odour in every one of the 30 rows. |
| fig5bc-light-faster | reproduced | Cell 37: median light latency is below median odour latency under all 10 readings (main: 0.031 vs 0.174 s; Mann-Whitney p < 0.001). |
| fig3a-phasic-responses | not_reproduced | Cell 39: the phasic share is > 0.5 everywhere. Under the authors' kernel, the tonic share for odour-containing pairs is never higher than for light pairs (0.021 vs 0.031 at 0.25; 0 vs 0 at 0.5 and 0.75). Only the 100 ms kernel passes, by 0.027 vs 0.020. |
| figs2-kc-basal-ring-compound | reproduced | Cell 41: PNs are phasic-tonic and KC_br responds only to the compound, for all 5 seeds under both readings of Eq. 4. Under Eq. 4 as printed, KC_col is not high-pass (late/peak 0.03–0.17); the criterion does not test this part. |
| fig7-a3d-model | reproduced | Cell 43: contrasts of both signs for every type, seed and reading. Cell 44: the contrast rises with w_c/w_n (Spearman ρ 0.61–0.73). The equations and Table S1 weights in `simulate` match the paper. |
| fig8-a3v-model | reproduced | Cell 46: both signs for every type and seed. On the shape reading, the peak-time shift is larger than in fig7 for bimodal (0.085 vs 0.060 s) and odour MBONs, but not for light MBONs (0.008 vs 0.058 s). |

**B. Problems**

1. **[affects a conclusion]** `response_measures` / cell 20: the claims file names a variant of the threshold, sigma computed from single trials. It was never run. It would raise the threshold well above the trial-averaged sigma and could change fig3c, methods-compound-responders and fig5a.
2. **[affects a conclusion]** Cell 9: the reading R(b) lets many responses through by chance. With onsets shifted 0.5 s earlier, 80 of 978 unit–stimulus pairs (8%) still "respond". Over 6 stimuli that is roughly a 40% chance per unit of at least one false response. This plausibly inflates the bimodal group (31 vs 15–18). The notebook prints the control but never takes it into account when interpreting the categories.
3. **[affects a conclusion]** `selection` (cell 25) uses own=True, which matches none of the paper's four group sizes (27 bimodal vs 15, 28 odour vs 39). So fig4a, fig4b, fig5a and fig5b/c are tested on populations that differ from the paper's, and the "reproduced" outcomes for fig4a and fig4b are weaker than they look.
4. **[affects a conclusion]** Cell 29, fig4b: it passes only under readings other than the primary rows (a) at the adopted kernel (3 of 30 combinations), and the Friedman p is 0.0009 against a cutoff of 0.001.
5. **[affects a conclusion]** Cell 35, fig5c: the claims file says the kernel outcome is "the one they all give". Here the kernels disagree, and the notebook settles it by adopting the authors' kernel. That is reasonable, since the helper matches the stored rates at r = 0.9999 (cell 7), but the outcome depends on it.
6. **[does not affect a conclusion]** `KERNEL_SIGMAS`: the claims file's reading K ("the width by the method of Nawrot et al. 1999") was replaced by the 20·√2 ms width that the file metadata describes. That is a well-founded substitution, but it is not the claims-file reading.
7. **[does not affect a conclusion]** `alpha_kernel`: the kernel is truncated at 7τ, so its actual SD is 26.3 ms, not 28.3 ms (tested). The fixed 20/50/100 ms kernels are about 7% narrower than labelled for the same reason.
8. **[does not affect a conclusion]** `trial_rates`: the 33 ms median shift moves rates earlier. A spike at 100 ms produces rate from 68 ms. This biases latencies early (the mean latencies reported for fig4b are about 30 ms too early in absolute terms) and leaks post-onset spikes into the sigma window. Within-unit comparisons are unaffected, and the stored rates show the same shift.
9. **[does not affect a conclusion]** `aucs` with A(b): where an element never crosses threshold, the 0–0.4 s window is used instead. This is stated, and A(a) gives the same verdicts.
10. **[does not affect a conclusion]** Cell 39: at the 0.5 threshold nearly 100% of pairs are phasic, so the tonic comparison is 0 vs 0 and cannot discriminate. The measure is the claims file's, not the notebook's.
11. **[does not affect a conclusion]** Unit–stimulus pairs with sigma = 0 (35 of them) count any positive rate as a response. Cell 21 shows the categories barely change when these are excluded.

The Friedman test with tie correction matches `scipy.friedmanchisquare` on synthetic data with and without ties. The Tukey-Kramer-on-ranks function follows MATLAB `multcompare` on `friedman` output. `contrast`, `categorise` and `band_counts` behave correctly. The paper states no chance level.

**C. What I could not check**

- **The kernel's source.** The `trial_firing_rates` description that the kernel choice relies on (`kernel_make_L('ALP', 20*sqrt(2) ms)`) is never printed. Printing that string would confirm it.
- **The single-trial sigma variant.** A cell 20 table computed with single-trial sigma would settle problem 1.
- **Which units are bimodal and why.** A per-unit list of bimodal units, showing which stimuli crossed threshold and by how much, would show whether near-threshold false positives explain the excess of 31 over 15–18.
- **The model's offset behaviour.** The KC_br trace after compound offset (t > 3 s) is not shown. The product of two negative derivatives should drive an offset response there, which bears on whether KC_br responds "only during the compound".
- **Figure values.** No figure values were available, so per-unit contrasts and latencies could not be compared with Figures 4 and 5.
