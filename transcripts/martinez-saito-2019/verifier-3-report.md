# Round 3 report

The attempt record has 32 outcomes for the 32 claims, and one carries a `proposed` entry: `fig4b-pbv-ppc`. "im" is `imaging.ipynb` and "bm" is `behaviour_and_models.ipynb`; cell indices count from 0. I read the printed outputs and code and did not re-run anything.

| Claim | Proposed outcome | Agree? | Your outcome if different | Reason |
|---|---|---|---|---|
| `fig4b-pbv-ppc` (recorded `not_reproduced`) | `reproduced` | Yes, by the letter of the criterion only | – | Under M1, P3, sign (b) and T2, one voxel in the left SPL label passes: T 3.56 at (−18, −66, 60), threshold 3.43 (im 50). These are all listed readings, and the criterion needs a cluster under only one. As evidence for the paper's finding it is close to nothing. |

## Checks on `fig4b-pbv-ppc`

**1. The numbers derive from the data**
- im 50 tests the `CH_PBV` beta of the main GLM, which `analyse()` builds from each subject's own bids and the fitted model.
- The threshold is one-sided p < 0.001 with 26 df. The sign is flipped for the preferred bid (PB), which is correct because PBV = 10 − PB.
- im 84 counts the voxel again through separate code and also gives 1.
- The 35 mm distance to the paper's peak is right (35.06).

**2. The deciding choices were not made to reach the result**
- **Readings:** M1, P3, sign (b) and T2 are all in the claims file, which was written without looking at the data.
- **Clock correction:** the voxel passes only with this correction, which was added after round 1. On the log's own times T is 2.91.
  - The correction has independent grounds. The pulse interval is 2.2773 s against a TR of 2.28 s in three sessions (im 20), and the hand-area timing in sub-21 and sub-22 supports it (im 25, 26).
  - It was not made for this claim: the round-2 text still said that no voxel passed.
- **Readout time:** −30 ms is assumed. im 10 settles its sign but not its size. Without unwarping, T at the voxel is 2.68 and the label maximum is 3.28. No other readout time was tested on this claim.
- **Learning rate:** I withdraw my round-2 view that the outcome depends on the fitted alpha.
  - The voxel passes at all five other values from 0.50 to 0.61, with T 3.55 to 3.57 (im 50, 84).
  - 0.529 is among them, and BIC over that range is 68.45 to 68.58 (bm 43).
  - Not marking the outcome `seed_sensitive` is right.

**3. The criterion is applied as written**
- It asks for "a cluster … in the left superior parietal lobule" under one reading. The region rule needs only voxels inside the label, and distance to the peak does not decide.
- T2 has no extent threshold, so one voxel counts. `fig6a-accepted-bid-adjustment` is credited in the same way (im 78).
- The criterion has no partial outcome, so the choice is between `reproduced` and `not_reproduced`.

**How weak the support is**
- Of the eight combinations of M1/M2, P3/P4 and sign, one passes, and only under T2. None passes T1.
- The run without orthogonalization also passes, but it spans the same model space and is not independent support.
- The voxel is absent under P4 (3.22), under M2 (label maximum 2.62) and with onsets one volume early (1.65).
- One voxel among 563 in the label, across two signs and several readings, is compatible with chance.
- The boxcar result (13 left voxels with the sign of Table 2, T up to 4.50) is a variant. It rightly does not decide.

## Corrections needed if the change is adopted

1. **The sign of T at the paper's peak is missing.** The record's notes and im 51 give T 0.73 there while discussing the preferred-bid voxel. The helper `at` (im 35) tests the positive PBV direction, so 0.73 is for PBV. For the preferred bid, the reading that passes, T there is **−0.73**. At the paper's own location the effect therefore runs slightly the other way.
2. **Set `assumed: true` on this outcome.** The new outcome depends on the assumed readout time, because the voxel is lost without unwarping. The other imaging claims were left unflagged because their outcomes do not change without unwarping. That no longer holds here.
3. **Narrow "does not depend on the model fit".** It holds for alpha under M1. It does not hold for the update rule, since M2 fails.
4. **Update the text on the log's clock.** The README says the log's own times "give the same outcomes", and im 85 says so with an exception for this voxel. After the change, this claim's outcome would differ on the log's clock, and both should say that.
5. **Update the outcome wherever it is stated.** This covers im 51, the im 87 table, the README row and the notes. The README row should keep a qualifier, for example "Reproduced by the letter, on a single voxel; opposite sign to Table 2 (assumption)".
6. **Drop or soften the explanation of the earlier 3.29.** The round-2 response links it to the 3.28 found without unwarping. No output shows where 3.29 came from.

## The claims file against the paper

I found no misreading in this claim. Two choices are generous, and the outcome depends on both:
- **Sign:** Table 2 names the contrast `CHOICE_PBV`, and the Methods define PBV as 10 − PB. Taken literally, that supports sign (a), under which nothing passes on the left (largest T 1.94). The Results and the Figure 4 legend speak of modulation by "the preferred bid", so leaving the sign open is defensible.
- **Extent:** the Methods set an extent of 10 voxels. T2 was added because some tabled clusters have 5 to 9 voxels. The paper's cluster for this claim has 15 and meets T1, so T2 was not needed to accommodate it. The file still applies T2 to this claim, and I followed it as written.
