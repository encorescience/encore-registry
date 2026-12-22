The verifier agreed with the one proposal, so one outcome changed and no proposals remain.

**Outcome changed**
- `fig8-exponents-match-literature`: blocked (other) → **reproduced**. I removed `blocked_by` and `proposed` from the record. The verifier agreed for these reasons: the means come from the data, every variant of the reference values gives the same answer, and the unread Pasquale et al. (2008) paper could not change the count (2 of 3 or 2 of 2).

**Proposals that stand:** none. That was the only one.

**Other changes**
- I recorded round 3 under `verifications` with that one claim: the verifier's agreement, its reasons in its own words, and my response.
- In `culture_criticality.ipynb` I updated the claim table, the method note, the result line and the summary to say reproduced. The README already described the result correctly, so it is unchanged.
- In `complexity_swap.ipynb`, the claim table still said "a change is proposed" for fig12a, but the record has no such proposal. I removed that phrase.
- The record and `complexity_culture.ipynb` quoted a run time of 28.1 min. Re-runs today printed 26.9 and 27.7 min, so both now say "about 28 min".

**Re-run.** All four notebooks pass, `entry.py check` reports 0 errors, and the fig8 numbers match the record (tau 2.491 vs 2.106, alpha 2.928 vs 2.730, 2 of 2 papers). I did not run the single `python tools/entry.py all` you asked for:
- A detached full run started at 07:28 was killed when its launching command returned, which lost an hour.
- The full set takes too long for one foreground command (2-hour limit), so I ran the notebooks in separate `entry.py run` calls, trimming `entry.yaml` each time and restoring it afterwards.
- Because the run was split, there is no single clean-run stamp covering all four notebooks.

Nothing is committed.
