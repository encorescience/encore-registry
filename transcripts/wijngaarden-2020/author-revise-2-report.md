The round-2 revision is done: no recorded outcome changed, and I propose one change for round 3 to review. The entry re-ran cleanly with 0 errors, and I checked the changed conclusions against the new outputs. Nothing is committed.

## Outcomes
The verifier agreed with 69 of the 71 outcomes and disputed two:

- **`fig4i-hemispheric-bias`: recorded outcome kept at partially reproduced, change to blocked (`metadata_insufficient`) proposed.**
  - The verifier would give not reproduced. Applied as written, the criterion does fail on the axis I had assumed: exactly 33 of 66 left-hemisphere cells are contralateral.
  - The file doesn't say which angle each map row stands for. Across 16 possible readings, 1 gives reproduced, 3 partially reproduced and 12 not reproduced.
  - The Methods suggest which row is straight ahead, but not whether angles run left or right. That alone flips the bias from contralateral to ipsilateral.
- **`fig1g-rate-not-different`: kept as reproduced, resting on an assumption, with the disagreement recorded.**
  - The verifier would give not reproduced unless the 0.5 Hz cut-off, applied to the mean rate over the regular recordings, said otherwise. I ran that reading and it gives p = 0.119, so the outcome stands.
  - It is fragile: applying the cut-off in each regular recording gives p = 0.003, and the paper doesn't rule that out.

## Added or corrected
- **`fig1e-border-cell-fraction`:** the paper's counts now sit beside each reading of the seven days without a `spatialCorr`. The evidence against my choice of reading is stated.
- **`figs1-2c-border-score-misses-cells`:** the split between rats is shown. One weighting that the paper doesn't describe reaches 50.5%, just over the one-half limit; every reading named in the criterion stays below it.
- **`fig4g-border-cells-keep-direction`:** I added a stricter test on the six days when both middle recordings turn (p = 0.11, n = 16).
- **Wording:** I corrected the overstated sentences the verifier listed, including the claim that the drop-edge sessions couldn't be narrowed down. The affected findings, README and round-1 responses are updated too.
- **Question for a reader:** `questions/wijngaarden-2020.yaml` asks about the Methods sentence on regular sessions that the `fig1e` criterion leaves out.

## Not done
- **Critical findings:** none are rated critical, so there was nothing to record for that review.
- **Open choices:** which recordings were regular on the seven days, how the 0.5 Hz cut-off was applied, and the map axes can only be settled by the paper's authors. The notes put these questions to them.
