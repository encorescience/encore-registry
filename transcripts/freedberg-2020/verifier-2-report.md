# Round 2 verification: Freedberg et al. (2020), ds001849 v1.0.2

I did not download the data or re-run the notebook. Cell numbers are those of the round-2 notebook, counted from 0. I judged figures from printed values only.

## 1. Outcomes and assumptions

I agree with all 16 outcomes. The claims file and the attempt record hold the same 16 claims in the same order: 5 reproduced, 8 partially reproduced, 3 not reproduced. None is blocked.

| Claim | Outcome | Cell | Basis in the printed output |
|---|---|---|---|
| fig1-active-amplitude | partially | 20 | 13.0, 12.5 and 25.8 uV; no reading puts all three in tolerance |
| fig1-sham-lower-amplitude | partially | 23 | 9.5, 10.9 and 15.9 uV; below active in every reading |
| fig4-topographies-converge | reproduced | 26 | all readings |
| fig5-repeatability-peaks-early | reproduced | 29 | 22, 19 and 19 ms |
| fig5-repeatability-duration | not | 32 | 0 of 64; one of five seeds gives partial |
| fig5-repeatability-drop | reproduced | 35 | mean 137.0 ms, reading (a) |
| fig6-common-epochs | partially, weak | 38 | 2 of 64 |
| fig6-rise-onsets | partially, weak | 41 | 4 of 64, first rise only |
| fig6-early-similarity-by-comparison | not | 44 | 12, 21, 0, 0, 18, 0 |
| fig6-no-common-early-epoch | partially | 47 | maximum 2, means 0.77 and 1.31 |
| fig6-first-onset-by-comparison-type | partially | 50 | **15** of 64, not 14 |
| fig6-similarity-decay | reproduced, very weak | 53 | 1 of 64 |
| fig6-m1-ppc-early-similarity | partially | 56 | 15 of 64 |
| fig6-m1-dlpfc-dissimilar-until-112 | reproduced, weak | 59 | 2 of 64 |
| hjorth-does-not-change-results | partially | 62 | 3 of 4 |
| early-components-site-specific | not | 65 | no common point, early or late |

**Assumptions.** The 14 outcomes marked `assumed: true` state what they rest on.
- The assumptions are reasonable as readings of an under-specified paper.
- The weakest is that any passing combination could be the authors' own. It carries the results that rest on 1, 2 or 4 of 64, and the record says so.
- fig5-repeatability-peaks-early and fig5-repeatability-duration carry no flag, although their deviations say "It is assumed that channels are removed on a kurtosis z score". Both outcomes hold under raw kurtosis (cell 71), so this is a labelling inconsistency only.

**Seed flags.**
- The flags on fig5-repeatability-duration and hjorth-does-not-change-results are supported (cells 32 and 62).
- **The flag on fig6-no-common-early-epoch is not supported.** Cell 47 prints partially reproduced under all five seeds.

**Claims file.** I found no new misreading of the paper. My round-1 point about O5 stands: the paper supports a pulse-rule-only first round that O5 does not list.

## 2. Sentences the numbers do not support

### Stale numbers
The prose appears to come from an earlier run than the outputs shown.

1. **fig6-no-common-early-epoch (bears on a stated property of the outcome).** Cell 47 prints maxima 2, 3, 3, 2, 2, first means 0.77 to 1.29 and second means 1.31 to 1.98. None of the five seeds is reproduced. These are therefore wrong:
   - Cell 48: "so does the main one under one of the other four seeds, so the outcome depends on the seed".
   - Cell 73, table: "depends on the seed".
   - README, table: "(depends on the seed)".
   - Record, notes: "the first mean is 0.77 to 1.53, the second 1.31 to 2.35 and the maximum 2, 4, 3, 2 and 2, so the outcome is reproduced under the second seed".
   - Record, response: "One of the five seeds gives reproduced".
2. **fig6-first-onset-by-comparison-type.** Cell 50 prints 15 of 64 and seed counts 15, 13, 16, 7, 17. Cell 68 prints 10 of 32 without the review.
   - Cell 51: "on 14 of the 64 combinations" and "The five seeds give 9 to 17".
   - "14 of 64" also appears in cell 73, the README, the record's notes and response, and finding 10.
   - Record, notes: "9 to 17 combinations" and "9 of 32 without it".
3. **fig6-rise-onsets.** Cell 41 prints 19 of 64 with the summed statistic, and seed counts 4, 3, 5, 5, 4.
   - Cell 42 and the record: "20 of 64". Cell 73: "reproduced (20 of 64)".
   - Record: "(4, 3, 5, 5 and 5 combinations)".
4. **fig6-common-epochs.** Cell 38 prints 2, 3, 3, 3, 4.
   - Cell 39: "in 2 to 5 combinations". Record: "(2, 3, 3, 3 and 5 combinations)".
5. **fig6-similarity-decay.** Cell 53 finds a mean end in 26 of 64, which leaves 38.
   - Cell 54 and the record: "in 39 combinations at least one comparison has no" cluster.
6. **Differences of exactly 0.** Cell 3 prints 0 of 1.9e+11.
   - Cell 4: "330 of 1.9e11". The record's response repeats it, and the `tep.py` docstring says "a few in a billion".
7. **Small mismatches.**
   - Cell 33 and the record give DLPFC's summed p as 0.360; cells 16 and 32 print 0.361.
   - Cell 4 gives the largest eigenvalue left out as 1e-12; cell 3 prints 2e-12.
   - The README says "about 40 minutes"; cell 71 prints 25 min.

### Statements stronger than the output

8. **Cell 17:** "The test as written therefore cannot mark an effect like the one the paper draws in Figure 5."
   - In the main combination it keeps PPC from 15 to 288 ms (cell 16).
   - It keeps DLPFC from 15 ms under the other four seeds. One combination under the fourth seed is significant from 15 ms at all three sites (cell 32).
   - Only the M1 loss is stable in the main combination. DLPFC misses narrowly, 0.361 against 0.38, under the first seed alone.
   - Finding 9 ("two of the three sites (M1 and DLPFC) in the main combination") needs the same qualification.
9. **README:** "Most outcomes turn on one detail". **Cell 73:** "What decides most outcomes."
   - By cell 73's own table, the summed statistic changes 3 of 16 outcomes: fig5-repeatability-duration, fig6-rise-onsets and early-components-site-specific.
   - For others it changes only how many combinations give the outcome.
10. **README, drop:** "137 ms; every reading". Reading (a) holds throughout. Reading (b) is only partially reproduced in all four combinations without the review by eye, the main one included (cell 35).
11. **Record, drop:** "leaving removed channels out gives 157 ms". This is true only with the nearest four neighbours; the Laplacian gives 135 ms (cell 68). Cell 69 words it correctly.

### Not checkable from the outputs
- Cell 14 says 47 entries were rounding noise of "about 0.01 uV". It also says the review preceded any similarity.
- The matching "is not run here", and I was not given the transcript.

I found no other sentence that the outputs contradict.

### My round-1 reasons
The record states them faithfully, close to my wording, with problems attached to the right claims. Two omissions do not change the sense:
- Problem 2 leaves out the mechanism: a cluster with p of 7e-22 was dropped, and so was my synthetic effect.
- Problem 3 leaves out the counts of 1650 against 122 components.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Review by eye partly applied | **Resolved.** All 137 remaining entries are found (cell 3), and no outcome needs the review (cell 68). |
| 2. Summed p drops strong clusters | **Resolved as disclosure**, but now overstated (items 8 and 9). |
| 3. Pulse rule only in round 1 | **Resolved as disclosure.** Four outcomes depend on it, and the text names them (cells 68 and 69). |
| 4. Best of 64, no multiplicity allowance | **Resolved as disclosure.** Counts are given, though some are stale. |
| 5. `judge.m1_dlpfc` with no cluster | **Resolved.** It now returns not reproduced. |
| 6. End of significance for the drop | **Resolved.** Stated in cell 36. |
| 7. Stale text | **That text is fixed, but the problem recurs** (items 1 to 7). |
| 8. Raw kurtosis not run | **Resolved.** Three weak outcomes would be lost (cell 71), and this is stated. |
| 9. Zero differences | **Docstring fixed**; the count is stale (item 6). |
| Part C checks | **Mostly resolved.** All six saturated electrodes are removed (cell 10). The artifact supports M1 against PPC and active against sham (cell 11). Per-participant cleaning is shown (cell 12). |

**What remains that bears on a conclusion**
1. **Correct the seed statement for fig6-no-common-early-epoch.** Either remove the flag or show the run that supports it.
2. **Results still appear to differ between runs.**
   - The prose and the outputs disagree on seed counts, on one seed's outcome and on the zero count.
   - The double-precision covariance fixed the number of components, but later steps still use single precision. That is a possible cause; I have not established it.
   - No first-seed outcome changed. However, outcomes resting on 1 to 4 combinations are exposed, and the write-up should say so.
3. **Regenerate the stale counts** from the final outputs in the notebook, README and record.
4. **Tone down items 8 to 10.**
5. **Questions only the authors can answer:** the cluster statistic, the round-1 rules, the kurtosis measure and the components rejected by eye.

## 4. Critical findings

No finding is rated `critical`. Of the 10 findings, the five about the data are all `minor`, and the five about the paper have no severity. None gives `versions` or `fixed_in`.

I would not raise any to `critical`. The printed checks show no duplicated recordings, no mismatch between file sizes and headers, and no sign of swapped labels (cells 3 and 11). The data problems found are visible in the values or easy to work around.

One pointer is incomplete. The saturated-electrode finding names `finding-railed` (cell 7), which shows only three of its five recordings. All five are in cells 3 and 10.
