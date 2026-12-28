The round 1 revision of `chin-2025-01` is done. No outcome changed: the verifier agreed with all 15 (14 reproduced, 1 partially reproduced). The entry re-ran cleanly with no check errors, and nothing is committed.

**New result: very fast answers**
- **Who gave them:** 10 participants answered some epochs within 0.5 s. All 10 have a mean kappa below 0.1, and the lowest of the other 30 is 0.279. Seven of them are in the 14-person least experienced group.
- **Novice effect:** without them, the gain in kappa with sound is no longer significant (p = 0.219 with 7 participants, against 0.011 with 14).
- **Experience and kappa:** the correlation falls from about 0.51 to 0.20 and is not significant.
- **How I handled it:** the paper keeps everyone, so both claims stay reproduced. The conclusions, notes and README now say this. I raised the short-times finding from `minor` to `major`; round 2 should check that rating.

**Changes for the verifier's points**
- **Staging faster with sound (1, 2, 4, 5):** still partially reproduced.
  - The outcome now states that it rests on the deposited code's reading, assumed for all epochs too.
  - The verifier's mixed pairing is shown: partially reproduced by the median, reproduced by the mean.
  - The tally now counts only the 40 like-for-like combinations.
  - The effect of the 2419 s response is shown.
- **Outlier stand-ins (3):** labelled as this attempt's own, with `i-stage` named as the closer one.
- **Deposited code (6, 7):** the sections relied on are now printed. The scripts compute no correlation, so they don't settle that method.
- **Fast responders (8):** the sensitivity check above.
- **Repeated p-values (9):** the cell stays because its finding needs one, but it now prints only a range.
- **Extra outputs:** I added a table of times per participant, and the test-block medians for the two participants with no practice median.

**Not done**
- **Printed p-values:** the source of p = 0.21 (kappa) and p = 0.65 (time, all epochs) is still unknown.
- **R scripts:** I read them but did not run them.
- **Per-question outlier rule:** it still can't be applied, because the dataset does not identify epochs.
- **Reader questions:** I added none, as the verifier found no misreading in the claims file.
