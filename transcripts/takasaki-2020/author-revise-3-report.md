I've applied the round-3 review. `python tools/entry.py all entries/takasaki-2020` passes: the check reports 0 errors and the notebook ran in 2396 s. Nothing is committed.

**Outcome changed**
- **mouse-variability-deep:** blocked (data_missing) → **not_reproduced**. The verifier agreed, so `proposed` is removed. A range across experiments only exists where more than one experiment imaged a depth. Using only those depths, deep variability is 0.82 to 1.45 times the shallow variability, short of the required twice, with dark current subtracted. The claim needs both measures, so the missing direction match can't change the result.

**Proposal that stands**
- **depth-limit-equals-balance-depth:** stays **blocked** (data_missing), and the proposal to change it to reproduced stays on the outcome, with the verifier's view added to its reason. The verifier withdrew its own round-2 recommendation. It read "still at 80%" as meaning the measure has not yet fallen below 80%. All 80 passing combinations use a ROI-match depth of 450 µm, where the match has climbed back above the threshold after falling below it at 400 µm.
  - I added that reading to the notebook cell (`claim:depth-limit-equals-balance-depth`). It puts the match depth at 350 µm under every reading. Of the 768 combinations, none hold whatever the direction match gives, 256 fail whatever it gives and 512 stay open. So the claim can't be decided without the direction match.
  - The notes, the notebook conclusion and the summary now say which reading of "still" is used and that the outcome turns on it.

**Other updates**
- **Notebook summary:** now 11 reproduced, 5 not reproduced and 7 blocked.
- **Notebook header and README tables:** updated to match.
- **Round 3 in `verifications`:** one result for each of the two claims reviewed, with the verifier's reasons in its own words and my responses.

`git status` shows untracked files I didn't create, such as `.bashrc`, `.idea` and `scripts`. I left them alone.
