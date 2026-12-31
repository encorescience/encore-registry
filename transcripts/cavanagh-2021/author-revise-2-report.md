The round-2 revision is written and `entry.py check` gives 0 errors, but **the clean run of the whole entry did not complete**. No outcome changed: 33 reproduced, 4 not reproduced, 3 blocked, 1 partial. Nothing is committed or pushed.

## Outcomes
I propose changing one outcome, `prbt-human-regression-breakpoint-not-time`, from reproduced to **partially reproduced**. The verified outcome stays in place until you decide.
- **New values:** the second test now narrowly fails under both readings, p = 0.0518 and 0.0515. The verified run gave 0.0499 and 0.048.
- **Why it moves:** the component analysis (ICA) has several almost equally likely solutions, and rounding can decide which one it reaches.
- **Five seeded starts:** three give a partial result, including the claim's own seed, and two reproduce the claim.
- **Evidence against the change:** some other readings still pass, and the record lists them.

## Added
- **New notebook:** `regression_solutions.ipynb` holds the analysis behind the proposal and a check of the ICA solver against Picard.
- **Main notebook:** it now has a baseline check for finding 19, the event lists of the duplicate sessions, and the second false-alarm sheet. The regression outcome is printed by the criterion.
- **Record:** round 2 covers all 41 claims and four findings.

## Corrected
- **My round-1 statement on the tolerance was misleading.** I said it was fixed before the new values were seen. In fact I had already seen p = 0.0525 and 0.0502 at 1e-4 before tightening it to 1e-5. The record now says so.
- **Other fixes:** several findings are reworded, and all human EEG numbers match the new measurement.

## Kept against the verifier
Finding 6 stays `major`, not critical, because the workbook's own second sheet contradicts the first. The reason is in the response.

## Not done
- **Clean run:** `entry.py all` hit the 2-hour limit without output. The likely cause is a deadlock in Python's process pool, which I replaced, but I did not prove it. No time was left for a second full run.
- **What was run:**
  - The new notebook ran in full on the final code (39 minutes), and its results match the text.
  - The main notebook's cells ran without errors on a full new measurement made before the pool was replaced. Remeasuring three people with the new pool gave identical values.
- **What is stale:** the main notebook's copy in `executed/` is still from round 1, and there is no clean-run stamp. The pull request check has to make the clean run, and the regression p-values may shift slightly there.
