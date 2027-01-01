Round 1 is answered: one outcome changed, the outputs the verifier asked for are added, and the entry passes `entry.py all` from a clean environment. The conclusions match the new numbers. The record now stands at 27 reproduced, 1 partially reproduced, 3 not reproduced and 0 blocked, with nothing committed.

## Outcome changed
`fig5-g-global-efficiency` goes from reproduced to **partially reproduced**, as the verifier proposed.
- **Seeds:** under this seed the claim still meets its criterion (r = -0.63). Under the four other seeds r falls outside the margin.
- **Ceiling:** 24 of 36 subjects have their best G at the upper limit of the paper's range. When G may go up to 4.45 or 6, the link is gone (r = -0.07 and -0.08).
- **Protocol:** it normally takes the outcome under the claim's own seed, so I recorded this lower outcome as a deviation, with these reasons.

The verifier agreed with the other 30 outcomes, and they stand. `no-working-memory-association` is now marked as resting on an assumption, because seven of the twelve tumor-region definitions fail it when region size is measured as area.

## Added or corrected
- **New notebook `tuning_and_range.ipynb`:**
  - **G up to 6:** 14 of the 19 claims tested keep their outcome in every range.
  - **Second tuning rule, up to 10,000 rounds instead of 60:** it meets its own target at every subject's best G, but the mean rate there is 7.7 Hz, not 3 Hz. `fig6-j-nontumor-no-cognition` no longer disagrees under it; `fig3a-j-tumor-mean-trend` and `fig5-g-global-efficiency` still do.
  - **0.1 ms steps in eight subjects:** the fit barely changes, but a subject's best G moves by 0.45 on average.
- **Figure 2 lead:** using one J per region in both average variants gives differences of 0.061 and 0.067, close to the 0.063 and 0.066 in the authors' script. This is now in the conclusion and in the questions to the authors.
- **Checks in the main notebook:**
  - tests of G that allow for the ceiling
  - the error of the rebuilt parcellation (4.3 mm median)
  - a check of the surface areas
  - p values for every tumor-region definition with both size measures
- **Text fixes:** voxel size is no longer justified by its match to the paper, PAT23's 14.8 mm offset is explained, and 1.54 is corrected to 1.55.
- **Seeds notebook:** `seeds_and_tuning.ipynb` is now `seeds.ipynb`, since the tuning part moved out.

Some main-notebook numbers shifted slightly because a code change alters how the simulator compiles; no outcome changed from that.

## Not done
- **Seeds on the paper's fine G grid:** five full runs do not fit the time limit. The first seed gives the same outcomes on both grids.
- **0.1 ms steps for all 36 subjects:** not run for time, so the G and efficiency link is untested at that step.
- **The authors' tumor-region list and simulator program:** neither is available to this attempt.
- **Questions for a reader:** none added, as the verifier found no misreading that changes an outcome.

An untracked `scripts` item sits in the repository root. I did not create it, and it should not be committed.
