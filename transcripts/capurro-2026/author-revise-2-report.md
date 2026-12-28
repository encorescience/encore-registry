The round 2 revision is finished. No outcome changed, and one change is proposed for a third round. The entry re-ran cleanly (333 s) with 0 check errors, and nothing is committed.

## Outcomes
The counts are still 8 reproduced, 3 partially reproduced, 1 not reproduced and 45 blocked.

- **Proposed change:** `ds2-shorter-trains`, from not reproduced to partially reproduced, the grade the verifier gave. With C3, and C4 where C3 is noisy, train lengths 2 to 6 hold and length 7 fails (p = 0.073 and 0.060).
- **Now marked as assumed:** `ds2-density-regression`, which stays partially reproduced.

## Channel assumption for dataset 2
The verifier was right that the paper's Table S7 speaks against the cleaner-channel rule, so I replaced it.

- **Young adults:** C3, and C4 where C3 is noisy. I also tried all 8,388,608 possible channel choices, and exactly one gives every young mean and standard error in Table S7. It agrees with the rule in 20 of 23 recordings. I did not use it to decide anything, because 5 of 24 slightly altered tables were matched just as fully by chance.
- **Elderly adults:** no choice gives their column of the table, so each claim is graded over all 65,536 choices.
- **Outcomes I kept although the verifier's variant grades them differently:**
  - `ds2-isolated-higher` is reproduced in 99% of the elderly choices.
  - `ds2-density-matched-epochs` is reproduced in 82% to 99.8%.
  - `ds2-density-regression` is fully reproduced in only 34%.

## Corrections
- I fixed the sentences the verifier flagged in the notebook, README and record, and corrected findings 1, 2, 10 and 11.
- The notes of the five dataset 1 claims now state correctly what Forcato 2020 shares.
- The missing checksums are now printed, and `participants.tsv` is now checked.
- Finding 4 now asks the authors whether the channel list I found is the one they used.
- Sleep-EDF is now read from PhysioNet's public S3 bucket, because physionet.org timed out during this run. The files pass the same SHA-256 checks.

## Not done
- The beta and Dirichlet regressions are still not checked against the R packages, because R is not available here.
- The elderly train lengths in Tables S7 and S8 are still not matched exactly. Artifacts the authors removed by eye may explain it.
- I added no reader question, since the verifier found no misreading, and no critical-finding review, since no finding is rated critical.
