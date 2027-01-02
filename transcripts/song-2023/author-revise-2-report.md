# Round 2 revision: `song-2023-01`

## Outcomes
**No outcome changed, and none is proposed.** The record still has 26 reproduced, 1 partially reproduced, 3 not reproduced and 0 blocked; 12 rest on an assumption. The verifier now agrees with all 30, including the two it disputed in round 1, so I removed the sentences about that disagreement.

## Main correction: written numbers against the delivered run
The mismatches came from the type of processor. With the calculations limited to one instruction set (AVX2), this machine prints the numbers as they were written. `song.py` now sets this on every machine. I had only this one processor type to test on.

The clean run passed in 53 minutes and the entry check gives 0 errors. A script found every number in the conclusions in the printed outputs, apart from a citation year.

## Added or corrected
- **Code's outlier rule:** a new table gives the outcome of all 25 claims that leave trials out, under both rules. None differs. The closest is the overlap of the context regions, at 47.7% against a cut-off of one half.
- **BOLD against rotation speed:** the test is now also run only where the images cover the brain (one-sided p 0.764 at -90 and 0.273 at +90). The outcome is the same, and the possible dilution is stated.
- **Cerebellum:** the round 1 response and the conclusion now give the right counts. 18 voxels pass with 50,000 permutations, 8 of them more than 2 mm and 2 more than 4 mm from the occipital lobe.
- **Day 1 screen:** cursor positions beyond the implied screens occur almost only in the rotation contexts. They fit a mouse movement turned by 90 degrees.
- **Slice spacing:** now read for all 23 participants.
- **Wording:** "none of the variants run" replaces the broader claim. The weak-region caveat, the README caution on held-out blocks and the contradictory BOLD voxel count are also fixed.
- **Plots:**
  - Five are new: sub-16's blocks, cursor range, long trials, direction shares and the simulation.
  - The misleading or unreadable ones are redrawn, and labels and titles are corrected.
  - I looked at each one in a development run of the same code.

Round 2 is recorded under `verifications` for all 30 claims.

## Not done
- **Region labels against the paper's figures:** the figures are not available here.
- **Questions for a reader:** none, as the verifier found no misreading in the claims file.
- **Critical findings:** none to record, as no finding is rated critical.
- **Temporary files:** deleting my working files was blocked by a permission rule, so about 1.5 GB remains in `/tmp/claude-1001`, outside the repository.
