One outcome changed and no proposals remain open.

**Changed:** `methods-purkinje-count` went from reproduced to partially_reproduced. The round-3 verifier agreed with the proposal:
- **Total:** 249 Purkinje cells, counting the duplicated unit once, against 244 ± 24.4. This part was tested and holds.
- **Split by region:** it matches the paper only under region reading b (104, 74, 71), and reading b was chosen because it matches, so the split is not an independent test. It fails under readings a, c and d.

`blocked_by` stays unset, since the claim is not blocked. I removed the `proposed` block and added a sentence to the claim's notes saying the change was agreed in round 3.

**Kept in step:** these now all say partially reproduced:
- the notebook's conclusion (cell 49)
- the notebook's summary table
- the outcome table in `entries/zhu-2023/README.md`

**Round 3 recorded:** it is under `verifications` in `attempts/zhu-2023-02.yaml`, with one result for this claim. It gives the verifier's reason in its own words and my response.

**Checks:** `python tools/entry.py all entries/zhu-2023` reported 0 errors, and the notebook ran in 2312 s. The re-run printed the same counts: 250 cells (249 with the duplicate counted once), and the same split under each of the four readings. Nothing is committed or pushed.
