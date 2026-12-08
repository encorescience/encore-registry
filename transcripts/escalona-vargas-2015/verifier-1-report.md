**A. Outcomes** (11 claims in the claims file; the notebook tests all 11 and treats none as blocked)

| Claim | Outcome | Reason |
|---|---|---|
| cohort | reproduced | Cells 5 and 23 match the 25 subject IDs to Table 1, and gestational age runs from 37w0d to 40w3d. Reading (b), fewer than 3 days, gives 15, the claimed value; reading (a) gives 16. The 36 recordings and 11 exclusions are not deposited and so are untestable, which the criterion accepts. |
| example-subject-202 | reproduced | The primary combination passes in cell 25: delays 1.09 to 15.0 s, distances 11.2 to 23.8 cm, Q1/Q3/Q4 share 0.52, crossed (a) and (b) both hold. 8 of 220 combinations match. The result is fragile: the share of 0.52 is barely over half; the primary passes only under the claim's own seed (cell 49), because under other seeds the shortest delay is 0.81 to 0.94 s; and it fails with the artefact channels kept (cell 25 variant, shortest distance 8.9 cm). Crossed (a) holds in all 220 combinations, so it follows from the geometry and does not discriminate. |
| fig4a-speed-range | reproduced | 8 of 220 combinations meet the criterion in cell 28, for example env/range/strength-abs/within15, which gives 1.28 to 8.64 cm/s. These are 4 distinct pipelines, all using envelope detection without the bootstrap. The primary gives 2.73 to 6.95 cm/s. Over all combinations the smallest subject average spans 0.70 to 3.85 and the largest 3.10 to 20.10, so one match out of many is weak evidence. |
| fig4b-median-speeds | partially_reproduced | At best 5 of 6 medians are within tolerance (hw/range/strength-sq/within20, no bootstrap, left-right (b); cell 31), and no combination gets all 6. The primary gets 3 of 6, with Q2-Q4 at 6.74 against 4.06. |
| fig4b-no-difference-within-orientation | reproduced | Under the primary combination with Tukey-Kramer, none of the three within-orientation comparisons is significant: largest \|z\| 1.65 against a critical 3.36 (cell 34). 212 of 220 combinations agree. |
| fig4b-crossed-differ | reproduced | All four comparisons are significant with the crossed pairs faster in 56 of 220 combinations, 26 of them by Tukey-Kramer (cell 37). The primary has 0 by Tukey-Kramer and 1 by LSD. 46 of the 56 are under left-right reading (b). |
| fig5-more-active-q3q4 | reproduced | Q3-Q4 has the largest total in all 8 detection × split × left-right cases (cell 39). Under the cited detector the margin is small (750 against 735) because almost every window is active (problem 1). |
| fig6a-more-delay-q3q4 | reproduced | 46 of 110 combinations meet it, all with envelope detection; 0 of 60 with the cited Hilbert-wavelet detector do (cell 41). The primary has Q2-Q3 on top (196 against 181). |
| fig6b-delay-count-test | reproduced | 2 of 110 combinations meet it, both env/median/cog-sq, left-right (b), no bootstrap, uncorrected LSD only (cell 43). One of the two (within20) has Kruskal-Wallis p = 0.0125, above 0.01, so a protected LSD would not run; only extended30 (p = 0.0005) stands. Tukey-Kramer never finds more than 1 of the 4. This rests on a single combination. |
| multidirectional-propagation | reproduced | Every horizontal and vertical pair has segments with delay in all 110 combinations; the smallest total is 23 (cell 45). |
| high-speed-outliers | not_reproduced | 0 of 220 combinations match (cell 47). Where exactly two segments qualify, either the distances are 21.6 to 23.0 cm (outside 18 to 22) or the top speed is 31 to 35 cm/s (below 36). The primary has 36 segments over 20 cm/s and 12 over 30 cm/s. 41 of the 48 pipelines were never run with the bootstrap filter (problem 3). |

**B. Problems**

1. [affects a conclusion] `ap_threshold_marker`, `prepare`: the cited detector saturates. It marks 74% of sensor-windows as contractile (cell 20), and 4402 of 4770 pair windows (92%) pass the 20% rule (cell 21), so the "active" selection removes almost nothing. On synthetic input I confirmed two failure modes:
   - Pure noise (SNR about 1.2) gets 76 to 100% of its windows marked, because T·SNR is about 1.02·min(y).
   - Any sensor with SNR above about 8.3 gets every window marked, because T·SNR drops below min(y). Ref 26 fitted T only for SNR from 1.2 to 9.

   Ref 26 also computes y(k) summed over all sensors, while the helper applies the formula to each sensor separately. The helper docstring cites the paper's "for each sensor", but the per-sensor use of a formula fitted on summed data is an unstated assumption. It explains why fig6a fails in all 60 Hilbert-wavelet combinations and fig5 has thin margins.

2. [affects a conclusion] Cell 8, `quadrants`: up and down are assumed (+y toward the fundus, narrow rows A to C at the symphysis) and never run the other way. Flipping them makes Q3-Q4 the upper pair, which bears directly on fig5, fig6a and fig6b. The dataset's `figure1.png` and `figure2.png` were not inspected for orientation.

3. [affects a conclusion] `readings`: claims-file bootstrap reading (a), significant delays only, was run on just 7 of the 48 pipelines (cell 20). For the two claims not fully reproduced, fig4b-median-speeds and high-speed-outliers, the 41 untested combinations could change the outcome. The near-miss hw/range/cog-abs/extended30 already appears with the bootstrap.

4. [affects a conclusion] Cell 43, `eval_6b`: LSD significance is accepted without requiring a significant Kruskal-Wallis test, so the within20 match has omnibus p = 0.0125. fig6b still passes on the extended30 match, but by one combination.

5. [does not affect a conclusion] The artefact-channel exclusion (`bad_channels`, a 10× SD rule) is the author's own assumption. The keep-bad variant was run only on the primary, where it flips example-subject-202 from match to no match (cell 25). Other matching combinations exist, but all of them also use the exclusion.

6. [does not affect a conclusion] `PRIMARY` uses a 15 s maximum lag, so it cannot produce the paper's 16 s delay. The 0.9 to 17.6 s range test passes anyway, because the criterion asks only that delays fall within the range, not that they reach it.

7. [does not affect a conclusion] Seed sensitivity (cell 49): the primary combination matches example-subject-202 under 1 of 5 seeds.

On synthetic inputs `_corr_valid` matches a brute-force centred correlation (error about 3e-15), `hdcc_within` recovers an imposed shift, and `kw_posthoc`'s H matches `scipy.stats.kruskal`. Units, the strict 0.5 s boundary and the left-right relabelling all check out. Every number derives from the loaded data except Table 1, which is typed in from the paper and used only for comparison.

**C. Not checked**

- The per-sensor distribution of SNR = max(y)/min(y), and the share of sensors with SNR below 1.2 or above 9. Adding these to cell 20 would show how much of the 74% comes from extrapolating T outside its fitted range.
- Detection with y(k) summed over all sensors, as ref 26 does it.
- Array orientation: no output shows `figure1.png`/`figure2.png` or any reference fixing which way +y points.
- fig4b-median-speeds and high-speed-outliers under the bootstrap filter for all 48 pipelines.
- The ref 27 surrogate rule (K = 1 over 50 block shuffles) and the MATLAB tie handling in `multcompare`: I did not check either against its source.
- Per-combination listings of the matches for fig4a and fig6a, to confirm the same combination does not have to hold across dependent claims.
