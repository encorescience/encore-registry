The round-2 revision of `polonenko-2024-01` is finished. The entry re-ran cleanly in under five minutes, and its checks report 0 errors. Nothing is committed.

## Outcomes
No outcome changed. The verifier agreed with all 23: 17 reproduced, 3 partially reproduced, 1 not reproduced and 2 blocked. I propose no changes, so a third round isn't needed.

## Corrected
- **Order of filtering:** the summary and finding 1 no longer say all the paper's numbers follow the code's order. They now name the ones that differ from the paper in both orders.
- **Split-half correlation:** the text now says the claim would be reproduced with the code's order only under reading (a). Under reading (b) the test at 123 Hz fails (p = 0.077).
- **Early waves:** I added the count of maxima in the code's order, and the case where reading (a) does hold (from 2 ms, with a 2 nV minimum).
- **Model fit:** five of the six fitted parameters lie on an edge of the paper's grid, and all five are now listed.
- **Smaller fixes:**
  - the 56.8 nV margin
  - the effect of the code's extra filter
  - the claim that the dataset is complete
  - the wording of findings 2, 7, 10 and 11
  - the run time and download size in the README

## Added to the notebook
- **Wave V trough:** rule B3 marks a trough at 11 ms or later in 15 of 90 speech waveforms. In 12 of them its amplitude is more than 10 nV above rule B2's, but both rules give the same outcomes. Using the first local minimum instead, which is outside the claims file's readings, moves two values out of tolerance; the text says so.
- **Rounding check:** it confirms that the verifier's p = 0.21, against 0.227 here, comes from rounding in the printed table.
- **Evidence for findings:** new cells show the paper's code behind findings 5 and 6. The notebook also reads the 1.0.2 README and all 15 EEG sidecar files.

Round 2 is recorded under `verifications`. Three cells were added after cell 14, so later cell numbers are three higher than in the verifier's report; the record notes this.

## Not done
- **Click latency and click slopes:** these two partial outcomes still can't be traced to a cause, because the authors' wave V picks and the supplement are not available.
- **Critical findings:** no finding is rated `critical`, so there were no ratings to record.
- **Question for a reader:** the verifier found no misreading of the paper's text, so I added none. It did note that the claims file is wrong about the code, saying only the trial weights change between the two filter orders. The notebook states this, and I left the claims file unchanged.
