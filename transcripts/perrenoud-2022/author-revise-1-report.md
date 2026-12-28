The round-1 revision is done, and one outcome changed. The record now has 21 claims reproduced, 7 partially reproduced and none blocked (it was 22 and 6). `entry.py all` passes with 0 errors, and the notebook runs in 156 s. The round is recorded under `verifications`; nothing is committed.

## Outcomes
- **`fig3e-correlational-structure`: reproduced → partially reproduced, resting on an assumption.** The verifier had agreed with "reproduced", so round 2 should look at this one.
  - **Cause:** in hilar cluster 1 (7 cells), many permutations give exactly the observed value, and rounding was deciding which ones counted.
  - **As the criterion and the paper's code word it** (values above the observed): p = 0.041, and below 0.05 under all five seeds, so the claimed absence fails.
  - **With ties counted, the usual convention:** p = 0.067, and the claim would hold. Both are shown, with a question for the paper's authors.
- **`fig2e-scrambling`: kept as reproduced, disagreement recorded.** The verifier would say partially reproduced. The protocol takes the outcome under the claim's own seed, which meets the criterion. In 100 further runs, 49 gave the paper's marker set, and CCK sits on the threshold.

## Added or corrected
- **Workbook reading:** all 2,304 cells of the workbook's own sum and mean blocks match the loaded tables. Its overall percentages are the ones the paper prints.
- **PV:** the six unused tables hold densities, not counts. Neither adding them nor leaving out any one mouse brings the fractions to 43% and 22%.
- **Fig 4C:** the PV result that fails the claim is weak evidence. By chance, one of the eight tests falls below 0.05 in 24% of draws.
- **Fig 4D and Fig 5:** the paper's resampling tests often find differences between cortical cells and other cortical cells (28% of splits for the angle, 41 to 100% for the distances). A test on shuffled labels still supports the claims, except NOS1, which is borderline (p = 0.050).
- **Partial outcomes:** the notes for five claims now say that their criteria define no partial level, and that a strict reading gives not reproduced.
- **Findings:** four new ones (15 to 18), and findings 4 and 11 are extended. Finding 4 now includes a reversed column in NOS1 slice br3_r.
- **Question for a reader:** the author list in the claims file's opening comment looks wrong. The claims file itself is unchanged.

## Not done
- **Matlab:** the original scripts were not run, so how the paper's own run counted the ties is unknown.
- **Figure-only content:** it was not compared, because the text gives no numbers for it.
- **Critical findings:** no review is recorded, as that belongs to round 2.
- **Files under `tools/`:** five were already modified before this run, and I left them alone.
