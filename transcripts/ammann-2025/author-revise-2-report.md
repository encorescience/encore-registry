## Round-2 revision of `ammann-2025-01`

**Outcomes:** none changed and none proposed. The verifier agreed with all 30: 12 reproduced, 3 partially reproduced and 15 blocked. The entry re-ran with 0 errors, and every previously reported number is unchanged.

**Two outcomes are now marked `assumed: true`.** Each rests on a choice the paper does not settle:
- **`supp-icf-sst12-correlation`** depends on which hand is taken as the target in PD41's more-affected recording. I added a question to the paper's authors about this as finding 7.
- **`supp-sicf-sst12-correlation`** depends on which intervals and test trials are pooled.

**Added**
- **SICF check:** a new cell, `check-sicf-criterion`, applies the full SICF criterion to 16 combinations of interval and test trials. Four meet it:
  - the 1.4 ms interval alone and test state 8 alone, the two the verifier named;
  - two more with the 1.6 ms interval.

  The conclusion, summary and notes now say this.
- **More output in three cells:** trial counts for each test state, the key to the state codes, and the fields of the recordings.
- **Record:** round 2 is under `verifications`. No finding is rated `critical`, so there was none to review.

**Corrected**
- **Pooled test trials:** the median is 14, but 5 of 160 recordings have more, up to 18, against the paper's 12 to 14.
- **"Most patients left-handed":** now 21 of the 39 patients whose two thresholds differ.
- **README:** PD41 was left out as a whole subject, and the run takes about 75 seconds.
- **Finding 4:** the statement on patients' codes was too general. Only 3 of 45 name a file exactly.
- **Findings 5 and 6:** they now name the cells that show them.

**Not done, and why**
- **SICF mismatch:** the cause is still unknown. It stays a question for the paper's authors (finding 5).
- **Age in the ICF and SICF moderation models:** this was already put to a reader in `questions/ammann-2025.yaml` after round 1, so I added nothing and left the claim as it is.
- **Raw-data steps:** the verifier did not download the data, so these remain unchecked by it.

Nothing was committed or pushed.
