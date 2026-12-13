I answered every point in the round-1 report, re-ran the entry, and recorded the round under `verifications`. The clean run (`entry.py all`) passed in 58 minutes, and `entry.py check` reports 0 errors. The record now has 25 claims reproduced, 4 partially reproduced and 1 blocked.

**Outcomes changed**
- **split-half-reliability: partially reproduced → reproduced, marked `seed_sensitive`.** The criterion and the paper's code draw the random split with seed 0 for every cell; I had used the claim's seed. With seed 0 the counts match the paper exactly: 3,598 cells, split 3,111 odd/even, 129 interleaved and 358 random. Every value is now within tolerance. With the claim's seed only 16 random splits succeed and the outcome would be partial.
- **fig4-alternative-panels: partially reproduced → reproduced.** I agree with the verifier: the criterion's condition for "reproduced" holds as written. The two rank-range values outside tolerance are stated in the notes.

**Added or corrected**
- **Helper error fixed.** Each regime is now extracted on its own, so all 4,430 joined files are processed and agree with the join.
- **Duplicate recording.** One of the two files holding the same recording is now left out, so it counts once. Counts move by one cell.
- **Literal sweep filter, now actually run.** It fails in all 680 cells tried, a fixed one-in-three sample of the 1,958 cells with a stopped sweep. That leaves 2,468 long-pulse cells (at most 3,746), which would make table1 partial. The sample keeps the notebook under the time limit; a full pass while preparing gave the same result but supplies no number in the record.
- **The 83 extra long-pulse cells.** A new cell compares them with the rest: a median of 29 long squares against 12, and fewer stopped sweeps. The outputs do not explain why the paper excluded them, so I added that as a question in the `methods_unavailable` finding.
- **Reader check.** The fast reader and IPFX's own reader give identical features on 12 of 12 files. I corrected the unreadable-files text: IPFX's reader fails on those four files too.
- **Package versions** are now printed, and the 828 files that do not split are explained (825 fail the f-I fit).
- **More variants.** A stable-sort variant of A_t shows its spread comes from pair sampling, not tie ordering. I also added the long-pulse values with 11 components. None changes an outcome.
- **Mislabelled variant removed** in ttype-beyond-cre: every t-typed cell has a Cre line, so it was the same data.
- **WGCNA cell counts** are now computed: 3,984 and 3,980, both within tolerance.
- Findings 2 to 4 are updated to the new numbers, kept in their order.

**Not done, and why**
- **wgcna-mobility-within-type stays blocked as `not_runnable`.** The verifier said that code is not allowed, but the protocol (author step 1.5) lists it for exactly this case.
- **IPFX version of the Allen pipeline not run.** One locked environment holds one IPFX version.
- **Only two seeds for the random split.** Seed 0 and the claim's seed were run; the other four offsets did not fit the time limit.
- **No reader questions added.** The verifier reported no place where the claims file misreads the paper.
- **The notebook runs near the 60-minute limit.** The first clean run took 3,610 s and failed the check. I trimmed it to 3,489 s.

Nothing was committed.
