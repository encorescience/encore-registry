The round 2 revision of `zeydabadinezhad-2023-01` is finished. No outcome changed and none is proposed for change, so no third round is needed. The final `entry.py all` run passed with 0 errors; the notebooks took 36, 22 and 31 minutes. I have not committed or pushed anything.

## Outcomes
- **Agreement:** the verifier agrees with 20 of 22 outcomes.
- **Disagreement kept:** it would call `fig5-auc-selected-30hz` and `fig5-selection-improves-30hz` partially reproduced. I kept both as reproduced and seed-sensitive, because the protocol takes the outcome from the claim's own seed. The AUC claim's conclusion now lists the evidence on both sides.
- **Critical finding:** the verifier agrees with the `critical` rating on the filter band, provided the deposited code does not state the 40 Hz limit. I searched the deposited code, text files and spreadsheets, and none mentions it, so the rating stays.

## Corrected
- **Stimulation line:** the earlier removal was incomplete, as the verifier said. The line is now gone in every session, tested under three seeds. At 10 Hz the AUC falls by 0.02 to 0.03, so I withdrew the statement that it does not fall. The text now says the pulses may contribute at 10 Hz. At 30 Hz the AUC does not fall.
- **80 % training set:** the text now says that at the claim's own seed the AUC claim fails at 10 Hz and is partial at 30 Hz. It also says that pooling ten splits is a different rule from the one the outcomes follow.
- **Removed or narrowed statements:**
  - The "readings closest to the text" argument is gone.
  - The statement about selection gains now covers only this attempt's gains.
  - "Methods as written" now reads "band and windows of the Methods".
  - The critical finding no longer says "every feature".
- **Smaller points:** the seed count for the other scenario's features, the p values for dominant frequency alone, and the other wording items in the report are fixed.

## Added
- The filter-band cell now prints the README's sentence and the results of the 40 Hz search.
- The second notebook counts how many single splits meet each criterion.
- Round 2 is recorded under `verifications`, including the review of the critical finding.

I also sped up `egg.py`, because the main notebook had taken 75 minutes against a 60-minute limit. Every earlier output I compared in the first two notebooks is unchanged. In the third, the new numbers come from the line-removal test.

## Not done
- There is no questions file, because the verifier found no misreading that changes a criterion.
- Four claims are still not judged with the band and windows of the Methods; the summary now names them.
