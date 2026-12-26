**Round 3 verification: Volfart et al. (2020), DRYAD:m8t391m version 55448**

The claims file has 39 claims. The attempt record gives 26 reproduced, 4 partially reproduced, 0 not reproduced and 9 blocked. One outcome carries a `proposed` change. If it is accepted, the counts become 26, 3, 1 and 9.

| Claim | Current outcome | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|---|
| `exp2-roi-noise-equal` | partially_reproduced | not_reproduced | Yes, resting on the assumed noise reading (`assumed: true` stays) | None | The criterion needs p of at least 0.05 in all three conditions under test (a). With noise around 0.571 Hz alone, all four versions fail in Face Only (p = 0.006 to 0.043) and Name Only (p = 0.009 to 0.043) (cell 52). The criterion defines no partial outcome. |

## Checks

**1. The numbers derive from the data.**
- Cell 1 builds the Experiment 2a array from the deposited files. Cell 29 defines the noise measure, and cell 52 applies it to the five left and five right electrodes the claims file lists.
- The code takes the sample SD of 22 bins around bin 34 (0.571 Hz). These bins do not reach the second harmonic at bin 68. I found no hard-coded result.
- The p-values and percentages in the proposal match cell 52. The right ROI is higher by 10 to 16% in Face Only and 10 to 20% in Name Only.
- I worked from the code and printed outputs. I did not download the data or re-run the notebook.

**2. The criterion is applied as written.**
- Test (a), the one-way ANOVA between electrodes, decides. The paired test (b) is only shown.
- Several other absence claims in the file do define a partial outcome when only some of the tests hold. This one does not, so "partially reproduced" had no basis in the criterion. I used that label in rounds 1 and 2 as my own judgement, and I withdraw it.
- The failure is not only a matter of testing three conditions. Multiplying the smallest p of each version by three still gives 0.018 to about 0.04. The criterion does not ask for this correction.
- Under test (b), each of the four versions also has at least one condition below 0.05.

**3. The choice of reading was not made to reach the result, but it was made after the results were known.**
- The first version adopted the summed chunk, which gave "reproduced". The author changed to 0.571 Hz alone after my round-1 report, when all eight readings were already printed. The record discloses this history.
- The change follows the paper's wording for Experiment 1: "the bins surrounding the identity-oddball frequency, i.e., 22 bins". It moves the outcome away from agreement with the paper.
- The outcome is the same for both sets of bins and both orders of averaging.

**4. The outcome depends on that reading.** With the chunk summed over six harmonics, three of four versions would give "reproduced", and the fourth fails only in Name Only (p = 0.046). The proposal says this.

## Corrections to the text

None of these changes my answer.

1. **Evidence for the other reading is understated (record notes, cell 53).**
   - Both say that no reading gives the printed range of 0.30 to 0.98. That is correct for the two endpoints.
   - They do not say that the summed chunk comes closer in Experiment 2a. In the grand average with bins 1 to 11, all three p-values (0.406 to 0.478) lie inside the printed range. With bins 2 to 12 they are 0.181 to 0.971.
   - This should be stated beside the Experiment 1 comparison, since it points the other way.
2. **The Experiment 1 comparison is weak support (record notes, cell 53).**
   - The nearest F, 0.912 against the printed 0.935, comes from one version only: participant means with bins 1 to 11. The other three versions at 0.571 Hz give 1.660, 0.535 and 0.842 (cell 29).
   - The record adopts bins 2 to 12 for two Z-score claims. With those bins the same participant-mean version gives 0.535.
   - The wording of the paper is the better reason for the choice and should carry it.
3. **Cell 53 misstates my reason.** It says the partial label "was used, and the verifier agreed, because the absence holds in one condition of three". I called it a judgement and did not give that reason.
4. **Text to update if the change is accepted.** Cell 53, the summary table in cell 66, the README row and the record notes still give "partially reproduced" with a change proposed.

**Claims file.** I found no misreading of the paper for this claim. The quote and the p range match the text. The file correctly says that the test is not named and that test (a) is chosen by analogy with Experiment 1.

## What I could not check

- **The protocol.** `docs/protocol.md` was not in my materials. I could not confirm the rule the proposal cites, that a claim of absence is not reproduced when the test finds the effect. My agreement rests on the criterion alone.
- **The authors' noise measure.** The paper does not say whether the Experiment 2a noise was taken on the summed harmonics or around 0.571 Hz, per participant or in the grand average, or with which test. The record already asks the authors this, and their answer could change the outcome.
