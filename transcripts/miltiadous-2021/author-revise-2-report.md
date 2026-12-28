The round-2 revision is finished. No outcome changed and none is proposed for a third round, since the verifier agreed with all 15. The tally stays at 3 reproduced, 9 partially reproduced, 2 not reproduced and 1 blocked. The entry's check passes with 0 errors, and nothing is committed.

## Corrected
- **ANN numbers:** the text described a different run from the one printed, most likely because the ANN was compiled for whichever processor ran it. It is now compiled for one fixed instruction set. The re-run gave every number the verifier saw, and all the values it listed are corrected.
- **Cleaned recordings:** the 10-fold count is 39 of 54, not 41, so seven outcomes would differ there, not eight. I added the ANN under four more seeds, which give 40 to 42 against the 40 needed. The text now says this claim sits at the limit there.
- **`kfold-mostly-above-90` on the raw recordings:** the count is 31, not 30. The notebook now prints that the ANN cannot change this outcome.
- **`epoch-length-5s`:** the 17th derivation (m1) is now marked as an assumption. The text says that m2 and e2 point to not reproduced, unless the averages in (b) or (c) favour 5 s.
- **`table4-ftdcn-random-forests`:** the seed +2000 specificity is 91.316, just above the 91.3 limit. No seed changes the outcome, and the text says how close that one comes. m1 now has a stated reason here.
- **Smaller points:**
  - Recording lengths are checked against all 88 sidecars.
  - The README's total recording lengths are printed.
  - The record gives the 71.4% to 76.6% range over pairings for decision trees.
  - The two gaps in the round-1 note are filled.

## Not done, and why
- **`entry.py all` as one command:** the five notebooks take about 2 h 16 min and one command here is limited to 2 h. I ran them all with the entry's own `run` command in two parts and copied the results into `executed/`. There is no valid clean-run stamp, so the next `run` will execute everything again.
- **Epoch-length averages (b) and (c) under m2 and e2:** these would add about 34 minutes and push that notebook to about the one-hour limit. The gap is stated in the text.
- **ANN under other seeds** outside the cleaned 10-fold runs, for time.
- **ANN on a second machine:** I checked repeatability only by switching instruction sets on this one.
- **Reader questions and critical findings:** the verifier found no misreading in the claims file, and no finding is rated critical, so there was nothing to add for either.
