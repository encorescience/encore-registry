There was one open question, on `neural-link`. **The claims file did not change.**

**Question:** should cells be matched to sessions by centre poke times instead of a contiguous run of valid trials, and should the TaskSwitch4repeat sessions of P100 count?

**Answer:** the claim stands, because its statement, quote and expected value match the paper ("n = 3,495 putative single neurons during n = 199 sessions from n = 7 rats").

- **Matching rule:** neither the paper nor its code (commit 0ea8fdb) says how a cell is tied to a session. The contiguous run is the claims file's own rule. The question is right that it has no source, but nothing in the paper contradicts it or supports poke times instead.
- **TaskSwitch4repeat:** the paper names no protocol for the recordings. A code comment mentions only "TaskSwitch4 or TaskSwitch6", so this stays open.
- **For the author (step 1.6):** this is a method detail, not a misreading, and I did not rewrite the criterion after the analysis to one known to change the outcome. The outcome under the written criterion stays. The poke-time matches, with and without TaskSwitch4repeat, are shown as variants, and a deviation should say the contiguous run has no source in the paper. The open point is for the paper's authors.

I did not check the question's figures (67.8%, 97.7%, 194 and 197 sessions), since the reader does not look at the data. `fig5d-behaviour-neural`, which depends on this claim, is also unchanged.

The question is marked `answered: 2026-12-28`. `tools/claims_check.py` reports 23 claims, 23 quotes and 0 problems. Only `questions/pagan-2025.yaml` was edited, and nothing was committed or pushed.
