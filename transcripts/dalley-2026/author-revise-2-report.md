# Round 2 revision of `dalley-2026-01`

**No outcome changed, and I proposed no change.** The verifier agreed with all 101 outcomes: 47 reproduced, 10 partially reproduced, 11 not reproduced and 33 blocked. I re-ran the entry; both notebooks ran without errors (46 and 12 minutes) and the entry check gives 0 errors.

## New in this round
- **Every file names its cell.** The attempt had said only 30 of 163 files do. Printing the metadata fields, as the report asked, showed that the other 133 name it in a path in the acquisition log.
    - The name is that of the matched cell in all 163 files; two of the names have an extra zero. The link is now confirmed directly.
    - I rewrote finding 2, which had said cells could be matched only by a rule found from the numbers. I kept it `major`; the verifier rated the old wording.
- **One variant result is not stable.** `fig5h-l5-firing-features` under the sweep quality criteria can come out not reproduced or partially reproduced, depending on floating-point rounding. Rounding the features moved none of the deciding outcomes. I did not run that check for the three claims on d'.

## Corrected
- **Unsupported sentences:** all eight are fixed, across the notebook, README and record.
- **Omissions:** the conclusions now include the ones the report listed, such as `figs5g-l23-widest-range` also depending on the feature definitions.
- **Rule for tested or blocked:** it now says which parts were adopted after results were seen, that a missing comparison group does not block a claim, and why `fig1c-supertype-coverage` is treated differently.
- **`fig6f-l6-passive-types`:** no longer marked as resting on an assumption, because the claim fails on input resistance.
- **Round 1 record:** I restored the reasons that had been left out.

## Added
- A table of outcomes under each version of the features.
- The dataset's description, the metadata fields of all files, and what the NEMO page says about downloads.
- The L5 ET input resistance values behind finding 10.

## Not done
- **Table S2** was not supplied, so the test behind `res-morphology-no-covariate-effect` still comes from the paper's code.
- **Leaving out each donor** was not run for the d' claims; the text now says so.
- **Example sweeps** are still shown for three cells only, which the verifier called partly sufficient.
- **The question on `fig2f-l6it-slowest`** was already filed and waits for a reader. The report raised no new misreading of the paper.
