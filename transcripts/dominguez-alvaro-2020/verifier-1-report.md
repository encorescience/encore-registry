# Verifier report, round 1: doi:10.1093/cercor/bhaa233 on EBRAINS 3GMJ-FEZ v1

The claims file has 32 claims, and the notebook has a section for each. My outcomes are 29 reproduced, 2 partially reproduced (`spatial-random`, `spine-head-multiplicity`), 1 not reproduced (`ss-shape-size-not-significant`) and 0 blocked.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| synapse-counts | reproduced | Cell 17: 2310/1690 and 2580/1876 synapses. CF volumes are within 10% both as deposited (4112, 4192) and divided by 0.90 (4569, 4658). |
| density-values | reproduced | Cell 19: 0.37–0.41 (II) and 0.40–0.45 (III), within tolerance under all four readings. |
| density-layers-similar | reproduced | Cell 21: MW P = 0.114 under both case-density readings. With n = 4 per layer this is weak evidence of absence (III/II ratio 1.09). |
| as-ss-proportion | reproduced | Cell 23: SS 8.0% and 6.9% (case means), 8.1% and 6.9% (pooled). All within tolerance. |
| as-ss-ratio-layers-similar | reproduced | Cell 25: chi2 = 1.95, P = 0.163. |
| spatial-random | partially_reproduced | Cells 30–31, rule (b): F, G and K all fit in 13–17 of 24 stacks for the counting-frame readings, 10–12 for the imaged volume and 1 for the enclosing box. No reading reaches 22. The outcome depends on the reading (B1). |
| as-area-larger-than-ss-layer2 | reproduced | Cell 35: 110,659 and 66,175 nm2. MW P = 0.0286, KS P = 1.8e-11. |
| as-larger-than-ss-layer3 | reproduced | Cell 37: all four means are within tolerance. MW P = 0.0286 twice, KS P = 7.3e-16 and 4.6e-7. |
| perimeter-layer2-values | reproduced | Cell 39: 1624 and 1398 nm. |
| as-larger-in-layer3 | reproduced | Cell 41: area MW P = 0.0286, KS P = 4.4e-5 (area) and 1.4e-5 (perimeter), larger in III. The perimeter MW (P = 0.057) is not part of the claim. |
| ss-size-layers-similar | reproduced | Cell 43: MW P = 0.89 and 1.00, means within about 2%. |
| shape-proportions-layer2 | reproduced | Cell 47: all eight values within tolerance. |
| shape-proportions-layer3 | reproduced | Cell 49: all eight within tolerance. SS perforated and horseshoe tie at 21 each (paper 20 and 22), so their printed order is not recovered. The criterion does not need it once all eight are within. |
| horseshoe-more-ss-layer2 | reproduced | Cell 52: 28.8% and 7.2%. P ≤ 1.9e-9 for both tables. |
| horseshoe-more-ss-layer3 | reproduced | Cell 54: 26.6% and 6.0%. P ≤ 5.2e-11 for both tables. Case AB3 supplies 13 of the 21 SS. |
| as-shape-layers-differ | reproduced | Cell 56: macular 83.0% to 75.9%, perforated 12.9% to 19.9%. P ≤ 1.4e-6 in every table, same direction in all four cases. |
| macular-as-smaller | reproduced | Cell 60: all four ANOVAs P ≤ 3.2e-4 under both units. Macular is smallest, and every Tukey P ≤ 0.023. |
| ss-shape-size-not-significant | not_reproduced | Cell 62: on synapses, all four ANOVAs are significant (P ≤ 2.1e-5). On case means, with the single fragmented SS kept as the criterion says, layer II area has P = 0.042. The tendency itself holds. See B2. |
| as-size-by-shape-layers-similar | reproduced | Cell 64: smallest MW P = 0.114, smallest KS P = 0.085. Fragmented AS differ by about 50% in mean on 13 and 14 synapses, so the absence is weakly supported there. |
| targets-layer2 | reproduced | Cell 69: all eight within tolerance with the note-based targets. With tags only, SS on heads is 9.0%, just outside (B3). |
| targets-layer3 | reproduced | Cell 71: all eight within tolerance either way. |
| target-preference-layer2 | reproduced | Cell 74: 2.3% and 15.7%. Heads against shafts P = 4.9e-16. |
| target-preference-layer3 | reproduced | Cell 76: 2.3% and 12.5%. Heads against shafts P = 7.4e-13. |
| joint-type-target-layer2 | reproduced | Cell 79: all six within tolerance with notes. With tags only, SS on heads is 0.86%, outside 1.0 ± 0.1 (B3). |
| joint-type-target-layer3 | reproduced | Cell 81: all six within tolerance either way. |
| targets-layers-similar | reproduced | Cell 83: AS P = 0.35, SS P = 0.51 (tags only: 0.34 and 0.31). |
| spine-head-multiplicity | partially_reproduced | Cell 85: the best reading (synapses, CF only) has 7 of 9 values within tolerance. "One SS" is 0.17% (paper 0.4%) and 0% (paper 0.3%). The order holds in both layers. |
| neck-as-smaller-layer2 | reproduced | Cell 88, case means: P = 6.1e-5 (area) and 0.0013 (perimeter), Tukey neck P ≤ 0.016. On synapses the ANOVAs hold, but Tukey neck against shaft fails (0.17, 0.35). The criterion lets case means decide. |
| target-as-size-similar-layer3 | reproduced | Cell 90, case means: P = 0.90 and 0.86. This rests entirely on the unit assumption (B4). |
| target-size-layers-similar | reproduced | Cell 92: smallest MW P for AS is 0.114. |
| shaft-as-perimeter-distribution | reproduced | Cell 94: KS P = 0.00036, medians 1505 and 1614 nm, larger in III in every case. |
| overall-macular-as-even-targets | reproduced | Cell 97: 78.5% and 21.5%. Shaft shares are within tolerance for both readings. |

**Blocked claims:** none. The archive's file list has 146 non-empty files (48 .xls, 48 .txt, 48 .seg, 2 PDFs) in 24 stack folders, which agrees with the notebook.

## B. Problems

1. **[affects a conclusion] `spatial-random`, cells 28–31: the outcome depends on the reading.**
   - The claims file prefers all synapses in the stack's box. Taken literally (`enclosing`), that gives 1 of 24, which is not reproduced. But 13–38% of that box is blank, so the misfit is largely built in.
   - `imaged` is the fairer form of that reading. It gives 10–12, which straddles the boundary of 12.
   - The counting-frame readings give 13–17, which is partial. The notebook cites the dataset descriptor in their favour.
   - By eye, the coarse steps of G in Supplementary Figure 2 also suggest few points at risk, as in the smaller frame. This is my inference.
   - Any conclusion should state all of these readings.
   - The criterion is also strict. By cell 31, truly random patterns would pass in about 20.9 of 24 stacks, and I calculate only about a 39% chance of reaching 22. Even so, 16 or fewer has a probability of about 0.008, so the shortfall is not only strictness. K fails most often.

2. **[affects a conclusion] `ss-shape-size-not-significant`, cell 62: the case-means result is fragile.**
   - The layer II area result (P = 0.042) depends on one fragmented synapse. Without it, P = 0.086.
   - However, dropping the fragmented shape in layer III makes area significant there (P = 0.047).
   - Kruskal-Wallis, which the paper's Methods allow, is below 0.05 on case means for layer II perimeter (0.048) and layer III area (0.044).
   - "Not reproduced" therefore holds in most variants, but only marginally on case means.

3. **[affects a conclusion] `add_targets`, cells 13–14: five synapses without a target tag are put on spine heads from notes.**
   - This is a stated assumption and I find it reasonable. The notes say the synapses share a spine with a head synapse, or say "two heads".
   - Part of its support is that it recovers the SS counts of Table 5, which is the result being tested.
   - With tags only, `targets-layer2` and `joint-type-target-layer2` drop to partially reproduced. The notebook shows both versions.

4. **[affects a conclusion] ANOVA unit, cells 88 and 90: no single unit gives all of the paper's results.**
   - Layer III is "not different" only on case means. On synapses, P = 4.7e-6 (area) and 2.5e-8 (perimeter).
   - The layer III case-mean result is driven by one neck synapse in AB3 (313,633 nm2), which is that case's entire neck mean.
   - In layer II, the printed P < 0.0001 for perimeter fits synapses (1.5e-5), not case means (0.0013).
   - The preference for case means is the claims file's assumption, and it is labelled as one.

5. **[does not affect a conclusion] `spine_heads`, cell 85: 58 "dos cabezas" (two heads) tags are ignored when heads are counted.**
   - The notebook does not say so. A synapse on two heads is counted once.
   - Links whose partner is missing or not on a head are dropped without a count.
   - This could shift percentages, but is unlikely to supply the missing single-SS heads or to change the order.

6. **[does not affect a conclusion] Volumes, cells 5–6 and 17–19.** The per-stack artifact correction is not deposited, so the paper's exact volumes cannot be recomputed. Both shrinkage readings pass anyway, and the notebook says this.

7. **[does not affect a conclusion] Test choice.** The Methods choose between MW and t-test, and between ANOVA and Kruskal-Wallis, by normality and homoscedasticity. The notebook never checks either. It follows the tests named in the claims file and prints Kruskal-Wallis alongside.

8. **[does not affect a conclusion] Cell 12.** The statement that 154 matches with the layer III archive are "what shared numbering gives by chance" is asserted, not tested. The match of all 213 synapses to the layer II archive is enough to assign the folder.

9. **[does not affect a conclusion] `fgk` and `csr_test` re-implement spatstat in Python.**
   - Cell 29 shows the estimators agree with theory on Poisson patterns.
   - In my own synthetic test in a box, `csr_test` passed 11 of 12 Poisson patterns and 0 of 12 clustered or regular ones.
   - There is no direct comparison with spatstat.

**Checks that found no problem**
- Measured values derive from the loaded data. The paper's numbers are typed in only as comparison values, and those in cell 5 match Supplementary Tables 1 and 2.
- Units and the 0.93 and 0.97 factors are supported by constant ratios across cases.
- Tag parsing, including misspellings, and head grouping worked on synthetic input.
- No claim involves training and test data.

**Claims file against the paper:** I found no misreading that changes a test. I recomputed its chi-square values from the printed counts (0.18, 0.30, 0.40) and they are correct. Reading `as-size-by-shape-layers-similar` per shape is an interpretation, and the file says so.

## C. What I could not check

- **The descriptor quote in cell 28** ("used for the spatial distribution analysis"). I did not open the PDF, since it is a dataset file. Printing the extracted passage would settle it.
- **Equivalence with spatstat.** F3est, G3est and K3est output for one stack beside `fgk` would show it.
- **Which stacks fail under `imaged` and `frame`, and at what distances.** Cell 31 breaks this down only for `flagged`. A per-stack table for each reading would help.
- **Synapse sharing.** A count of unmatched "comparte" links, and a variant that handles "dos cabezas", would test problem 5.
- **`docs/protocol.md`, the page in `docs/archives/` and the attempt record.** They were not among my materials. I worked from the instructions given and took claim counts from the claims file.
