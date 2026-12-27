The round-1 revision of `fischer-2020-01` is finished. One outcome changed, and every point in the verifier's report has a fix or a reply. The final run of `python tools/entry.py all entries/fischer-2020` passed with 0 errors in 202 s. Nothing is committed.

## Outcomes
The record now has 2 claims reproduced, 2 partially reproduced, 1 not reproduced and 50 blocked.

- **`learning-cohort-task-score` changed from reproduced to partially reproduced**, as the verifier judged.
  - The score is 44.45 cm counting any first lick (just outside the range) and 45.96 cm counting the first lick after the landmark (inside it).
  - Summary plots the authors deposited with two sessions fit only a third definition. It gives 51.95 cm, which is outside the range.
  - The protocol allows a match under one reading to count as reproduced. I did not take that, and the record says why.
- **The other 54 outcomes are unchanged**, and the verifier agreed with all of them.

## Added or corrected
- **Bin averaging:** the main analysis now pools all data points in a bin, as the Methods say. All four Figure 6F errors now miss the paper's values. The earlier averaging, which matched on short trials, is kept as a variant.
- **Trial numbers:** much of the gap between naive and expert sessions comes from trial counts. If neurons are chosen in the naive session and trials are equal, the naive code is no worse within its own session.
- **Chance level for Figure 6B:** gains in tuning are only slightly more common than between two sets of trials from one session. Without the activity rule they are no more common, and amplified responses are less common.
- **Clock offset:** my earlier text was wrong to say it moves all trials of a session alike. It drifts in five of six sessions and is now a new minor finding. Removing it changes no outcome.
- **Other outputs:**
  - a full file list; the `.ini` files are only folder settings, and nothing gives a recording depth
  - results by mouse and the spread over random draws
  - the correlation in Figure 6E
  - an explanation of the longer expert reward zones

## Not done
- **Deposited plots:** the notebook does not display them, because the entry check forbids reading image files. I read their values by eye, and the notebook says so.
- **Question for a reader:** none was added, since the verifier found no misreading of the paper that changes an outcome.
- **Still open:**
  - which sessions are naive is still inferred, from dates, behaviour and program version
  - whether the paper's brightness panel includes these six sessions, or uses raw units per frame, cannot be told from the files
