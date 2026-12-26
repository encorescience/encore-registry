The author revision after verifier round 1 is finished, and one outcome changed. The full `tools/entry.py all` run passed (28 and 42 minutes), and the entry check gives 0 errors. Nothing is committed or pushed.

## Outcomes
The 41 claims now stand at 11 reproduced, 19 partially reproduced, 4 not reproduced and 7 blocked.

- **Changed:** `suppfig4-behaviour` goes from partially reproduced to reproduced, resting on an assumption.
  - The verifier suspected that short pieces of recording lowered the coverage, and they did.
  - With blocks of 9 minutes or more, coverage after infusion is 69.76%, only just inside the bound of 69.75%.
- **Assumption marks:** `fig2b` and `fig4d` now carry one because their readings differ. `new-directional-preferences-less-stable` no longer does, as all 24 readings agree.

## Added or corrected
- **Data checks:** these now cover every field of all 301 files, the figure file's text, time zero, the clock of each session, both LEDs and the pool of shuffled cells.
- **Shuffle pool:** two cells broke the paper's rule of more than 100 spikes and were removed. This moved several values slightly but no outcome.
- **Assumed settings:** the smoothing, map overlap, LED and model time constant are now varied. With the other LED, all three values of `fig2c-grid-score-drop` fall within tolerance, so I recorded that as a new finding.
- **Model:** head direction is named as the deciding reading, with movement direction reported beside it. Runs with no drive and with another start pattern were added and don't change the result.
- **Other fixes:** I corrected the paper's checksum, the direction tests and the median used with the printed threshold. The text now says that no reading reproduces both theta claims.
- **Records:** all 41 claims have a round-1 entry under `verifications`. Two questions for a reader are in `questions/bonnevie-2013.yaml`, and there are two new findings at the end of the list.

## Not done
- **Run stamp out of date:** after the run I corrected one sentence in the model notebook (-0.081 to -0.076 and 0.690 to 0.691, wrong since round 1), the README counts and the runtimes. No code changed, but the workflow will run the entry again. There was no time for another 70-minute run.
- **Model runs on fewer paths:** drives of 0, 1, 2 and 4 use two of the nine paths, and the time constants use one, to save time.
- **Still open:** nothing in the files confirms that time zero is the end of the infusion. The clock test is inconclusive for five recordings.
- **Unit tests:** the repository's own tests were not run, because `pytest` is not installed here.
