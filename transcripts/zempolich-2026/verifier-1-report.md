# Verifier report, round 1: doi:10.64898/2026.08.02.742317 on DANDI:001259 v0.261013.2200

The claims file has 59 claims: 46 tested and 13 blocked in the notebooks. My outcomes are 25 reproduced, 10 partially reproduced, 11 not reproduced and 13 blocked.

`docs/` and the attempt record are not in the directory, so I worked from the task text and the claims file. There are three notebooks: B = `behavior.ipynb`, N = `neurons.ipynb`, P = `population.ipynb`. Numbers in brackets are cell indices.

## A. Outcomes

"(assumption)" means the outcome rests on choosing one open reading.

| Claim | Outcome | Reason |
|---|---|---|
| ed1b-training-improves | blocked (data_missing) | Every zone has its final width, and no file is a training session (B5, archive list). |
| ed1c-above-chance | reproduced | All three zones are above both chance measures, p ≤ 5.1e-7 (B13). |
| fig1g-peak-follows-zone | reproduced | Both directions shift with the zone under every reading, p ≤ 0.0031 (B15). |
| fig1h-improves-within-block | reproduced (assumption) | 0.441 against 0.399. p = 0.0021 for mouse × position and 0.0017 for positions, but 0.27 with mice as samples (B17). |
| fig1i-example-opposite-corrections | reproduced | 7 of 20 mice show the pattern; one is enough (B19). |
| fig1j-correction-after-errors | reproduced | Signs are correct and p ≤ 0.0011 for all errors and for the zone 2 range (B21). |
| ed2b-slower-entry-on-correct | reproduced | p ≤ 3.4e-6 under both speed measures (B23). |
| ed2d-entry-speed-falls-in-block | reproduced (assumption) | Mouse × position: p = 0.021 and 0.0026, then no difference. With mice as samples p = 0.10 to 0.26 (B25). |
| fig1l-tone-omission | blocked (data_missing) | 0 of 1166 blocks lack tones (B3). |
| ed3d-omission-after-correct | blocked (data_missing) | Same as fig1l. |
| fig2b-ac-silencing | **partially_reproduced** | With the archive's genotypes (n = 12), p = 0.0010 against before and 0.063 against after (B28, "without m67"; I recomputed it). The notebook's 13-mouse group gives 0.0014 and 0.045. See B1. |
| ed4d-ac-laser-control | reproduced | Correct nine controls: p = 0.80 and 0.75 (B29, "with m67"). |
| ed4ef-ac-silencing-after-correct | **reproduced** | Correct groups: VGAT(+) −0.109, p = 0.0011; controls +0.084, p = 0.031 (B31, "m67 moved"). The notebook's main grouping gives p = 0.06 for controls, which would be partial. |
| fig2j-within-trial-correction-rates | partially_reproduced | 53.9% and 51.8% fit at the 0.059 mm reversal only. The mean time is 83.5 ms against 63 to 77 ms (B39). |
| fig2k-double-peaks-after-undershoot | reproduced | p ≤ 1.5e-4 at all five reversal sizes (B41). |
| fig2f-exit-tone-responsive | partially_reproduced | 37.0%, outside 28.2 ± 2.82 but above 5% (N12). |
| fig2h-exit-tone-predicts-correction | reproduced (assumption) | Per-neuron shuffle: 6.8% against 0.8, 1.8 and 4.4%. The entry-tone gap has p = 0.1 under C(a). With the pooled shuffle, "before the tone" is higher (5.03 against 4.83%) (N14). |
| fig2i-decode-correction | reproduced | 0.589 against 0.428, p = 1.4e-12. The effect is circular: with neurons chosen on held-out trials it is 0.471 against 0.393, p = 0.21 (N16). |
| ed5b-correction-signal-at-exit-tone | reproduced (assumption) | The curve peaks at 15 to 65 ms, 8.45% against 1.01%. Only shuffle P(a) was run (N18). |
| fig2l-entry-tone-responsive | not_reproduced | 499 neurons against 414 ± 41.4 (N20). |
| fig2n-omission-responses | not_reproduced | Over all undershoots the share peaks at 365 or 185 ms, outside ±75 ms. Counts of 388, 201, 420 and 208 all miss 211.5 to 258.5 (N22). |
| fig2p-omission-predicts-within-trial-correction | reproduced | 12.1% against 5.7% uncorrected and 4.6% before; it holds under P(b) and both count windows. However, 12.6% favor *uncorrected* before movement, against the claim that earlier activity is unrelated (N26). |
| ed5c-within-trial-time-course | reproduced (assumption) | Within-trial, omission neurons: 6.30% against 3.89% and 3.98%. It fails for all neurons (3.95 against 4.26%) and for next-trial correction (N28). |
| ed5d-omission-predicts-next-trial | not_reproduced | Best case is 6.37 against 6.17%, p = 0.095. Under C(b) the order reverses for omission neurons (N30, N32). |
| ed5e-omission-neurons-not-motor | not_reproduced (assumption) | 25.3% of omission neurons increase in the 75 ms before trial start, against 5% by chance. The unpaired test on mean rates finds nothing (p = 0.32), but it is weak; signed-rank gives p = 3.8e-7 (N34). |
| fig2r-distinct-error-populations | partially_reproduced | Shares are 29.6% and 37.9%, or 12.3% and 30.3%: out of tolerance but below half. The first overlap equals chance (147 against 144) (N36). |
| fig3b-m2-silencing | reproduced | p = 0.003 and 0.0064, n = 4 (B33). The archive genotypes confirm this grouping. |
| ed6d-m2-laser-control | reproduced | p = 0.76 and 0.79, n = 4, so little power (B34). |
| ed6ef-m2-silencing-after-correct | reproduced | VGAT(+) p = 1.2e-4; controls p = 0.46 (B35). |
| ed7a-m2-activity-around-trial-start | reproduced | Fullest bin is −50 to 0 ms; 37.4% rise and 18.7% fall (N39). |
| ed7c-passive-tone-responses-gated | partially_reproduced | Gating is clear (11.35 against 0.79 Hz), but 272 neurons respond against 145 ± 14.5 (N41). |
| fig3e-m2-sustained-error-activity | not_reproduced | 697, 629 and 288 neurons against 158 ± 15.8 (N43). The first two counts are not valid evidence (B2). |
| fig3f-m2-decodes-error-type | reproduced | 0.653 against 0.496, p = 0.00041, 9 of 9 recordings; it also holds with rates (N45). |
| ed7d-licking-same-after-errors | reproduced (assumption) | p = 0.72 over recordings and 0.85 over bins, but 3e-17 over single trials (N47). |
| fig3h-m2-planning-by-zone | reproduced | Zones are ordered and all pairs differ. Variance is 42.7% or 44.7% on all trials, within 47 ± 4.7; on halves it is out (P7). |
| fig3l-m2-planning-graded | reproduced (assumption) | Z(a): R² = 0.935, variance 27.7%. Z(b): R² = 0.724, which fails (P9). |
| fig3o-m2-error-deflections-away | partially_reproduced | The order after feedback holds. The undershoot shift is not distinguishable from zero (+1.20 [−4.56, +6.76]; +2.70 [−1.55, +6.57]). By +125 ms the correct trials fall as much as overshoots (−9.21 against −9.09) (P18). |
| fig3p-m2-error-deflections-toward | partially_reproduced | The gap shrinks from +10.8 to −2.2 under Z(a), but the test still finds a difference, p = 2e-68 (P19). |
| ed8-errors-spare-execution-axes | not_reproduced | PC1 intervals are apart for 76 to 100% of the time after feedback ("away"), and reading (b) also finds differences (P24). |
| ed9-deflections-in-single-mice | not_reproduced | 0 of 8 recordings; at most 1 of 9 under any variant (P21). |
| ed10-execution-axes-single-mice | not_reproduced | No separation in 2 of 8 and 2 of 6 recordings (sigma 30), and 0 of 8 and 2 of 6 (sigma 6) (P25). |
| fig4e-a1-planning-graded | reproduced (assumption) | Z(a): R² = 0.962. Z(b) sits on the limit, 0.859 to 0.874 against 0.864 (P11). |
| fig4h-top-components-variance | partially_reproduced | M2 32.2% is within tolerance; A1 23.9% is below 25.1% (P13). |
| ed11-structure-in-single-mice | partially_reproduced (assumption) | Z(a): 8 of 9 and 22 of 25, just under 90%, p = 0.041 and 0.00058. Z(b) is at chance (P15). |
| ed12-a1-deflections-delayed | not_reproduced | The A1 gap exists before feedback. In the main reading undershoot never leaves its interval, and overshoot moves *up* at 190 ms (P27). |
| ed13-cca-shared-space | not_reproduced | R² is 0.72 to 0.84 under Z(a) and lower under Z(b), against a minimum of 0.864 (P29). |
| ed13c-planning-pc-in-shared-axes | not_reproduced | PC3's nearest dimensions are {1,4} in A1 and {3,4} or {2,4} in M2. PC4 does not fit either (P31). |
| fig4j-a1-m2-procrustes | partially_reproduced | Distance is 0.334 or 0.311 against 0.18 ± 0.018, but far below shuffled (0.98), p = 6.8e-8 (P33). |
| fig4n, ed14b, ed15g, ed15b | blocked (data_missing) | No archive file has both spikes and laser. |
| ed15h-equal-press-amplitudes | blocked (data_missing), partly testable | The M2 recordings are missing, but the eight 2024 AC-laser sessions hold the presses. In VGAT(+) mice zone 2 differs by +0.145 mm, p = 0.0016; zones 1 and 3 do not (B43). That would be partial. |
| ed15i-ac-and-m2-silencing-differ | reproduced | Correct groups: AC longer, p = 9.4e-6; M2 shorter, p = 0.014 (B37). |
| fig4r, ed16ac, ed16e, ed16hi, ed16jk | blocked (data_missing) | No non-skilled session is in this dandiset. My DANDI searches found no deposit from this lab. |

**Archive check for blocked claims.** The version has 188 assets, of which 63 are NWB files: 34 with ecephys and 29 with ogen, none with both. Only `ed15h` can be tested in part.

## B. Problems

1. **[affects a conclusion]** Genotypes are misread (`load_session`, `startswith("VGAT")`; B9, B10, B11).
   - The archive's genotype field reads "VGATChR2-EYFP (+)" or "(-)". m67, m79, m80 and m81 are "(-)".
   - That gives exactly the paper's 12/9 and 4/4 groups. The code discards the suffix.
   - B10 therefore wrongly says that at least four labels are wrong and that "nothing in the files says which".
   - The cross-experiment grouping by effect size is unnecessary, and it leaves m67 in the VGAT(+) group.
   - `fig2b` changes from reproduced to partial, and `ed4ef` from partial to reproduced. Every row called "labels of the files" is wrong.

2. **[affects a conclusion]** Windows of unequal length are compared by rank-sum on rates (`response`; `m2` in N38; N43).
   - Intervals of about 0.2 s or more are tested against a 100 ms baseline. Longer windows have fewer zeros, so the test fires without any rate change.
   - In my simulation of constant-rate Poisson neurons, about 69% (return-home interval) and 83% (from feedback) came out as "increased". The notebook reports 73.0% and 80.9%.
   - Counts (a) and (b) of `fig3e` are therefore uninformative. Equal-length windows are needed before calling the claim a failure with confidence.

3. **[affects a conclusion]** The same bias affects `ed5e` window (b) and the undershoot-apex reference (150 against 100 ms; N10, N34). The null rate is about 10 to 25%, not 5%, so 51.3% and 64.9% are inflated. My outcome uses window (a), which has equal lengths.

4. **[affects a conclusion]** Not every reading was run, although the notebooks say so. `ed5b` and `ed5c` list detail P as open, but `sliding_favor` runs only P(a). P(b) reverses the "before the tone" comparison in N14, so it could move the `ed5b` peak. `ed10` was run only under Z(a).

5. **[affects a conclusion]** Tests over 1000 resampling runs give p near 0 for trivial differences (P7, P18, P19, P24). Example: a gap of −2.22 [−9.02, +4.58] has p = 2e-68. This decides `fig3p` and reading (b) of `ed8`. The effect sizes shown beside them should lead.

6. **[does not affect a conclusion]** `fig2i` picks and decodes neurons on the same trials, as the paper does. The held-out variant shows no significant decoding, and this should accompany the outcome.

7. **[does not affect a conclusion]** N9 says firing follows the entry and exit tones after alignment. In M2 it often does not: entry z is −5.8 to +0.6 in six of nine recordings. The independent entry-artifact check is unclear (z < 3) in all nine M2 recordings.

8. **[does not affect a conclusion]** For m78_ses-240812 the final offset is 39 s from the coarse one (−867.87 against −906.83 s). The passive-tone evidence supports the final value (z 107.5 against 33.9 for the next best), but the notebook does not mention the jump.

9. **[does not affect a conclusion]** "Good" M2 units number 862 against the paper's 676, with median contamination up to 46% in one recording. The curation match is shown only for A1 (1342 against about 1344).

10. **[does not affect a conclusion]** The CCA grid search (`search`, P29) averages four dimensions with PCA fitted on all microzones. The Methods refit PCA per fold and use the dominant dimension. Only the variant is touched.

11. **[does not affect a conclusion]** `ed8` and `ed10` compare trials with different targets and movements, so separation on execution axes need not be caused by feedback. The notebook should say so.

**Claims file against the paper.** I found no misreading that changes an outcome. The expected values I checked match the text.

**Helper checks on synthetic data.** `apexes`, `procrustes_d` (symmetric, equal to SciPy), `canoncorr`, `pca` and `rank_columns` with equal windows behave correctly. `favor` is conservative with label shuffles (about 1.3% per side) and too liberal with pooled shuffles (5 to 6%). `decode` gives about 0.42 for both real and shuffled labels without signal, so shuffled labels, not 0.5, are the right reference. I found no train/test leakage in `planning`.

## C. What I could not check

- **Genotype string inside the NWB files.** I read it from the archive's asset metadata only. Printing the raw `general/subject/genotype` per mouse would settle it.
- **`fig3e` with a fair test.** Needed: counts with baseline and post-error windows of equal length, or a per-trial paired test.
- **`ed5b` and `ed5c` under P(b).** Needed: the same curves with the pooled shuffle.
- **M2 clock offsets.** Needed: per-recording artifact profiles for the passive and entry tones, and offsets from early and late passive tones to exclude drift.
- **`ed4ef` and `ed15i` with the correct 12/9 groups in full.** The notebook prints the m67 variant only for the same-block reading and for all control blocks. The other readings are needed.
- **Whether the 2024 AC-laser sessions are the paper's missing M2 recording sessions.** Their passive-listening epoch suggests it, but no output links them.
- **Non-skilled recordings outside DANDI.** I searched only DANDI.
