## A. Outcomes

There are 53 claims in the claims file. The notebook tests 14 and treats 39 as blocked.

| Claim | My outcome | Reason |
|---|---|---|
| ferret-frequency-sensitive-fraction | reproduced | 713/3604 = 19.78%, inside 17.31–21.15 (cell 17). This assumes the deposited flag `idx` is the paper's ANOVA selection. It gives 20 neurons more than the paper. |
| gcamp6m-more-sensitive-neurons | reproduced | 32.72% and 11.45%, both within tolerance (cell 19). The groups come from labels in the deposited script, as the criterion asks. |
| fig1cd-example-field | blocked (metadata_insufficient) | Ferret and depth leave two candidates, Harambe 6 and Naja 8 (cell 21). The criterion forbids choosing by fit, and no output shows which one is ferret 1. If Harambe 6 were established, the outcome would be partially_reproduced: 27.6% and 15.06 kHz pass, but highest BF 28.8 kHz and 7.4% beyond one octave fail. |
| fig2c-local-variance-by-class | partially_reproduced | Both tests hold with single lowest in all 72 rows (largest p 3.0e-05), but at most 2 of 3 means are within tolerance (cell 23). The script's reading gives 1.233 / 2.275 / 2.965. The single-peaked mean misses its lower bound of 1.24 by 0.007. |
| fig2c-peak2-variance-comparable | reproduced | Paired p = 0.155–0.208 with peak 2 around its own center, the criterion's main reading (cell 25). The variant around the BFd center gives p < 1e-7. |
| fig4c1-global-gradient-single | partially_reproduced | r is negative and p < 1e-16, but \|r\| = 0.455/0.485 in Hz and 0.582/0.587 in octaves, against 0.36–0.44 (cell 29). |
| fig4c2-global-gradient-double | partially_reproduced | In Hz, \|r\| = 0.342/0.379, outside 0.414–0.506. In octaves, 0.438/0.490, inside (cell 31). The criterion wants the single-peaked claim's reading, and neither matched there. I use Hz (problem 2). On octaves alone this would be reproduced. |
| fig4c4-global-gradient-complex | partially_reproduced | Direction and p hold (p ≤ 4.2e-04), but \|r\| = 0.248–0.287 against 0.288–0.352 (cell 33). Stored BFs in Hz miss by about 0.001. |
| fig4c-double-more-variable-than-single | reproduced | With the fit in Hz, 0.781 and 0.960 octaves, p = 0.0091. All six fit and BF-source combinations pass (cell 36). |
| fig4c-complex-most-variable | reproduced | Complex mean 1.246–1.316 against 1.17–1.43. Both tests have p ≤ 0.00016 in every combination (cell 38). |
| fig4c3-peak2-not-ordered | reproduced | In Hz, r = -0.064, p = 0.36 (cell 40). In octaves, r = -0.161, p = 0.020, which would be not_reproduced. This rests on the same Hz choice as fig4c2. |
| fig4s2-peak-difference-not-ordered | not_reproduced | Signed r = -0.200 (p = 0.0038) and absolute r = 0.217 (p = 0.0016). Neither is within 0.117–0.143, and both have p < 0.05 (cell 42). Both 95% CIs include a size of 0.13. |
| fig4s2d-peak-distance | partially_reproduced | p = 0.38 for lower against higher, but the mean is 1.872 against 1.74 ± 0.07 (cell 44). |
| fig5s4dg-all-neurons-global | reproduced | The mean rises single < double < complex in all six combinations, e.g. 1.014 / 1.295 / 1.466 (cell 46). |

**Blocked claims.** I queried the Dryad API. Version 68505 has 31 files, matching the notebook's list. No separate file holds responses, traces, mouse BFs or electrophysiology.

| Claims the notebook blocks | My outcome | Can any part be tested? |
|---|---|---|
| fig5s4a-all-neurons-class-proportions | blocked (data_missing) for the full criterion | Yes, largely. Cell 48 shows single-peaked 45.06% in mice against 24.17% in ferrets, p = 1.2e-56, from final classes. It also shows ferret complex rising from 27.77% (sensitive) to 57.91% (all). Only the complex share among *sensitive* mouse neurons is missing. "Partially reproduced when only the species difference holds" is nearly decidable. |
| fig5s4bc-all-neurons-local | blocked as presented, not established | Probably yes. The ferret half holds (2.18 / 3.05 / 3.52). `miceCumulativeDistribution.svg` was never opened (problem 3). |
| fig5c, fig5s3ad, fig5s3, fig5e, fig5f (class effect), discussion percentages | blocked (data_missing) | Ferret half only, shown in cell 48. The mouse half needs per-neuron mouse BFs or a sensitivity flag. In fig5c, ferret complex is 27.77%, just outside the accepted 22.46–27.46. |
| fig2s2-both-indicators | blocked (data_missing) | Local variance only, and it is in the expected order for both indicators. Response strength and Fano Factor need responses. |
| fig5d (three claims), fig5f-no-species-effect | blocked (data_missing) | The three fig5d claims need sensitive mouse neurons with BFs. The mouse curves probably cover all neurons, so they would not settle these. fig5f-no-species-effect needs mouse BFs per field. |
| mouse-frequency-sensitive-fraction | blocked (data_missing) | No. The mouse files give only peak counts. |
| The remaining 23: fig2d (2), fig2e, fig2f, fig2s4, fig3 (7), fig4s3 (4), fig4s4 (4), fig5s1 (2), fig5s2 (3) | blocked (data_missing) | No. They need responses, uncorrected or non-deconvolved traces, or single units. `FRA_proportions.svg` was not opened, so whether it bears on fig2f or fig5c is unknown. |

## B. Problems

1. **[affects a conclusion] Cell 21, choice of example field.** "Harambe", field 6 is hardcoded after two candidates are printed.
   - No reason is given, and only Harambe 6's extent is shown (342 × 327 µm).
   - The paper's 300 × 300 µm does not separate them: the recovered widths are 0.40 mm (Harambe 6) and 0.32 mm (Naja 8), and 0.32 is closer.
   - Naja 8 has 11/57 = 19.3% sensitive neurons, which fails the criterion, so the choice changes the outcome.

2. **[affects a conclusion] Cells 27–33 and 40, Hz or octaves.** The readings disagree for fig4c2 and fig4c3, and the notebook does not say which it adopts.
   - Under Hz, fig4c2 is partial and fig4c3 reproduced. Under octaves, fig4c2 is reproduced and fig4c3 not reproduced. Mixing them to get two successes would be wrong.
   - Evidence for Hz: cell 6 shows the authors' curves are robust exponential fits to BF in Hz, and the script correlates a variable `BFs` directly.
   - The claims file does not say what to do when the single-peaked claim adopts no reading.

3. **[affects a conclusion] `miceCumulativeDistribution.svg` ignored.**
   - The notebook reads `ferretCumulativeDistribution.svg` as data and shows it covers all ferret neurons. The mouse file has the same naming and a similar size, and is only hashed in cell 3.
   - If it is the counterpart (Figure 5 figure supplement 4C), the mean per class follows from its steps, and fig5s4bc could be tested.
   - The notebook should test this or say why not. Its statement that only 14 claims can be tested is not demonstrated.

4. **[affects a conclusion] Cell 48, fig5s4a labelled fully blocked.** The deciding species comparison is run there but described as deciding nothing.

5. **[does not affect a conclusion] `sensitive` = `idx`.**
   - This is stated as an assumption and is reasonable. Cell 13 supports it: in partly inspected fields, exactly the flagged neurons have visual classes.
   - The class counts still differ from the paper (307/208/198 against 296/220/173 or 177).
   - Two near misses (fig2c single by 0.007, fig4c4 by 0.001) are smaller than what 20 extra neurons could move, so those partial outcomes are fragile.

6. **[does not affect a conclusion] Correlation type.** The script's active line uses Spearman, while the paper and criterion say Pearson. The notebook prints both but does not discuss it. Spearman for single-peaked stored BFs is -0.415, inside the tolerance.

7. **[does not affect a conclusion] Direction of the position axis (cell 26, `AXIS`).** "Dorsal to ventral" is asserted and never shown from the template or script. All "BF rises dorsally" judgments depend on it. The negative single-peaked r agrees with the paper's sign, but the paper prints positive r for double-peaked and complex neurons.

8. **[does not affect a conclusion] Global gradient within ferrets.** Per-ferret r is mixed in sign (Harambe single +0.32, n = 107), so the pooled gradient comes largely from differences between ferrets. This deserves a caveat.

9. **[does not affect a conclusion] Cell 4, Elsa's fields.**
   - The text says `goodAreas.m` lists a third Elsa field, [1 4 7]. The fields kept are 3 and 6, which do not overlap that list, although Anna's numbers match exactly.
   - The code takes the *second* `areaList` after `case 'Elsa'` (index `[1]`), which may belong to another animal.
   - The match to 32 fields, 3604 neurons and the authors' plotted points makes the selection itself credible.

10. **[does not affect a conclusion] Mismatches reported but not resolved.**
    - Automatic and final classes agree for 55.7%, against 83% in the paper.
    - Field widths are 0.32–0.40 mm, against 0.2–0.3 mm in the paper.
    - Depth SD is 36.2 µm against 26.83, which the notebook calls "consistent".
    - The widths are well supported by the match to the authors' curves (0.0003 neurons), but complex neurons are not part of that check.

11. **[does not affect a conclusion] Stored and plotted BFs differ** for 1265 of 3595 neurons (139 of 713 sensitive). Both were run where possible, and no outcome depends on the source. Claims needing peak 2 rest on the plotted values.

12. **[does not affect a conclusion, as far as shown] Cell 44.** The criterion says "all double-peaked ferret neurons". Only the 208 sensitive ones were used, and the 646 were not shown.

**Helper checks on synthetic input.**
- `lrt` returns the paper's Figure 5C values from its counts (48.96, 5.67, 34.83).
- `exp_fit` recovers a known curve, and its robust form ignores 10% outliers.
- `local_distance`, `in_range` and the axis projection formula behave as described.
- I found no hardcoded results, unit errors or train/test leakage. The analysis has no training step.

**Claims file.** I found no misreading of the paper that changes an outcome. The gap in the "same reading" rule is described in problem 2.

## C. What I could not check

- **Which ferret is ferret 1.** Needed: any script line or file field linking a name to stimulus duration or interval (Table 1 gives 0.75 s for ferret 1 and 1.33 s for ferrets 3 and 4), plus the same statistics for Naja 8.
- **What the mouse curves contain.** Needed: the number of curves, the step count per curve against the 1962 mouse neurons by class, and the mean per class.
- **Whether `utils.zip` (110 MB) holds anything else usable.** The notebook only searches its names for three strings. Needed: the full list of names and sizes, and the variables in its `.mat` files.
- **Axis direction, `taxis`, `getPixelSize` and the class-median rule.** These are attributed to scripts I could not read. Needed: the cited script lines printed.
- **Elsa's entry in `goodAreas.m`.** Needed: the whole `case 'Elsa'` block.
- **fig4s2d over all 646 double-peaked neurons.** Needed: the mean, SEM and t-test for that group.
- **Effect of the 20 extra neurons.** Needed: how the fig2c and fig4c4 values change when 20 flagged neurons are removed at random, repeatedly.
