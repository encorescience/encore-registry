Round 3 is applied, but the last full run of the notebook failed because the DANDI archive was unstable, and there isn't time for another one before 21:57 UTC.

The verifier agreed with all four proposed changes. I set each outcome to the proposed one and removed its `proposed` block.

| Claim | Outcome before | Now |
|---|---|---|
| ed3d-fragmented-excluded | not_reproduced | reproduced |
| ed3ghi-cell-activity-similar | partially_reproduced | reproduced |
| fig3fg-ventral-recruitment | not_reproduced | partially_reproduced |
| fig5-opposite-side-reward | partially_reproduced | not_reproduced |

No proposals stand. Nothing else in the outcomes changed.

**Other changes**
- **Notes:** each of the four claims' notes now say the outcome was set in round 3. For ed3d, `measured` is now 6.66, the pooled days 1 to 10 value. That is the first value in the criterion's list that falls inside the paper's range, as docs/protocol.md asks.
- **Notebook:** the four result cells and the summary table give the new outcomes. They add the verifier's caveats:
  - ed3d sits close to the edge of the range.
  - ed3ghi tests that there is no difference, on only 7 mice.
  - In fig3fg, one of the two tests passes and the other (LRT) is inconclusive, because its fits did not converge.
  - fig5's alternative test (Wilcoxon) could not pass either, since Holm correction leaves p ≥ 0.156.
- **README:** the outcome table is updated, and the paragraph about pending proposals now says the four outcomes changed in round 3.
- **Round 3 record:** added under `verifications`, with one result per claim (agrees, outcome, the verifier's reason and my response).
- **Questions file:** I added a question for ed3d. The paper's wording fits the days 1 to 20 pooled value, which falls 0.04 points below the range. The verifier's two points about Supplementary Table 2 (fig3fg bins, fig5 tests) were already in `questions/jones-2026.yaml` from round 2.

**Runs**
- The first `python tools/entry.py all entries/jones-2026` passed: 0 check errors, and the notebook ran in 3009 s. Its outputs show the same numbers the record cites (6.66, 0.491, 0.0089, 0.104 and others).
- I then updated the README's run time ("50 in the last run, 62 in the one before"). Because the run stamp covers every file in the entry, I ran it again. Three runs in a row failed on the archive's side:
  - a read timeout from api.dandiarchive.org;
  - the API returning responses that were not valid data, after it had been unreachable from 19:46 to 20:27 UTC;
  - a 503 Service Unavailable on a data read.
- The successful executed copy from 18:45 is still in `executed/jones-2026/`. It was made from the same notebook and differs from the current entry only by that README sentence. But the stamp is gone, so the workflow's run will execute the notebook again. `tools/entry.py check` passes with 0 errors.

Nothing is committed. Untracked dotfiles at the repository root (`.bashrc`, `.idea`, `scripts` and others) were there before and are not mine.
