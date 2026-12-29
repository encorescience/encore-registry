One outcome changed and no proposals remain. The record, notebook and README are updated, but the run failed the 60-minute time limit, which you need to know about.

**Outcome changed**
- **join-link**: partially_reproduced → **reproduced**. The verifier agreed in round 3. With IPFX's long-square analysis called the way `extract_data_set_features` calls it, the analysis fails in the 83 cells with coarse long squares. Without those cells, long-pulse membership agrees with the paper's join for 0.9998 of rows, above the 99% the criterion asks. The long-pulse space then holds the paper's 4,344 cells, its overlaps and its 4,183 t-typed cells.
  - I removed `proposed` and set `measured` to 0.9998.
  - The verifier added a caveat, and the notes and a deviation now state it: join-link rests on a different version of reading (1a) than the other claims, which keep the -100 pA space with 82 extra cells. Of those, only table1-phenotype-spaces, cohort-label-join and split-half-reliability were checked without them.

**Proposals still standing:** none. join-link was the only one.

**Updated to match:**
- the notebook's join-link conclusion (cell 34) and summary (cell 120);
- the README: now 26 reproduced, 3 partially reproduced, 1 blocked;
- the join-link notes and deviation in the attempt record;
- round 3 under `verifications`: agreed, outcome reproduced, the verifier's reason and my response.

**The run:** `python tools/entry.py all entries/yang-2026-flexible` ran twice. Both times every cell executed without error, but the notebook took 62 minutes (3,716 s and 3,727 s), so the tool marked it FAIL against its 60-minute limit.
- Of the 62 minutes, 58.5 went on extracting the files, which run at a steady pace. The README's earlier figure of 48 minutes came from an earlier run.
- The fix would be faster extraction, which means changing the analysis code. That is outside this step, so I did not do it.
- The outputs in the executed notebook match the record (0.9813 and 0.9998 membership; 4,344 cells and the paper's overlaps).
- I changed the README's runtime to say about 62 minutes in these two runs.
- `python tools/entry.py check` reports 0 errors.
- The protocol lets the pull request's checks allow 80 minutes, so they should pass, but the 60-minute limit for the author's own run was missed.

Nothing was committed or pushed.
