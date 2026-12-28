No outcome changed in round 2, and nothing is under `proposed`: 2 reproduced, 1 partially reproduced, 2 not reproduced and 22 blocked. The entry ran in full in about 9 minutes, its checks give 0 errors, and I compared the conclusions with the new outputs. Nothing is committed or pushed.

**One result the verifier has not seen (fig1e)**
- The p-values the verifier flagged as wrong were a flaw in the method. Fits stuck at the 20-s bound stop at slightly different values from run to run, and the rank-sum test was ranking those differences.
- Those fits are now treated as ties. The test then holds in 6 of 24 readings, where the verifier saw 3. The time constants still match the paper in none, so the claim stays partially reproduced.
- The notebook prints both counts, and the record says the verifier has not reviewed the tied test.
- The sentence saying the difference is "not an artefact" is gone. The text now says a difference driven by noise is not excluded.

**Corrected or added**
- **supp4:** the outcome no longer depends on guessing which two animals panel E used.
  - 22 of the 24 readings fail on panel D, even if every unit without pinch data had been activated. One fails on panel C, and the last fails on panel E for every pair of animals.
  - The raw recordings of NE48 and NE69 are now read too, and they contain no pinch signal.
- **fig1:** I withdrew the claim that the stored data show the authors' normalization. The other normalization was also run with the stored bin edges, and the counts are still outside tolerance. The text and the question to the paper's authors now say that either the test or the shuffling differs.
- **fig1d:** rank-sum tests on the data set's own classes are added, and they agree with the claim.
- **fig5d and supp14:** the whole script was searched and never names the quantity it plots. The substitute test is now described as insensitive, because only about 10 trains per group cross the threshold.
- **Other points:** the remaining wording, range and findings corrections in the report are made. Two points that had been left out of the verifier's round-1 reasons are restored.

**Not done**
- I added no question for a reader, because the verifier found no misreading of the paper that affects a tested outcome.
- The medial septum, septum open-field and Y-maze archives were not opened, and the notes now say so.
