**Basis.** I read the three executed notebooks (code and printed outputs), `sharedstates.py`, the README, the claims file (33 claims) and the attempt record (33 outcomes, 17 findings). I also read my round-1 report, the relevant parts of the paper, and FSL's public `smoothest.cc`. I did not download the data or re-run anything.

Cell prefixes: W = `within_subject_decoding`, O = `optimization_set`, M = `standard_space_maps`. Indices are those of the current notebooks and differ from round 1.

## 1. Outcomes and assumptions

The record has 13 reproduced, 12 partially reproduced, 6 not reproduced and 2 blocked. The README table and all three notebook summary tables match it in outcome, assumption flag and seed flag. **I agree with all 33 outcomes, four of them with low confidence.**

| Claim | Outcome | Verdict |
|---|---|---|
| fig3-self-above-chance | reproduced | Agree (W19). |
| fig3-self-precision-values | reproduced | Agree (W22). Rests on the filter; without one it is partial. |
| fig3-cross-above-chance | reproduced | Agree (W25). |
| fig3-cross-precision-values | not reproduced | Agree (W28). Holds in every row. |
| figs5-self-recall | reproduced | Agree (W31). Rests on the filter. |
| figs5-cross-recall-action-situation | partial | Agree (W34). |
| figs5-cross-interoception-rarely-predicted | partial | Agree (W37). |
| figs6-self-cross-uncorrelated | **reproduced (was not reproduced)** | Agree that the criterion is met, **low confidence** (W40). See below. |
| figs6-cross-scores-two-groups | partial | Agree (W43). Without a filter it is reproduced. |
| tables3-all-subjects-above-chance-self | not reproduced | Agree (W46). sub-08 is now below 1/3 under all five seeds. |
| tables3-no-session-effect | not reproduced | Agree under reading (a) (W49). Two other readings reverse it. |
| tables3-no-optimization-set-effect | not reproduced | Agree, **low confidence** (W52). |
| figs7-other-to-self-precision | partial | Agree (W55). With motion parameters it is reproduced. |
| figs7-other-to-self-recall | partial | Agree (W58). |
| figs8-condition-average-self | reproduced | Agree (M45). |
| figs8-condition-average-cross | partial | Agree (M48). |
| figs3-optimization-self | reproduced | Agree (O9). |
| figs3-optimization-cross | partial | Agree (O12). |
| figs2-optimal-parameters | not reproduced | Agree, **low confidence** (O15). |
| figs1, both claims | blocked | Agree (W10). |
| fig4-weight-regions | **not reproduced (was partial)** | Agree, **low confidence** (M51). 4 of 16 regions with equal lengths, where 8 are needed. |
| fig5-self-action-vs-interoception | partial | Agree, 4/6 (M9). |
| fig5-self-action-vs-situation | partial | Agree, 11/12 (M12). |
| fig5-self-interoception-vs-action | partial | Agree, 3/4 (M15). |
| fig5-self-interoception-vs-situation | reproduced | Agree, 12/12 (M18). |
| fig5-self-situation-vs-others | partial | Agree, 12/13 (M21). |
| fig5-other-action-vs-interoception | reproduced | Agree, 10/10 (M24). |
| fig5-other-action-vs-situation | reproduced | Agree, 10/10 (M27). |
| fig5-other-interoception-vs-action | reproduced | Agree (M30). |
| fig5-other-interoception-vs-situation | reproduced | Agree, 7/7 (M33). |
| fig5-other-situation-vs-others | partial | Agree, 10/11 (M36). |
| fig5-other-interoception-no-insula | reproduced | Agree, fragile (M39). |

**On the changed correlation outcome.** The claim's seed gives p = 0.071, and the criterion asks only for p ≥ 0.05. The run with the least Monte Carlo error, the five seeds pooled, gives r = 0.45 and p = 0.049, on the other side. Motion parameters, derivatives and V1 are also below 0.05. This is an undecided result, not evidence of no correlation. The text says nearly this.

**Assumptions.** All 21 outcomes marked `assumed: true` state their assumptions in the deviations, and all are reasonable:
- **Reading (a) of O1 and O2:** FEAT's default filter and the design as the paper words it.
- **O5:** standard FSL practice.
- **sub-21 as the thirteenth optimization session:** the only candidate in the files.
- **12 against 8:** a variant the criterion names.
- **Figure 4, equal run lengths and signed averaging:** follow the legend and the authors' code.

I found no outcome that should be marked as assumed and is not.

**Claims file.** I found no misreading of the paper that changes a criterion. Its inference that both excluded subjects were tested once still conflicts with the archive, where sub-21 has two sessions. Finding 6 reports this.

## 2. Text against the printed outputs

The numbers quoted in the "Result" conclusions match the outputs. These sentences are unsupported or incomplete:

1. **M53 (Summary):** "A null from a longer run than the true one makes regions appear in permuted data."
   - M51 tested this directly. Permuted runs of 250 and 1000 iterations against a null of 4000 give **0 voxels and 0 regions**.
   - The 10 regions appear only when the 4000-iteration null is multiplied by 0.20, an extrapolation to 100 000.
   - Finding 14 repeats the claim: "A null from a longer run than the true one also makes regions appear in permuted data (10 of 16 here)." Both should say "a null scaled down to its expected size at 100 000 iterations".

2. **Finding 14:** "With signed averaging the size of the null falls as iterations are added." M50 and the M51 label "(the size falls with the square root)" say the same.
   - The only sizes printed **rise**: 1.10e-03, 1.35e-03 and 1.57e-03 at 250, 1000 and 4000 iterations (M51).
   - The likely reason is in the code. Averages are taken over the iterations that selected a voxel, so longer runs add rarely selected voxels with large averages.
   - The fall may hold for a single voxel, but no output shows it and the text does not explain the conflict.

3. **README:** "The assumptions are about details of the first-level model that the paper does not give: a high-pass filter at FEAT's default of 100 s, no confound regressors and no temporal derivatives."
   - This is incomplete. Outcomes also rest on sub-21, the 12 against 8 split, O5, and equal lengths and signed averaging in Figure 4.
   - `figs3-optimization-cross`, `fig5-self-interoception-vs-action`, `fig5-self-interoception-vs-situation` and `fig5-self-situation-vs-others` rest only on these other assumptions.

4. **O13 and its note:** "The five seeds and all four readings give this outcome." This is true of the outcome, but it hides a change in the pattern. With motion parameters interoception is significant at 0.05/3 (O12, flags [1 1 1], p printed as 1.7e-02).

5. **W41 and its note** list the readings below 0.05 but omit V1 (p = 0.027, not reproduced, W40). **W53 and its note** omit that V1 gives p = 0.071 on the 12/8 split, which would be reproduced (W52).

6. **M40 and its note** omit that without a filter, at z > 2.58, 167 insula voxels are significant over action (M39).

7. **Results printed but not discussed:**
   - **O5:** two optimization runs of retained subjects exceed 3 mm (sub-06, 3.48 mm; sub-26, 4.21 mm). W4 gives "movement under 3 mm within runs for the subjects kept" as the paper's description.
   - **W5:** the raw matrix is 80 × 80, where the paper says 64 × 64. The paper's own field of view (240 mm) and voxel size (3 mm) imply 80.

8. **README:** "The notebooks show the other readings for every claim", and the same in the summaries. This does not apply to the two blocked claims. Trivial.

**Round-1 reasons in the record.** They are in my own words. The text matches my report apart from trimmed openings, and it correctly keeps my earlier outcomes for the two claims that changed.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, 13 against 7 | Resolved as far as the data allow. All eight splits are run and the dependence is stated. |
| B2, Figure 4 null | Resolved for the outcome. The explanatory text needs correcting (section 2, items 1 and 2). |
| B3, template mismatch | Resolved. The transform is added, improves the match in all 20 subjects (M5), and changes no main outcome. |
| B4, missing readings | Resolved. All are run, and the assumption flags are updated. |
| B5, parameter grid | Resolved as disclosure. Resampling shows the optimum cannot be determined. |
| B6, smoothness correction | Resolved. **The author is right and I was wrong on the factor:** `smoothest.cc` returns the square root of the table value, so 1.031, not 1.067. Neither value changes an outcome. |
| B7, convergence | Resolved for sub-08. Not resolved for the self/cross correlation. |
| B8, p-values printed as 0.0000 | Resolved in the tests. The per-subject p columns in W46 still print 0.000. |
| B9, V1 null | Resolved. |
| B10, mask; B11, folds | Resolved. Both are stated, and a brain-only mask is run. |
| B12, distortion correction | Disclosed. Its effect remains unknown. |
| B13, exclusions | Reported in finding 6. |

**What remains that bears on a conclusion:**
- **`figs6-self-cross-uncorrelated`** is undecided at the 0.05 threshold.
- **`fig4-weight-regions`** is untested at 100 000 iterations. The region count is still rising (1, 1, 4).
- **First-level design.** By my count, 16 outcomes change with the filter, confounds or derivatives, which agrees with finding 13. Only the authors can settle this.
- **`tables3-no-optimization-set-effect`** depends on the unidentified thirteenth subject.
- **The two Table 3 group effects are not independent, and the text does not say so.** From W46, all 7 session-2 subjects are also in the optimization set. Mean cross scores are about 0.43 for them, 0.58 for session-1 subjects in the set, and 0.63 for those outside it. Much of the "set" effect may be the session effect. This changes neither outcome under its criterion, but they should not be read as two separate failures.
- **The high cross-analysis precision** has no established cause.

## 4. Critical findings

No finding is rated `critical`, so there are none to check. Of the 17 findings, one is `major` (1, missing success ratings), four are `minor` (2 to 5), and the twelve about the paper carry no severity.

I would not raise any of them to critical:
- The missing ratings block two claims visibly, so `major` is right (W10).
- Findings 2 to 5 are evident from the files (W8, W9, W11, W13), so `minor` is right.
- The outputs show no sign of misfiled or misaligned data. All 115 runs are best explained by their own event file (M5), and the clock check peaks at zero shift (W5, O5).
