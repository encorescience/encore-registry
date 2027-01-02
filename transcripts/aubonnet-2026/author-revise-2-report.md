All 44 outcomes stay as they were: 16 reproduced, 2 partially reproduced, 11 not reproduced and 15 blocked. The verifier agreed with every one, and I proposed no changes. The clean re-run passed in 56 minutes and `entry.py check` gives 0 errors.

**Main finding: the text did not match the saved run**
- **Cause:** the notebook had been executed again after the text was written, most likely on a different kind of processor. The ICA amplifies rounding differences, so the network had 75 edges there and 92 in the text.
- **Fix:** `prep.py` now fixes the processor instructions used by OpenBLAS, numba and numpy. With that, the re-run gives the numbers in the text. I checked each conclusion against the new outputs, and the clean run matched my development run on every result line.
- **Earlier run:** the summary now has a table of the main results that differed between the two runs.

**Where I did not follow the verifier's suggestion**
- **Marks kept:** `seed_sensitive` stays on the medicated against unmedicated comparison, and `assumed` stays on `dynamic-no-other-correlation-whole-group`. The new outputs show the basis for both.
- **`measured` values kept:** those for the network and the principal components stay as they were, because the notebook now prints them.
- **Coverage:** it differs between groups in no reading of this run (smallest p = 0.080). The p = 0.038 the verifier saw is listed in the summary as belonging to the earlier run.

**Added or corrected**
- **New plots:**
  - laterality of the states
  - every blocked correlation in all five states
  - the CV of path length by group and state
- **Redrawn plots:**
  - IQ on its own axis
  - the noise curves
  - simulated sources for both datasets
  - the choice of k with and without reversing the criteria
- **New outputs:**
  - the smallest p for coverage and occurrence in every reading
  - the number of differences under each seed
  - the flat-channel rule
  - the check that stopping weaker restarts early loses nothing
- **Text:** I corrected the reasoning for five states and the README, and removed two mentions of tests that no output shows.
- **Record:** round 2 is recorded for all 44 claims. No finding is rated `critical`, so there was none to review, and there was no question for a reader.

**Not done**
- The fixed setting was not tried on a processor with AVX-512, and ONNX Runtime, which runs ICLabel, cannot be fixed this way. A small difference on another machine is still possible.
- `entry.yaml` says 57 minutes where the notebook prints 56. Changing it would force another full run.
