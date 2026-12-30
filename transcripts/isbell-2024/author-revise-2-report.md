I answered every point in the round-2 report, and no outcome changed or is proposed to change: 21 reproduced, 4 partially reproduced, 1 not reproduced. **The full clean re-run did not finish.** The main notebook was re-run, but the seeds notebook was not. `tools/entry.py check` gives 0 errors, and nothing is committed.

## Corrected
- **Parent education and P3b:** the conclusion no longer says "close to p = .05 throughout". It gives p from .008 to .057 in the paper's sample and .095 to .32 in the wider one.
- **19 artifact channels:** the notebook, README and record now say this result depends on the ICA seed. Across four further seeds, p runs from .043 to .062.
- **MMN with P3b:** the text now says one of those four seeds would give "reproduced".
- **Summary:** four outcomes change under `code` and three under `as run`. A new table lists the changes for every variant.
- **Seed ranges:** all ranges in the record were recomputed from the executed notebooks, and nine were wrong.
- **Smaller points:** I fixed the remaining sentences the verifier flagged and restored its two omitted round-1 remarks.

## Added
- **Visual data quality:** the paper's "cluster" column is likely channel Pz. Scaled to the paper's time window, its own files give 0.85 and 1.75 for Pz and 0.76 and 1.56 for the cluster. The paper reports 0.87 and 1.75. I still call this an inference.
- **sub-084:** the finding now says the header does not confirm whose recording it is. The recording's start time does match that participant's session.
- **Missing outputs:** the notebook now prints the other values the report found missing, such as trial counts, recording years, exclusion reasons and practice notes.
- **Reader questions:** I added one on the 20 ms visual shift and extended the two existing ones.

## Not done
- **Clean re-run:** `entry.py all` stopped because one cell passed the 60-minute limit on this slower machine. I ran the main notebook alone with the same environment and a longer limit. It took 79 minutes, over the protocol's 60, and gave the same outcomes, with values differing only in the last digits.
- **Seeds notebook:** there was no time to re-run it. Its code is unchanged, but its executed copy is from the previous run and lacks the new closing paragraph.
- **Before the next run:** there is no clean-run stamp and `result.json` is from the previous run, so the entry will execute in full. On a slow machine it needs `--timeout 7200`, which the README now says.
- **Artifact channels:** I kept all 26, as the claims file directs. A reader still has to decide between 26 and 19, which affects two of the three main P3b outcomes.
