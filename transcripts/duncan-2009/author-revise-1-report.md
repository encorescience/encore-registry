The round 1 revision of `duncan-2009-01` is finished. The count is now 18 claims reproduced, 12 partially reproduced, 1 not reproduced and 1 blocked. The clean run of the entry passed in 37 minutes, `entry.py check` gives 0 errors, and nothing is committed.

## Outcomes that changed
The verifier agreed with all 32 outcomes. Following up its question about sub-43's event timing (problem 8) showed an error of mine: that subject's events files hold two overlapping passes, and I had used the wrong one. The other pass explains the images better in both runs (0.53 against 0.44, and 0.52 against 0.36). Correcting it shifted most imaging numbers slightly and moved two borderline claims:

| Claim | Before | Now | Why |
|---|---|---|---|
| `inter-words-distance-to-group` | not reproduced | reproduced | 13.736 mm, where the lower limit is 13.7; all 24 readings agree |
| `intra-peak-distance` | partially reproduced | not reproduced | 8.57 and 7.43 mm, both just outside tolerance |

Neither is robust. For `intra-peak-distance`, 21 of the 24 readings reproduce the claim. I kept the reading adopted at the start so as not to pick one after seeing the results.

## Added or corrected
- **Inflated Z values:** each imaging claim is also shown with Z corrected for its excess spread on noise. This would make `inter-words-all-have-peak` and `fig3b-contiguous-highest-threshold` partial, and `froi-missing-at-highest-threshold` reproduced.
- **Objects against words in the ventral region:** the contrast at the printed peak is Z = 4.56, and only 6 of 24 readings now reproduce the claim. The outcome stays reproduced because the criterion tests it at the peak found here, but the text calls it fragile.
- **Peak anatomy for words:** I ran the approximate sulcal atlas test the verifier pointed to. The atlas surface did not follow the subjects' own folds well enough, so the claim stays blocked, with the counts shown.
- **Other checks:**
  - the ventral mask with the region the verifier named (label 23) added;
  - every choice of 45 of the 49 subjects;
  - registration images for four subjects;
  - image header fields;
  - the runs singled out by the timing checks.
- **Assumptions and labels:** the contiguous-region reading is now declared, the text says three claims depend on run order, and sub-21 no longer takes labels from sub-16's scan.

## Not done
- **Run order:** it is still unknown, because the image headers hold no dates or times. The three claims of no change between runs still assume run 1 came first.
- **When the adopted reading was chosen:** no dated record shows it was fixed before scoring, and the text now says so.
- **Questions for a reader:** none added, as the verifier found no misreading of the paper. The rounding of the 1.5 mm tolerance no longer affects the outcome.
