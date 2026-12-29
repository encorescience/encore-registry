The round-2 revision of `jernigan-2026-02` is finished. The entry re-ran cleanly from a fresh environment, and its checks report 0 errors. Two consecutive full runs gave the same numbers. Nothing is committed.

## Outcomes
No outcome changed: 11 reproduced, 10 partially reproduced, 9 not reproduced and 15 blocked.

**One change is proposed for round 3: `fig4d-scramble-si-declines`, from partially reproduced to reproduced.** I agree with the verifier that I had asked for "below both" in every later bin, which neither the criterion nor the paper does. Both parts of the criterion hold:
- **Lower selectivity:** the scramble index is below both others (p < 1e-6), with cells pooled and with cell as a random effect.
- **Curve:** the scramble curve falls below both in the first bin after its peak and stays there to 540 ms.

## Added
- **`lmm-face-population` depends on two doubtful cells (new).** Without cells 394 and 412, F is 2.288. That is just outside tolerance, though still significant (p = 9.8e-05). The outcome stands under the recorded link rule, and the notes now say so.
- **`fig5d` is weak evidence.** With trials shuffled so that no cell has a face preference, the criterion is still met 87 to 90% of the time.
- **Mistyped scrambles are settled.** The scrambles named `face_659_side_edit` match `face_649_side_edit` by colour, in all 17 set 1 files by name and in one file by image. Using them does not change the Mantel result.
- **`figs5` holds in set 1 because of one wasp.** Without wasp 3, the last quarter of the shank has 7 selective units and the second has 9.
- **Other outputs:**
  - the p-value of every subsampling draw
  - the three significant wasp 3 Mantel tests
  - what happened to the two missing wasp cells
  - cells showing three minor data findings
  - the remaining wasp cell claims repeated without the doubtful links

## Corrected
- Every sentence the verifier listed as wrong, unsupported or overstated is fixed.
- `figs5-tip-of-shank` is now marked as resting on an assumption, and `wasp-cell-count` now states its own.
- Two of my round-1 responses said too much and are corrected.
- The width of the depth bins (200 µm, not "about 250") is added to the existing question for a reader.

## Not done
- **`figs4` recordings:** I did not ask a reader about "one wasp cell" against the four recordings in the files. The claims file follows the paper there; it is the files that differ.
- **Image comparison:** it still covers 3 of the 30 faces, and the text now calls it a sample.
- **Critical findings:** none is rated critical, so the round has no review of findings to record.
- **Runtime:** the last run took 12 minutes because the download was slow; the one before took 9, which is what the README says.
