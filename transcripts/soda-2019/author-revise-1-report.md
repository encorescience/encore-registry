I revised `soda-2019-01` after round 1. All 38 claims stay blocked, as the verifier agreed: 31 as `data_missing` and 7 as `metadata_insufficient`. The clean re-run passes with 0 errors in 59 s, and nothing is committed.

## Added or corrected, by the verifier's point numbers
1. **Positive control:** the verifier was right.
   - **Paper's kind of map** (largest single frame per pixel): it misses an invented surround at a 2% peak response, about the size seen in these recordings. Its null result therefore carries no evidence.
   - **40 ms mean map** (added): it finds the surround on average. It also shows one in 6 of 18 pairs where none exists, so it cannot label a single pair.
   - **Wording:** the notebook now says these maps cannot supply the gabazine labels, not that the recordings cannot.
2. **Overstated coverage:** I corrected the wording. The run now includes pairs across Subject 03a and 03b and all five readings, with lines at 12 angles because the fiber direction is unknown. APV is still not tried, and the notebook says why.
3. **Missing KO animals:** for the six genotype comparisons in Figures 3 and 4, `data_missing` is now recorded as an equally strong second reason. Labels alone could unblock only `fig3ab-wt-center-surround`.
4. **Figure 9:** the notebook explains why its reason differs from Figures 3 and 4. One before/after pair across the Subject 03 folders cannot be excluded.
5. **Header search:** it now covers all of row 0 and the side columns. No label turned up.
6. **Word search:** it is broader and ignores case, and the descriptor is printed in full. No label turned up here either.
7. **"Every recording shows a response":** removed. In S01-004 the response is not above the values before it.
8. **Time zero:** now stated as an assumption that departs from the Methods, with two alternatives shown. With one of them, the reversed order dips slightly below zero.
9. **Link to the paper:** DataCite's "IsDocumentedBy" record is now printed and discussed.
10. **Claims file remark:** I added a question for a reader in `questions/soda-2019.yaml` about "the sign is the same in both". The claim is unchanged.

I also fixed a sign error in the balance map helper, which occurred when the drug map exceeded control nowhere. The paper-style averages on the real recordings did not change. Round 1 is recorded under `verifications`, and three finding statements were updated. No finding is rated `critical`.

## Not done
- **EBRAINS Knowledge Graph page:** it timed out on every try, so any strain or protocol it lists is unseen.
- **Independent check of the `.dml` decoding:** no other reader for the format was found.
- **Whether Subject 03a and 03b are one slice:** only the dataset's authors can confirm this. The finding now notes that the descriptor says A and B mark different slices.
