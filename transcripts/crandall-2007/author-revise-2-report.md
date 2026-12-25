I've finished the round-2 revision of `crandall-2007-01`. The verifier agreed with all 23 outcomes, so none changed and nothing is `proposed`. That leaves 3 partially reproduced, 2 not reproduced and 18 blocked. The full run passed in 16.5 minutes, and the entry's checks report 0 errors.

## Corrected
- **Other burst thresholds (`burst-threshold-robust`):** I dropped the claim that weak group differences, more than the threshold, explain the result. The threshold does matter for duration: the group difference is 4.1 ms with the mean, 3.0 ms with the median and 0.2 ms with the mean plus one SD. The text also now says that some readings pass none of the four tests.
- **Missing-data explanation (`fig2c-burst-duration`, `fig2d-burst-rate`):** it is now limited to the primary reading. The grid of readings does not strengthen it: without the two oldest juveniles, 61 of 256 duration combinations are significant, against 67 with them. For rate it is 66 of 192, against 84.
- **Second juvenile (`supfig3-second-juvenile`):** the text now says the correlations depend strongly on which motifs are drawn. The record lists the edge-burst, motif-mean and hand-set syllable window choices as assumptions.
- **Activity around song (`fig1-activity-outlasts-vocalization`):** only the leads cannot be ordered. The lags are now given, with why they do not decide the claim.
- **Smaller fixes:** the "no song" statements, the "sndonly" session label, the run time, and the number of matches the faulty-channel rule removes. I also added three round-1 points that the verifier said were missing from that round's record.

## Added
- **MD5 of `Orange222.zip`:** computed from the file, and it equals the published one.
- **Low-pass order 256:** a separate table, in which no combination is significant.
- **Group difference by threshold:** a table for each reading.
- **Draws for the second juvenile:** results with every motif and over 1000 random draws. At the primary cut no draw passes.

## Not done
- **Order 256 in the full grid:** its table covers only the first motif and the wire minus the reference, because its envelopes are kept only for those.
- **Motif picks:** they cannot be checked against the paper's, so they stay an assumption on all five tested outcomes, with a question for the paper's authors.
- **Question for a reader:** none added, as the verifier found no misreading that changes an outcome.
- **Critical findings:** none is rated `critical`, so round 2 has no `findings` entries.
