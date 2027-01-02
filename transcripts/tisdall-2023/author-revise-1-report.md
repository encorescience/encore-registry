## Round 1 revision: `tisdall-2023-01`

**No outcome changed.** The record still has 26 reproduced, 11 partially reproduced, 2 not reproduced and 0 blocked, and the verifier agreed with all 39. The entry was re-run clean: both notebooks pass (54 and 55 minutes), the check reports 0 errors, and the printed outcomes match the record.

**Outcomes now marked as sensitive to the registration seed.** Under a second seed, 23 of the 25 imaging outcomes stay the same and two would become not reproduced. I kept the first-seed outcomes, as the protocol says.

| Claim | First seed | Second seed |
|---|---|---|
| `table1-permutation` | p = 0.044 | p = 0.052 |
| `fig6-age-mpfc-delay` | 2 of 32 | 0 of 32 |

**Added in reply to the report**
- **Seed (B3):** a second notebook, `registration_seed.ipynb`, repeats the images of the paper's 175 participants and every imaging claim under the second seed. Both voxelwise absence claims (4 voxels each) and `fig5-dd-contrasts-separate` (12 of 16) hold.
- **Sub-013 rule and mask (B1, B2):** every imaging claim is judged again with the rule off, without sub-013, and with the 0.8 mask.
  - The rule decides only the thalamus claim: p = 0.0497 with it off, 0.051 with it on, and 0.055 without sub-013.
  - The 0.8 mask turns three outcomes to not reproduced: thalamus, `fig5-average-and-parametric-similar` and `fig6-age-mpfc-delay`. The text now says they are conditional on the mask.
- **Permutation test (B4):** it now runs under all 192 combinations of readings. p is below 0.05 in all 96 with the main mask and in 91 of 96 with the 0.8 mask.
- **Alignment (B6):** there are overlays for sub-013 and the largest shifts, a sheet of all participants, and a likeness measure. The large shifts line up. Signal loss weakens the accumbens effect, but most of the gap to the paper stays unexplained.
- **B1c (B7):** its age-effect counts are shown. Two match the paper's counts, but it does not close the gap in MPFC.
- **Event timing (B10):** a check on visual cortex supports the stored times in delay discounting. In the BART the timing is still only loosely confirmed.

**Corrected**
- **Stale numbers:** many conclusions quoted numbers that differed slightly from the executed copy, most likely because it ran on another type of processor. I fixed the processor instructions the code uses, but could not test that on a second machine.
- **`table1-significant-effects` (B5):** the text now says the deciding readings meet neither count.
- **E1 scoring gap (B9):** this is now a question for a reader in `questions/tisdall-2023.yaml`.

**Not done**
- **Three more registration seeds:** each needs about 50 minutes.
- **SPM12 comparison:** SPM12 needs MATLAB, so how much of the gap comes from replacing it is still unknown.
