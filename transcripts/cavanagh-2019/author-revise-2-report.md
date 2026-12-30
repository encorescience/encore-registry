The round 2 revision is finished. No outcome changed and none is proposed for change, so a third round isn't needed: 24 claims are reproduced, 2 partially reproduced, 2 not reproduced and 22 blocked. The final run passed in 58 minutes and the entry's checks give 0 errors. Nothing is committed.

## Why the text did not match the outputs
The verifier was right that the EEG numbers in the text came from a different run. The ICA amplifies small rounding differences between processors, which is the likely cause. On this machine the FRN-PE correlation with anxiety shifted slightly depending on which processor instructions the math libraries used.

The notebook now holds those libraries to one common instruction set (AVX2). The new run prints the same results as the copy the verifier reviewed; only timings and the outputs I added differ.

## Corrected
- **EEG text:** the EEG conclusions, notes, `measured` values, findings 7 and 10 and the round 1 replies now carry this run's numbers, including the six sentences the verifier found false.
- **`eeg-pe-coupling-no-group-difference`:** the text now says that removing only the blink-map component gives a significant group difference (p = 0.032 and 0.045). The outcome is marked as resting on an assumption and no longer as seed-sensitive.
- **`frn-pe-go-not-nogo`:** also marked as resting on an assumption. With the re-referencing order in the authors' code, five of ten variants would reproduce the claim.
- **Blink-component assumption:** it now says, claim by claim, which component rules change the outcome.
- **Finding 1 (swapped response key labels):** lowered from `critical` to `major`, as the verifier advised, because other files in the dataset show the correct mapping.

## Added outputs
- The lines in the authors' code and `Triggers.docx` that give the correct key mapping.
- The HTTP 401 answer from the paper's other data folder.
- The channel types and `sex` levels behind finding 5.

The text also now says that runica was run only on the DEP group, so the group tests in that column mix two algorithms.

## Not done, and why
- **Questions for a reader:** none, since the verifier found no misreading of the paper.
- **sLORETA claims:** still blocked as `not_runnable`, which the verifier accepted.
- **Run time:** not reduced. Most of it is the ICA, and changing that would change the verified numbers. The verifier's copy took 74 minutes against the 80-minute limit, so a slow machine could come close to it.
