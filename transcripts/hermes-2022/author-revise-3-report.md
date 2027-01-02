Round 3 is applied. The one proposed change was accepted, and no proposals are left standing.

**Outcome changed**
- `fig2de-csf-maximum` goes from partially reproduced to **not reproduced**; the verifier agreed.
  - **Why:** the criterion needs both CSF voxels of subject 1 to be local maxima at about the time of the PPG peak. One of the two meets it within 20% of the heartbeat cycle, and neither does within 0.1 s. This holds with either pulse filter.
  - **Removed:** the `proposed` block, the `assumed` mark and the assumption behind the partial outcome.

**How firm it is** (kept in the record notes and the notebook conclusion)
- Under the 20% reading, the failure rests on a near tie in the ventricle voxel, which does peak where the paper says. The outcome means the criterion is not met, not that the paper's description of that voxel is wrong.
- Under the 0.1 s reading, the failure does not depend on that voxel.

**Totals for the 41 claims:** 30 reproduced, 7 partially reproduced, 2 not reproduced and 2 blocked. No other outcome changed.

**Text updated**
- The notebook conclusion and summary, the README row and the attempt notes now match the new outcome.
- Both of the verifier's small wording points are in: the joint shares come from the claim's own seed only, and the paper names no *computable* rule for Figure 2.
- Round 3 is recorded under `verifications` with its one result.

`python tools/entry.py all entries/hermes-2022` passed with 0 errors on the final version (379 s), and the executed numbers match the revised conclusion. Nothing was committed or pushed.
