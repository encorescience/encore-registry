**Verifier report, round 2: Heiser et al. 2025 on DANDI:001184 (0.240829.1458)**

From the claims file and the attempt record: 45 claims and 45 outcomes. 7 are reproduced, 9 partially reproduced, 1 not reproduced and 28 blocked. Five carry `assumed: true`: figs2-no-licking-speed-change, fig3de-decoder-early-loss, fig3de-decoder-recovery-late, figs5b-noncoding-synchronous-pairs and fig5e-spatial-synchrony-decline.

### 1. Outcomes

I agree with every stated outcome.

| Claim | Outcome | Check |
|---|---|---|
| fig3a-outcome-groups | partial | Cell 22: 4 No-Recovery and 5 Recovery mice. Mouse 108 is "late deficit only", so one mouse differs, which is the partial clause. |
| fig3a-performance-time-course | reproduced | Cell 25: F(22, 183) = 6.16, p = 4e-13. Day-3 p = 0.0001 and 0.0003. |
| fig1e-expert-licking | reproduced | Cell 28: mean 88.8%, 20 of 20 mice above 60%. |
| figs2-no-licking-speed-change | reproduced, assumed | Cell 31: healthy speed has p = 0.047 under Tukey over all cells, 0.052 under within-phase Tukey and 0.157 under Bonferroni. The criterion's "rests on the choice" clause applies, and the record says so. |
| fig1g-performance-neural-correlations | partial | Cell 38: early r = 0.713, 0.819 and 0.528, all with CIs above 0. Two of three metrics hold; firing rate was not tested. |
| fig3d-decoder-healthy-above-chance | partial | Cell 43: 5 of 6 tests hold. Recovery accuracy has Bonferroni p = 0.089. |
| fig3de-decoder-early-loss | partial, assumed | Cell 46: 3 of 6 values are within tolerance. I checked each against the claims tolerances: No-Recovery accuracy 11.38, Sham sensitivity 87.95 and Recovery sensitivity 76.45 are outside. Within-phase Tukey p = 0.0081, 0.0085 and 0.0052. |
| fig3de-decoder-recovery-late | partial, assumed | Cell 46: accuracy 22.25 is in tolerance, sensitivity 87.15 is not. Under reading (b) both rises hold (p = 0.0011 and 0.0002). |
| fig5b-mean-correlation-unchanged | reproduced | Cell 53: no comparison has p < 0.05. |
| fig5c-synchronous-pairs-place-cells | partial | Cell 56: part 2 holds under reading (b); part 1 fails (largest gap at the 87.6th percentile). |
| fig5d-synchronous-place-cell-pairs | not reproduced | Cell 59: with the Methods' place cells, p = 0.29 and 0.15, and 11.95 is outside 8.3 ± 2.3. In round 1 I said partially reproduced (weak). I now accept "not reproduced", because the claims header makes the Methods' place cells the main reading. See section 3. |
| figs5b-noncoding-synchronous-pairs | partial, assumed | Cell 62: all four values are in tolerance. Early p = 0.038, late p = 0.054. |
| fig5e-spatial-synchrony-decline | reproduced, assumed | Cell 65: vs Sham p = 0.0004; healthy to early p = 0.0013 (RM error). |
| fig5g-sham-reward-zones | reproduced | Cell 68, reading (c): far 22.85 and in 48.59 are in tolerance; in > far at p < 0.001. |
| fig5g-recovery-close-fields | partial | Cell 71, reading (a): far 20.48 is outside 16.1 ± 2.9; all the comparisons hold. |
| figs5a-distance-synchrony | reproduced | Cell 74: r = -0.032. |
| figs8-no-sex-difference | partial | Cell 77: sex effect p = 0.571, sex by time p = 0.580, no time point differs. The other four measures were not tested. |
| 28 blocked | blocked | Cell 16: across all 295 files, analysis/ is empty, the only reference images are the mean and correlation images, and the TwoPhotonSeries has shape (0, 0, 0). |

**Assumptions.** All five rest on reading (b) of the Tukey family, and each one states it in its deviations. That reading is the claims header's own, so it is reasonable.

I checked the new `tukey_rm_within_group` in `heiser2025.py:896-919`. It pools the subject-by-phase SS within groups, with df Σ(n_g − 1)(k − 1), and uses q = Δ/√(MS/n) on the studentized range of k = 3 phases. That is the correct within-group Tukey-Kramer for a two-way RM design. It has no GG correction, and the error is dominated by the 11 Sham mice. This makes it much more liberal than the paired tests:

- fig5e: p = 0.0013 against paired 0.071 (the paper gives 0.026).
- fig3de-late: p = 0.0011 and 0.0002 against paired 0.019 and 0.077 (the paper gives 0.038 and 0.045).

The record and notebook report all three tests, so the dependence is visible.

### 2. Text against outputs

Nearly all sentences match the printed numbers. Exceptions:

- **Cell 63**, repeated in the record's figs5b notes: "with Tukey over all cells or Bonferroni neither holds (p >= 0.27)". Cell 62 prints Bonferroni late p = 0.2650, so the bound should be 0.265.
- **Cell 49**: "Leaving out the artefact ROIs changes no p-value at the third decimal." The record's fig3de-early notes say "the p-values are unchanged". Cells 46 and 48 differ by up to 0.0003 (0.0507 to 0.0505, 0.0974 to 0.0975, 0.2263 to 0.2260), which can move the third decimal. The conclusion is unaffected.
- **Cell 0 table**: fig1g's "firing rate part blocked: no CASCADE output" contradicts the record, which now says "not tested". Cell 0 is not a conclusion cell.
- **README**: figs2 and fig5e are marked "rests on the post-hoc test", but fig3de-early, fig3de-late and figs5b are not. All three are `assumed: true`, and the Summary in cell 79 marks them "rests on the Tukey family".

These all check out:

- The 2.7 to 5.1 point drop from ranking cells without the held-out trial (cell 41: 2.70 to 5.08).
- 18 rescaled sessions (cell 14: 7 + 5 + 6).
- 21 artefact ROIs (cell 48: 1 + 17 + 1 + 2).
- The seed range "at most 5" (cell 36).
- Zone centres and chance levels (cells 8 and 41).
- "Raw and processed data are on DANDI", which is the paper's own wording (paper text, line 225).

**Round-1 reasons in the record.** They reproduce my table and problems 2, 3, 4, 5, 8, 9 and 10 faithfully. Problems 1 (the lost sessions, marked "affects a conclusion") and 7 (the statistical simplifications) appear in no `reason`. They are only cited as "(Problem 1)" and "(Problem 7)" inside responses under fig3a-outcome-groups and figs2. Each should be stated in a reason.

### 3. Round-1 points

**Resolved**
- **1, lost sessions.** Cell 3 needed no retries and processed all 295 sessions; cell 13 says "all loaded". Mouse 83's early value is 1.135, equal to the code's (cell 22).
- **2, zone chance.** The decoder now uses 35 bins, with empirical chance 44.36% (cell 41).
- **3, reading (b) test.** Tukey-Kramer on the RM error is implemented correctly; the paired test is kept as a variant.
- **4, artefact ROIs.** Removing them changes nothing (cell 48).
- **5, held-out trial in the ranking.** Shown as a variant; no outcome changes.
- **6, description check.** 295 of 295 match (cell 6).
- **8, figs8.** The VR-performance part is now tested.
- **11 and 12.** No change needed.
- **Section C items.** Red channel, groups in every file and mouse 89 by position scale are all answered (cells 16 and 43).

**Remaining, bearing on a conclusion**
- **9, CASCADE not run.** The record now describes this honestly, but it still caps fig1g at partial.
- **Reading (b).** Five outcomes rest on it. For fig5e and fig3de-late the passing test is the RM-error test, whose p-values are 10 to 20 times smaller than the paired tests and the paper's.
- **10, choice of reading.** Under fig5g-sham, reading (c) reproduces the claim; under fig5g-recovery, only reading (a) gives the pattern. No single reading supports both. Under consistent reading (a), with either zone width, both claims are partial (cells 68 and 71).
- **fig5d.** The code-parameter variant reproduces it fully: all four values in tolerance, p = 0.029 and 0.0096 under reading (b). In that variant 3 No-Recovery and 4 Recovery mice have place cells early, which matches Figure S5B's group sizes. This is weak evidence that Figure 5 used the code's place cells. The record puts the question to the authors.
- **Claims file (reported, not corrected).** The header still gives 40 cm zones and a 43.75% chance without saying the decoder uses the code's 33.3 cm borders. The record raises this with the reader.

### 4. Critical findings

No finding in the attempt record is rated `critical`. I would not raise any of them to critical:

- **finding-short-position (major).** A 170 cm maximum is evident from the values.
- **finding-zone-width (minor).** The files' reward-zone epochs show the true borders.
