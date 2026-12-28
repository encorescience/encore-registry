The round-2 revision is finished. No outcome changed and none is proposed for change, so the tally stays at 15 reproduced, 11 partially reproduced, 3 not reproduced and 7 blocked. The final clean run passed in 41 minutes, and the entry check gives 0 errors. The numbers the notebook already printed are unchanged, and I checked the reworded conclusions against the new output.

## Disagreement kept
**`ed4-trial-history-predicts-slope`** stays partially reproduced; the verifier would say not reproduced.
- **The effect is present but weaker than claimed.** 13 of 23 sessions pass, below the tolerance. The correlation is still negative across sessions (p = 0.0011) and across the ten mice (p = 0.037), under all five seeds.
- **My earlier chance level was too low.** With slow drifts kept, about 10% of sessions pass by chance, not 5%.
- **Three sessions have the opposite sign.** They are now named; drift alone gives about as many.
- **Why the other two misses are not partial:** the record now explains this for `ed2-temporal-scaling-cells` and `fig5e-inhibition-efficacy`.

## Added
- **`ed11-rewind-direction`:** new controls agree with the verifier that the measure cannot tell a rewind from a partial fall in rate. Both missing caveats are now in the conclusion.
- **Finding 1 (critical):** the verifier agreed with the rating. All 370 duplicated units now match over their whole spike trains, not only the first 200 spikes.
- **Light timing:** the timing in the bilateral D1-SPN sessions was inferred before; the ALM spikes now show it.

## Corrected
- **`fig4jm-str-during-alm-silencing`** is now marked as depending on the seed.
- **`ed2l-trial-history-encoding`** now says it counts both signs while `ed2k-iti-predicts-lick` counts one, and gives the one-sided shares.
- **Unsupported sentences:** I corrected each one the verifier quoted. That includes withdrawing my claim that the unit rule was fixed before the cell-type shares were computed.
- **Questions for a reader:** there is a new one on `ed11-rewind-direction`, and the one on `str-cell-types` now also covers the "Neuropixels" label. The claims file is untouched.

## Not done
- The paper's 19 simultaneous sessions still can't be identified, because the files don't flag them.
- The MATLAB models were not run, as MATLAB is not available here.

**Before committing:** an empty `.claude/.cc-writes` folder appeared in `entries/yang-2025-integrator/` during this session. It looks like a leftover from the sandbox, so I left it alone; it holds no files and should not be committed.
