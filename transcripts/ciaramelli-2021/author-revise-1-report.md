**No outcome changed in the round-1 revision.** The verifier agreed with all 20: 17 reproduced, 1 partially reproduced (`r2-condition`) and 2 blocked (`eft-ability-italy`, `eft-ability-canada`). The re-run passed in 40 s, and the entry's checks give 0 errors. Nothing is committed.

## Corrected
- **`r2-condition`:** the conclusion now says the outcome is decided on the seven-point fits. Adding the point (0, 1) and setting negative R² to 0 was found by matching the deposited column. It is not in the paper or the criterion, so it does not raise the outcome.
- **`lesion-overlap`:** the conclusion now opens by saying "left-lateralized in 2" is not reproduced, because P5 is only on the left and P3 only on the right. It also says that stricter definitions of "bilateral" would miss the criterion, and that BA 25 reaches the same overlap as BA 32, in 2 voxels.
- **`sample-matching`:** the notes now say the decade-coded ages do not settle the age test. With ages drawn at random within their decades, p is 0.05 or more in 68 to 71% of draws. The outcome rests on the test on the codes (p = 0.057).

## Added
- **Delays in weeks:** they are now run for every R² reading and match the verifier's numbers. The deposited R² values follow average months (149 of 212 within 0.0001), not weeks (41).
- **Site control:** Fisher tests on least squares means show the same pattern (p = 1.5e-08 in controls, 0.663 in patients).
- **Requested outputs:**
  - The README is printed in full, with the sheet sizes (`Sheet1` is empty) and each patient's lesion label.
  - Both affines are printed and are equal.
  - Mirrored lesion volumes do not equal the paper's, which supports the deposited orientation.
- **Reader questions:** there are three in `questions/ciaramelli-2021.yaml`. They cover the Fisher error term, the untested "left-lateralized in 2", and two errors in the claims file's opening comment.
- **Round 1 record:** it is under `verifications`. No finding is rated `critical`, so there were none to review.

## Not done
- **Age t-test from Table 1:** I did not add it, because it would use only the paper's printed numbers and the notebook must compute results from the data. The random-age check stands in for it.
- **Data not deposited:** exact control ages, the six choices behind each subjective value and the cue-word scores are not in the dataset.
- **One denied command:** a combined command to fix a quote in the questions file and re-check everything was refused permission. I made the fix with the edit tool and ran the entry's checks separately. A scripted recount of the outcomes in that command did not run.

The changes under `tools/` were there before this run, and I did not touch them.
