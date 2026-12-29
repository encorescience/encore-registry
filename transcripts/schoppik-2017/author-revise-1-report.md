I've answered the round-1 report, and the entry re-ran cleanly in 856 s; `tools/entry.py check` gives 0 errors. The record now has 23 claims reproduced, 1 not reproduced and 8 blocked. All 32 results are under `verifications`. Nothing is committed.

**Outcomes changed**
- **`text-ascending-only`:** now not reproduced (was partially reproduced), as the verifier judged. The traces give 27 and 0 against 25 and 2. The `.traces` files hold no extra branch, and the measure does find descending branches added as a test.
- **`fig8d-larger-population-encodes-better`:** still reproduced, but now marked as resting on an assumption.

**Corrected**
- **Tilt direction:** I had nose-up and nose-down swapped. This was the sign conflict the verifier saw. The gains after the lesion are 0.0133 nose-up and 0.0142 nose-down, still within tolerance. The eyes-down sign is now checked on the videos.
- **Vertical movement:** my two earlier measures fail when the eye turns. A new one, exact on made-up movements, gives p = 0.094 and 0.56. The test is still weak, with six fish.

**Added**
- **Tilts and light:** gains that count direction, the longest-flash reading (8 of 12 fish, outside tolerance) and a trial-alignment check that does not support fish 117.
- **MLF correlation:** every choice is now shown, including those that fail.
- **Blocked collateral claim:** images of the 12 sparse fish are now shown. They don't mark nIV, so it stays blocked.
- **Two new minor findings about the dataset:** the tilt order and the sign of the velocity channel, and a README that calls summed images maximum projections.

**Still open for round 2**
- **`fig8c-output-saturates-with-inputs`:** this stays reproduced, on an assumption. I kept the threshold rule from the authors' code as the main reading.
    - Taking the percentile of each neuron's own input, it passes narrowly.
    - Pooling it over all neurons with the cosine profile, it fails, matching the verifier's result.
- **`fig1-labeled-population`:** I kept `data_missing` as the main reason for the block, where the verifier gave `metadata_insufficient`. The notes now name both.

**Not done**
- The raw image stacks were not searched for descending axons in the notebook. I looked at them by eye while preparing, and only cell 8 was ambiguous.
- The repository's own tests were not run, because `pytest` is not installed here.
