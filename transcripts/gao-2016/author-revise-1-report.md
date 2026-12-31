# Revision 1 of `gao-2016-01`

**No outcome changed.** All 25 claims stay blocked (10 `data_missing`, 15 `metadata_insufficient`), and the verifier agreed with each one. The entry was re-run from a clean environment and passes with 0 errors in about 13 minutes. The conclusions match the new numbers.

## Fixed or added, by the report's numbering
- **B1, ACC (anterior cingulate) group effect:** the reason for blocking is now narrower. The direction in fat and in thin bodies separately cannot be measured, and even the bodies and control labels had to be inferred. The strong-minus-weak group test is shown under all 64 combinations:

  | Participants | p < 0.003 on both sides | p < 0.05 on both sides or p < 0.003 on one |
  |---|---|---|
  | All 26 | 0 of 32 | 2 of 32 |
  | Without the five who moved | 0 of 32 | 17 of 32 |

  - The overweight group is lower on both sides in all 64.
  - Some readings would therefore fit the "partial" level, which the single combination in round 1 did not show. **Round 2 should look at this.** I kept the claim blocked because the labels are inferred.
- **B2, triplets:** the pattern of one weak block in every three is now shown and described. The events file's order does not fit it.
- **B3, last cycle:** it is now treated as rest, with the old version kept as a variant.
- **B4, timing comparison:** I added a noise reference and chose the period in one half of the participants only. Noise reaches at most 59%, against 88% observed.
- **B5, individual participants:** a table gives each participant's 28 amplitudes. The weak blocks match the group's in 22 of 26. The text now says the evidence is thin for sub-03 and sub-19.
- **B6, head motion:** it is now discussed, and the exploratory results are shown with and without the five participants.
- **B7 and B8:** the voxels used for the false discovery rate are stated correctly. The "not an outcome" caveat is now printed inside the tables.
- **B9, "woman/man" instructions:** recorded as a new minor finding, added at the end of the list.
- **Section C outputs:**
  - the time courses as text
  - bodies against control under every reading
  - brain slices through the amygdala and fusiform gyrus
  - a check of `register` using a known displacement (recovered to within 0.1 mm, median)

## Also worth knowing
- Full runs at different times differ slightly: the left ACC F was 7.98 in the first run and is 8.29 now, same settings. I did not find the cause.
- This also moved the counts for the trend claim. One of its 32 combinations now meets the criterion in full, using labels that do not fit the images, so it is not evidence.

## Not done
- **Normalisation check:** `normalise` has no separate end-to-end test. The displacement check covers `register` only.
- **Reader questions:** none added, because the verifier found no misreading that changes a test.
- **Critical finding:** its rating has no review recorded yet, since that happens in round 2.
- **Commit:** nothing was committed or pushed.
