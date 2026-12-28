The round-2 revision of `willett-2016-01` is done. The entry's check reports 0 errors, the notebook re-runs cleanly in about 20 seconds, and nothing is committed.

## Outcomes
No outcome changed and none is proposed for change. The verifier agreed with all 24: 21 reproduced, 2 partially reproduced and 1 blocked.

## Added
- **Typed FI slopes:** the verifier said "11 of the 27" affected neurons was a minimum, because the notebook could not tell which rates four typed slopes used.
  - The notebook now compares each of the four with the line between any two steps of its series. All four fit such a line with correctly placed rates, and none needs a misplaced one.
  - I kept the count of 11, on the condition that these slopes are lines between two steps. The dataset does not record how they were obtained.
- **Sheet count:** the cell that finding 2 names now prints the README's 26 sheets beside the workbook's 28.

## Corrected
- **Male minority claim:** the conclusion, summary and record now say that the difference exists only under the nominal p. With sex shuffled between neurons, p is 0.158 for slopes and 0.147 for elevations.
- **Data check:** the text now names the quantities on which the summary and per-neuron sheets agree. It says that resistance after TTX and picrotoxin does not agree.
- **FI slope range:** the text now says that the paper's range gives no slope for 3 of 81 series, and that those neurons use their other two.
- **mEPSC claims:** the conclusions, notes and finding 1 now say that the sex comparison is unaffected only if the mEPSC values moved with the resistance, which is inferred.
- **Entry README:** it now says that only the findings about the data name a cell, and it gives the run time.
- **Round-1 record:** the resting-potential quotation is now split into its two separate sentences.

## Critical finding
The verifier agreed that finding 1, the displaced columns after TTX and picrotoxin, is `critical`. The rating is kept and the review is recorded.

## Not done
- **Limits of the deposit:** three things cannot be settled from the files:
  - the paper's F of 11.61;
  - spontaneous firing in the other 35 neurons;
  - direct confirmation that the mEPSC values are displaced.
- **Reader questions:** none added, because the verifier found no misreading in the claims file.
