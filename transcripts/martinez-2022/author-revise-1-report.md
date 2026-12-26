The round-1 revision is finished. The entry re-ran with 0 check errors in 79 s, and the round is recorded under `verifications` for all 74 claims. Nothing is committed.

## Outcomes
There are now 51 reproduced, 12 partially reproduced, 7 not reproduced and 4 blocked.

- **`fig7o-slopes-correlate`** changed from partially reproduced to not reproduced, as the verifier said. The criterion asks for 8-lick trials, and with them no reading is significant (p of 0.068 to 0.30).
- **`figs2-2-faster-decrease-with-cutoff`** stays reproduced but is now marked as assumed. With the authors' own way of making the curve, it holds only for late sessions, and the difference there is not significant (p = 0.29). In sessions 6 and 7 it goes the other way.
- **`figs7-4dh-nonimplanted-regressions`** stays reproduced (assumed), against the verifier's partially reproduced. The README says NA marks sessions with lost or badly collected data, so leaving them out is the better supported reading. The disagreement is recorded.

## New findings
- **Critical, number 25:** the authors' tables of activity by waiting time label every column one interval too late.
  - Used as labelled, they give an adult slope of 0.452 (0.4525 in the paper) and a significant age difference (p = 0.037).
  - With the right intervals, p = 0.062. Whether the published Figure 7M has this shift is now a question for the authors.
- **Code mismatch, number 26:** the authors' accelerometer script cuts its "exit" windows around port entry.
- **Numbers 27 and 28** are questions for the authors on Figures 4D, 4E, 7M and 7O.

## Added or corrected
- **Authors' code:** I read the MATLAB scripts on Zenodo and cited them. They set how the areas are made.
- **`fig4f-no-effect-of-next-wait`:** the "all trials" rows were wrong because that layer is grouped by the trial's own wait. I removed them, and the claim holds on 8-lick trials.
- **`fig4g-exit-no-effect-of-wait`:** the assumed grouping of the port exit data is now confirmed.
- **`fig7m-steeper-neural-modulation`:** the main run now uses 8-lick trials and states its ten intervals (p = 0.11, still partially reproduced).
- **Other points:** the 8-lick variants, the by-rat check of the timing code, the identity of the deposited curves and the handling of tied trials are all in.

## Not done
- **Latency test in the 5-s task:** a nine-pair test is not possible, because the premature latencies of rats 33 and 34 are wrong too.
- **Readings that need trial or lick times:** these cannot be run, and each claim affected now says so.
- **Listed premature percentages:** explained for six of the eight rats, but not for rats 21 and 25.
- **Eleven intervals of Figure 7M:** they are not in the deposit.
- **Authors' scripts:** read but not run, as they load files from the authors' computers.
- **Reader question:** none added, since the verifier found no misreading that changes an outcome.
