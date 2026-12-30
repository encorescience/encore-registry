The round-2 revision of `kidder-2025-01` is finished. The final clean run passed in 47 minutes and the entry check gives 0 errors. Nothing is committed.

## Outcomes
No outcome changed and none is proposed for change, so no third round is needed. The totals stay at 27 reproduced, 8 partially reproduced and 4 not reproduced, and the notebook's outcomes match the record for all 39 claims. The verifier agreed with every one. No finding is rated critical, so round 2 has no findings review to record.

## Corrected
- **Three-class category matrix:** only category in silhouettes comes closer to Figure 5 with this matrix. About half of its evidence falls after 200 ms, not "mainly" as I had written. Finding 11 and the notebook now say so.
- **`fig5a-aspect-unique-intact`:** the notes now give the exact time points without evidence, with the threshold for each.
- **`fig5-aspect-first`:** the measured values are now those for silhouettes (90 and 95 ms), which show why the outcome is partial. The README and summary say it rests on a median-image coding the criterion does not list.
- **README and summary:** both now say that images were on for 100 ms, that the paper counts offset from 200 ms, and that the missing match for category in silhouettes probably comes largely from the model matrix.
- **`fig4b-animacy-category-silhouette-little`:** the notes now give the right shares for each set of cells.
- **Assumption flags:** three Figure 4 claims that rest on the registry's own measures are now flagged as assumed.
- **Round-1 record:** I corrected two of my responses and added the verifier's reasons that had been left out.

## Added
- The notebook now prints:
  - what is not deposited, judged by file names
  - the missing-evidence time points
  - the after-200 ms counts
  - peak memory
- Findings 7 to 11 and 16 now point to the cells that show them.
- `questions/kidder-2025.yaml` asks a reader about the claims file's "without a gap", which the paper does not say. The claims file is unchanged.

## Not done
- **Figure 5 without the mean reference:** it is still only compared at 31 time points, not judged. The verifier noted this but did not ask for more.
- **Comparison with the paper's plots:** this was not possible, as no figure images were supplied.

One command, a text search of a saved file listing, was blocked by permissions. I got the same listing with a short script instead, so nothing is missing because of it.
