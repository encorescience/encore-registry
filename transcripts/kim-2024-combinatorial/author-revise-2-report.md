Round 2 is done. No outcome changed and nothing is proposed for round 3. The entry was re-run with `python tools/entry.py all entries/kim-2024-combinatorial`: it passed in 42.0 min, every number the conclusions rely on came out the same, and `check` reports 0 errors.

**Outcomes.** The verifier agreed with all 37, so they stand: 1 partially reproduced (the imaging cohort), 34 blocked for missing data, 2 blocked because the methods are underspecified.

**Fixed or added in reply to the report:**
- **Runtime:** the README said about 55 minutes and the notebook printed 44.3. The README and `entry.yaml` now say 45.
- **Task context across versions:** the verifier was right that this was only shown for one file of the newest version. The notebook now prints the stimulus field, trial columns and experiment description for all 233 files of each later version. The earlier comment was wrong:
  - 0.251008.1146 says `photostim` in 202 files and `tactile` in 31.
  - 0.251010.2006 says `photostim` in all files.
  - 0.260213.1642 says `tactile` in all files, and adds "auditory" to the task keywords of every file alike.
  - No version records a session's task context. Finding 2 now lists all four versions, and the comment and text in cells 15 and 16 are corrected.
- **Finding 3 (ROI footprint index):** the claim about pynwb was inferred, not shown. Cell 18 now reads the footprints through pynwb. In the example file it returns an empty footprint for 751 of 1,639 ROIs (98,440 of 192,502 voxels returned). The finding and cell 19 now state this.
- **Cohort "fits" wording:** cell 28 now prints the total span, 14 days more than the paper's mean implies. It also prints the s.d. if one mouse's span were 14 days shorter: 69.15 to 72.30, closest to the paper for BAYLORJH160 (71.93). Cell 31 and the notes now say the mean is exactly one day more, so at least one mouse's sessions differ from the paper's, and the files cannot say which. They also mention the overlap between BAYLORJH035 FOV6 and FOV4.
- **Finding 6 (location V1, 600 nm):** changed from major to minor, the verifier's rating.
- **Attempt record:** round 2 is recorded under `verifications`, with all 37 claims in the verifier's words and my responses. No finding is rated critical; I recorded the verifier's notes on findings 5 and 6. Round-1 problems 6 and 7, which bear on no claim, are now in the round-1 entry.

**Not done:**
- No question was added to `questions/kim-2024-combinatorial.yaml`, because the verifier found no place where the claims file misreads the paper.
- Which mouse was removed and which 2 FOVs are missing are still unknown; the files cannot settle either.

Nothing was committed.
