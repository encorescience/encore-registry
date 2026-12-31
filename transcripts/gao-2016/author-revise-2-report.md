# Revision 2 of `gao-2016-01`

**No outcome changed, and none is proposed for change.** All 25 claims stay blocked (10 `data_missing`, 15 `metadata_insufficient`), and the verifier agreed with each. The entry passes `tools/entry.py all` with 0 errors in about 12 minutes, and I updated the conclusions to the new numbers.

## Corrected, by the report's numbering (section 2)
1. **Finding 4:** four participants moved by more than 1 mm, and a fifth (sub-19) turned by more than 1 degree.
2. **Bilateral EBA and FBA (body-selective visual areas):** the text now says "with all 26 participants". The notebook also prints the counts without the five who moved. In the average weight group no FBA voxel survives in 10 of 16 combinations. The report says 9, but the table it read also gives 10, and the record notes this.
3. **Same numbers when repeated:** the notebook now processes sub-01 twice and prints the difference, which is zero.
4. **Counts from earlier runs:** removed, since no output shows them.
5. **Events file against the paper:** they disagree from 260 s on, not 244 s.
6. **"What unrelated labels would give":** removed. The text now says only that the criteria are not met.
7. **Wording (items 7 to 10):**
   - The 40 s step in the events file is stated.
   - The caveat for sub-03 and sub-19 is in the header.
   - The Fig. 2 note gives voxel counts for both normalisations.
   - The README says where its run time comes from.

**Critical finding (number 1):** the verifier agreed with the rating. The finding now also names the other cells that show its numbers. Round 2 is recorded under `verifications`, including this review.

## Numbers that moved
Results again differ slightly from the run the verifier read, although three full runs in this session agreed with each other. I did not find the cause. No outcome is affected, but these exploratory counts changed:

| Count | Verifier's run | Now |
|---|---|---|
| Trend claim met in part, of 32 | 11 | 12 |
| Trend claim met in full, of 32 | 1 | 0 |
| ACC group effect, p < 0.05 on both sides, all 26 participants, of 32 | 2 | 1 |
| Overweight amygdala active, of 32 | 18 | 17 |

## Not done
- **Repeat check on everyone:** it covers sub-01 only, to keep the run short.
- **Reader questions:** none added, because the verifier found no misreading that changes a test.
- **Round 1 replies:** left as written, so they still quote that run's numbers.
- **Commit:** nothing was committed or pushed.
