The round 2 revision is done. No outcome changed, one change is proposed for a third round, and nothing is committed. The entry checks give 0 errors and the full re-run passed. All earlier results came out the same as before.

## Outcomes
- **`text-ascending-only`** stays `not_reproduced`, with a proposed change to `blocked` (`metadata_insufficient`).
  - I examined the raw image stacks of the 25 traced cells that have one. The verifier's candidate at cell 26 crosses that cell's axon 34 µm away in depth and leads to another soma, so it is not a branch of cell 26.
  - Cell 15 does have a caudal branch that was never traced. Fibres near cells 4, 16 and 18/19 have no clear owner, and cells 24 and 25 have no raw stack.
  - The traces therefore don't count against the paper, but the images can't confirm its 25 and 2 either.
- **`fig7d-sparse-activation`** is now marked `assumed: true`, because the outcome depends on using the 100 ms flash.

## Added
- **New findings:**
  - The trace of cell 17 holds exact copies of 13 of cell 16's 14 paths. I rated this critical, as the verifier would.
  - The raw stacks of cells 24 and 25 are missing (minor).
- **Raised severity:** finding 9 (which two neurons also descend is not recorded) goes from minor to major.
- **Verification record:** round 2 is entered for all 32 claims and for critical findings 1 and 2.
- **Question for a reader:** `questions/schoppik-2017.yaml` asks about the wording of the model threshold in the claims file.

## Corrected
- **Vertical movement:** five of six fish move down, not four, and only four fish show a visible response.
- **Basal activity:** three fits are not reproduced, not one.
- **MLF brightness:** time zero at the trial start is now listed as a deviation, and the range of rho is corrected.
- **Findings 1, 2 and 13:** narrowed to what the outputs show.
- **Lesion archive:** all 415 sets of identical files lie within single image folders, so they don't bear on finding 5.
- **Smaller points:** I also fixed the fish 120/123 wording, the nIV visibility statement, the "literal" label, the finding 20 tag and the runtime.

## Not done
- **Cell 1's second axon file** is drawn and described but not laid on its trace, because it has its own coordinates.
- **Ownership of the unclear fibres** can't be settled from these images. The reading of the stacks is partly by eye, with a measure and limit of my own, and the record says so.
- **The new critical finding** has not been reviewed as a recorded finding. It comes from the verifier's own report.
- **Run time** is 16 to 22 minutes, still above the 10-minute aim. Streaming takes about 4 to 5 minutes of that, and most of the rest is the model simulations.
