The round 1 revision of `capurro-2026-01` is finished, and two outcomes changed. The clean run passed in 338 s, `entry.py check` gives 0 errors, and nothing is committed. The 57 claims are now 8 reproduced, 3 partially reproduced, 1 not reproduced and 45 blocked.

## Outcomes that changed

| Claim | Before | Now | Why |
|---|---|---|---|
| `ds2-shorter-trains` | reproduced | not reproduced | The test of trains of length 2 fails with the cleaner channel (p = 0.34 and 0.52), though the means go the claimed way. |
| `isolated-consecutive-morphology` | blocked | partially reproduced | All 51 elderly adults are public, and the five waveform differences hold in them under every reading. |

- **Rule for dataset 2:** one choice now decides all claims of a dataset, as the second night already did for dataset 3. For dataset 2 it is the cleaner of C3 and C4 per recording, because the paper chose the channel per recording by eye.
- **Letter of the claims file:** it accepts any one reading, which would make `ds2-shorter-trains` reproduced (C3 for all) and `ds3-isolated-higher` reproduced (first night). The record says so next to both outcomes. Round 2 should look at this choice first.
- **Artifacts in C3:** they do not explain the length 2 result, contrary to what the verifier suspected. Without the noisy recordings, length 2 stays significant (p = 0.016 and 0.024) and only length 7 fails.

## Corrected
- **My error in the sleep stages:** dataset 1 epochs marked as artifacts were dropped before stage minutes were counted. Elderly stage minutes now equal the paper's to within rounding, and awakenings go from 11.3 to 11.8 (paper 13.5).
- **Band power finding:** it no longer blames a missing bin width. The ratio of the paper's value to ours differs by stage (15.7, 5.8 and 22.3).
- **Text:** I fixed the mislabelled confidence intervals and the incomplete statement on Forcato et al. 2020.

## Added
- **SC458:** the raw trace and spectrum of the odd run, which looks like an artifact. Without it, the dataset 3 regression nearly matches the paper.
- **Tables:** per-subject density, consecutive proportion and train counts for every reading, plus trains of over 11 slow oscillations by recording.
- **Tests and versions:** the group test with an intercept per person, and the installed YASA and MNE versions.
- **Verification record:** round 1 is recorded for all 57 claims. I marked one disagreement, on `isolated-consecutive-morphology`. The verifier listed it as blocked but said it was blocked too broadly.

## Not done
- **Check against R:** the beta and Dirichlet regressions are still not compared with glmmTMB or DirichletReg, because R is not available here.
- **Remaining mismatches:** elderly awakenings, band power and the randomized results still differ from the paper without an explanation. The notebook summary lists them.
- **Block reason:** I kept `dataset_missing` where the verifier wrote `data_missing`, because a whole part of one of the paper's datasets is not public.
- **Reader questions:** none, as the verifier found no misreading in the claims file.
- **Critical findings:** none are rated critical, so round 2 has none to review.
