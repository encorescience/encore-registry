I've answered every point in the round-2 report and re-run the entry. No outcome changed and I proposed no changes. The clean `python tools/entry.py all entries/jones-2019` run passed (2900 s, 0 check errors), and its outcomes match the earlier test run line for line. Nothing is committed.

**Outcomes**
- The counts stand: 15 reproduced, 8 partially reproduced, 41 not reproduced, 1 blocked.
- Two outcomes are now marked as resting on an assumption, as the verifier asked:
  - `fig3h-ca3-distance-per-bout`: it rests on using the walk-bout column. That column matches the paper's printed day 1 statistic (U = 30; the all-bouts column gives U = 45). Under the all-bouts column, which the claims file's wording describes, the claim would be partially reproduced (day 3 R = -0.764, p = 0.045).
  - `figs4ab-aging-increase`: it rests on the claims file's 3 tapers. The notebook now also runs the code's 5 tapers, under which 2 of 3 increases hold before adjustment and the claim would be partially reproduced.
- The stated assumptions of two claims are now complete:
  - `ca1-dg-not-predictive` also rests on the taper count (with 5 tapers, 1 of 44 correlations has p < 0.05).
  - `fig2i-memory-precision-score` also rests on z-scoring over all mice; with the apoE4-only z-score, p = 0.052.
- I kept the claims file's readings and did not propose new outcomes. The walk-bout column is the one the paper's printed statistic supports, and the taper count stays until a reader answers.

**Added**
- **CA3 sites taken across ages (the verifier's open point B1).** `swr.py` now keeps slow gamma power for every working Cohort 2 site. All 22 replication and Figure 4 CA3 claims now also run on every site labelled CA3 at any age of a mouse (7 apoE3 and 13 apoE4 mice at 13-17 months). That gives the same outcome for all 22, shown in a new table before `robust-single-point`.
- **`robust-single-point`.** Its second table now includes the two partially reproduced correlations the verifier named (fig2i and figs3ij). Now 4 of 8 correlations lose significance when one mouse is removed; the outcome is unchanged.
- **New printed output for two summary statements.** The data check now prints that Cohort 1 mouse 1585 has no water maze data (euthanized) and that ear tags 1386 and 1388 are each used by one apoE3 and one apoE4 mouse. No output covered these before.
- **Question for a reader.** I added a second question to `questions/jones-2019.yaml`: which distance-per-bout column method D means. The paper's script writes all four of its columns under the name the claims file gives. The taper question was already there.

**Corrected**, in both the notebook and the record:
- `screen-features-independent`: the 5 SD-timed values are R = -0.630 and -0.627.
- `fig4jk-young-ca3-apa`: the other readings give R from -0.103 to +0.009.
- `fig2g-ca3-probe1-crossings`: the per-session 5 SD-timed value is partially reproduced; only the pooled one is not.
- `table-s4-30-comparisons`: the claims file gives no direction for these comparisons, and all three significant correlations run opposite to the paper's relationships in the aged mice.
- Summary: ten unlinked Cohort 2 mice, not seven.
- The 6-9 month water maze ID finding: the IDs match the Bumetanide-control lines (10 of 12 and 3 of 6) and none of the apoE3 or apoE4 lines (0 of 13 each).

The record has a round-2 entry under `verifications` for all 65 claims. The verifier agreed with 61 outcomes. For `fig3h`, `figs4ab-aging-increase` and `ca1-dg-not-predictive` it named no outcome of its own, so none is recorded. For `fig2i` it accepted the partial outcome as borderline. Its reasons are quoted or closely paraphrased, with my changes under `response`. The README and Summary now include a note on this revision.

Not done: nothing that was asked.
