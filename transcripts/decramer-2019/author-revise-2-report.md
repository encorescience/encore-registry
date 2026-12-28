The round-2 revision of `decramer-2019-01` is finished. The entry re-ran cleanly (137 s), its checks give 0 errors, and nothing is committed.

## Outcomes
No outcome changed and none is proposed for change, so no third round is needed. The verifier agreed with all 41:

| Outcome | Claims |
|---|---|
| Reproduced | 10 |
| Partially reproduced | 2 |
| Not reproduced | 2 |
| Blocked | 27 |

No finding is rated `critical`, so there was none to review.

## Corrected or added
- **Average receptive field:** the notebook, notes and README now say that the single-unit map has no contralateral position above half of its maximum (0 of 10; the highest is 0.31 of it).
- **Question for a reader:** `questions/decramer-2019.yaml` asks about this claim's statement, which says "both hemifields" for single units where the quoted sentence says only the ipsilateral one. The claim itself is unchanged.
- **Figure 2 workbook (finding 9, rewritten):** the verifier's suspicion holds. In each of the five multi-unit bins that differ, only one of the two rows is off. In three of them the row holds the mean where the mean minus the standard error belongs, once with a slipped decimal. The 125 ms latency is unaffected.
- **High-gamma half-maximum:** the conclusion now gives rank 13 or 14 for patient 1 under reading (c), and says that 13 is outside the tolerance.
- **Broad-band response:**
  - The sentences on the first 50 ms and on the bands below 30 Hz are corrected.
  - The missing result for patient 2's channels 182 to 268 is added.
  - The assumed onset for those channels is now listed as a deviation.
- **Smaller fixes:**
  - The example receptive fields are given as 35 to 55% of the printed area.
  - The text no longer says the notebook compares the MD5 digests with Dryad's list; the verifier did that.
  - The cells cited by findings 4 and 13 now show what those findings state.
- **Round-1 record:** it now includes the verifier's 175 ms latency estimate and says it was refuted. I also corrected my reply on the bands below 30 Hz.

## Not done
- **Array slices:** they were not matched to the paper's Figures 1B and 8B. This run had only the paper's text, and the figures' coordinates are not given. Both array-position claims stay blocked.
- **MD5 comparison:** I corrected the wording and did not add the comparison to the notebook.
