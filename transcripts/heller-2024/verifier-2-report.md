## 1. Outcomes

`docs/protocol.md` is again not in my materials. I judged against the claims file and against the rule the attempt record quotes: use the outcome all readings give or, when they differ, the one under the adopted assumption. Cell numbers count from 0 in the executed notebook. The record and the claims file hold the same 31 claims: 18 reproduced, 3 partially reproduced, 9 not reproduced and 1 blocked. The README and Summary tables match the record.

**I agree with 30 of 31, and disagree with one.**

| Claim | Stated | My view |
|---|---|---|
| `fig3c-a1-distractor-smaller-than-target` | partially_reproduced | **Disagree: not_reproduced under the record's own rule.** The adopted z-scored reading gives p = 0.0539 (median 0.0599), so p < 0.05 fails (cell 44). The criterion defines no partial outcome. The record builds one by combining the two readings, which its rule excludes. `fig3s2-dpeg-selective-without-pupil-correction` has the same pattern (right direction, spike counts pass, z-scored fails) and is called not reproduced. The response to my round-1 disagreement cites the rule, but the rule does not give "partial". |
| `fig3f-dpeg-selective-enhancement` | partially_reproduced | Agree under that rule: 0.0425 and 0.0771 (cell 50). |
| `fig3s2-dpeg-selective-without-pupil-correction` | not_reproduced | Agree under that rule: 0.0522 and 0.2334 (cell 53). |
| `fig5cd-dpeg-gain-sufficient` | not_reproduced | Agree under that rule: 0.039 with sem 0.043, and r differs (cell 108). |
| `fig2s2-dpeg-discriminable-neurons` | not_reproduced | Agree; this was changed after round 1. |
| `fig4s1-choice-above-chance` | reproduced | Agree by the criterion only. The caveat is now prominent. |
| `fig5b-dpeg-alignment-unchanged` | reproduced | Agree, very marginal (p = 0.0522). |
| `choice-gain-sufficient` | blocked | Agree. |
| The other 23 | as stated | Agree. |

**Assumptions (`assumed: true`, five claims).** All five rest on z-scoring over all of a session's responses. This is stated and reasonable: the Methods say "z-scored", and the claims file lists it as reading (a). For `fig3bc-a1-general-enhancement` it matters only for the distractor-pair test (p = 0.0040 z-scored, 0.0539 with counts).

One further assumption is missing from the record. The deposited pupil trace is taken as already shifted by 0.75 s. Cell 4 says this is "not proved", but no deviation in the record mentions it.

**Claims file.** I found no misreading that changes an outcome.

## 2. Sentences the outputs do not support

**Bearing on a conclusion**

1. **Record, `code_mismatch` finding on pupil correction:** "The outcomes of the Figure 3 claims do not depend on it."
   - Cell 44 contradicts this. With the catch uncorrected, z-scored D vs. D against T vs. T has p = 0.0483, against 0.0539 in the main run.
   - That crosses 0.05 for `fig3c-a1-distractor-smaller-than-target`.
2. **Cell 126:** "The counts of significant neurons, the alignment of axes in A1 and the simulations of dPEG come out as in the paper with the code's choices".
   - This is too broad for the simulations, because the code uses spike counts.
   - With the code's departures and spike counts, dPEG fails the `fig5d-only-null-model-worse` pattern under the claim's seed and one other (cell 111).
   - `fig5s2-dpeg-covariability-no-improvement` is then partial under three of five seeds (cell 117).
   - The agreement under every seed holds only when z-scoring, which the code does not do, is combined with the code's departures. The finding and cell 112 state the z-scored condition but leave out the failure with counts.
3. **Cell 109:** "so this simulation is biased downwards and the gain only value should be read against that."
   - This is true of the z-scored runs only. With spike counts the null model is above 0 by more than its sem (0.036, sem 0.025; cell 108), so it passes condition 1 itself.
   - The spike-count pass (0.088) needs the same caution, in the other direction.
4. **Cell 126:** "It changes no other outcome" (leaving out duplicate units). This is only partly shown.
   - No run without duplicates is printed for `fig3s2-larger-gain-without-pupil-correction` or `choice-gain-sufficient`.
   - None is printed for the active-against-passive tests of `fig3bc-a1-general-enhancement` and `fig3e-dpeg-target-catch-enhanced`.
   - None is printed for the main estimator of `fig4s1-choice-above-chance`.

**Minor**

5. **README:** "It takes about five minutes on four cores." Cell 127 prints 9.2 min.
6. **Record, finding 1:** "The paper's counts of 481 and 377 neurons include them." The 481 include only four of the five A1 pairs. CRD017c has no pure tone target (cell 3), and removing duplicates gives 477 (cell 21).
7. **Record, `fig2de-bidirectional`:** counts "differ by a few neurons from those of the two claims it depends on". dPEG increases are 52 against 41, and total changes 65 against 57 (cells 33 and 30).
8. **Record, `fig4-a1-no-behavior-correlation`:** "The three A1 sites with two catch stimuli". Cell 3 lists four (CRD016c, CRD017c, CRD018d, CRD019b). Three may be the number with usable catches, but this is not said.
9. **Cell 12 and the last finding (dPEG alignment on deposited files):** both give p = 0.039 over 40 pairs. They omit p = 0.11 over 12 sites (cell 13), the Methods' unit.
10. **Record, README finding:** "its columns are not those the README shows for it". Cell 9 prints the table's columns but not the README's.
11. **Cell 126:** dPEG selectivity is "at the edge of significance with z-scored responses". This fits with pupil correction. Without it, T vs. C against T vs. T has p = 0.2334 (cell 53).

**Omissions worth a clause**

- **Cell 118:** it concludes that shared covariability improves the dPEG prediction. It does not repeat the caveat of cell 115, that the shared variance model is simulated from the data it predicts. The caveat matters more here, where the result goes against the paper.
- **Cell 89:** it does not say that z-scored A1 gives p = 0.049 under the claim's seed (cell 88). The record does.

All other numbers in the conclusions, Summary, README and notes match the printed outputs.

**My round-1 reasons.** The record states them faithfully, close to my wording and with my section B points merged in where relevant. It leaves out the two omissions I noted in the claims file (the reminder target, and that the script's shuffle does not correct the leakage). The substance of both is covered elsewhere. Two statements in the responses cannot be checked from the notebook: the earlier 0.80 match with deposited d-prime, and the agreement to 1e-8 across processors.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, choice leakage | Resolved. With the plane found without the left-out trial, choice probability is 0.564 and 0.577 (cell 85). |
| B2, duplicates in factor analysis | Resolved. p stays at 0.0987 and 0.0522, and the pairs carry little weight on the first factor (cells 91, 93, 103). |
| B3, catch labels | Resolved. My concern did not apply: reminders are stored as REM_ and no trial holds both a target and a catch (cell 3). The recomputed A1 correlation is now 0.368 and still above the null (cell 79). |
| B4, z-scored counts in Figure 2 | Resolved (cells 21, 24, 27, 30). |
| B5, source of the count mismatch | Resolved. |
| B6, "Blocked" label | Resolved. |
| B7, `fig5b.py` combination | Resolved: p = 0.0041 here and 0.00063 on the deposited files. Why there are 69 pairs here and 64 there is not explained. |
| B8, seeds | Resolved by the stated deviation. |
| B9, sample sizes | Resolved: 36 sites and 40 targets are all the files hold. |
| B10, claims file | Nothing left that affects an outcome. |
| Trial start (section C) | Resolved (cell 3). |
| Conflicting readings (section C) | Settled by the quoted rule, except for the claim below. |

**What remains that bears on a conclusion**

1. The outcome of `fig3c-a1-distractor-smaller-than-target` does not follow the record's own rule.
2. The statement that the Figure 3 outcomes do not depend on the catch's pupil correction is wrong for that same claim.
3. The Summary overstates what the code's choices reproduce in the dPEG simulations.
4. The null-model caveat for `fig5cd-dpeg-gain-sufficient` is applied to z-scored responses only.

## 4. Critical findings

One finding is rated `critical`: **number 1, the duplicate units.**

- **Cell named:** `finding-duplicate-units` is cell 6, and it shows the core of the finding.
- **Shown:**
  - There are nine pairs at the nine named sites, five in A1 and four in dPEG.
  - The shared fraction is 0.846 to 0.985 of the smaller unit's spikes. It is at most 0.016 after a 0.5 s shift, and at most 0.069 for other pairs with r > 0.5.
- **Not shown by cell 6:**
  - "Nothing in the files marks them" is asserted and not printed.
  - The sentence about 481 neurons is slightly wrong (section 2, item 6).
- **Wording:** "the same neuron deposited as two" fits most pairs. In JLY023d (20,591 against 47,538 spikes) and CRD010b (916 against 1,469) the larger unit has many spikes the smaller lacks. "One unit's spikes are contained in another's" is safer there.
- **Rating:** `critical` is right. It matches "one unit deposited as two" or a train holding another unit's spikes, and a user would not notice it. It also affects results: leaving the duplicates out moves `fig3f-dpeg-selective-enhancement` from p = 0.0771 to 0.0425 under the claim's seed (cell 50).
- **Versions:** the finding gives no `versions` or `fixed_in`, and cell 0 says there is only one published version.

No other finding is rated `critical`, and I would not raise any. `major` is right for number 2, the deposited factor models: the unit norm is visible in the values, and only analyses that reuse those cached models are affected.
