# Round 3 verification: Yang (2026) on DANDI:000020

In the attempt record (`yang-2026-flexible-02.yaml`), one claim has a proposed change of outcome: join-link. No other claim has one.

| Claim id | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| join-link | reproduced (now partially_reproduced) | Yes | — | See below. |

## Reason for join-link

**The numbers come from the data.**
- **Cell 33** reads which cells fail and the failure messages straight from the per-file extraction records.
- **The failing call:** `patchseq.py:459-468` calls `extract_cell_long_square_features(ds)` with no subthreshold minimum. That is how IPFX's `extract_data_set_features` calls it.
- **Only cells with coarse long squares are re-run.** That is correct. Without a `stimulus_amplitude` column, the default call uses the same −100 pA minimum the main extraction uses, so other cells would come out the same.
- **The failures:** the default call fails in all 83 cells with coarse long squares, each with `'stimulus_amplitude'`. No file's sweep table has that column.
- **The 83 extra cells:** 82 of the 83 extra long-pulse cells in cell 31 are these cells. None of the join's long-pulse cells has coarse long squares.
- **Membership after dropping them:** this attempt has 4,344 long-pulse cells against the join's 4,343. Agreement is 0.9998 of 4,429 rows; only sub-842380590_ses-844965150 differs.
- **Same denominator as before:** the 4,429 rows are the ones the verified analysis used, with one file of the duplicate pair left out. That choice was accepted in rounds 1 and 2.

**The choice was not made to reach the result.** It was found after the fact, by looking into the cells that differed, but there is support for it apart from the join:
- **The claims file names this call.** Reading (1a) of table1-phenotype-spaces names `extract_data_set_features` first. It allows the per-regime parts only as an alternative.
- **The failure has a mechanical cause.** It is a missing sweep-table column, not a threshold that was tuned.
- **The rebuilt space gives the paper's own counts exactly.** It holds 4,344 long-pulse cells. The overlaps are 4,054, 4,336 and 4,049, and there are 4,183 t-typed long-pulse cells (cell 33). These are the paper's printed numbers (Table 1 and the Figure 2 legend), separate from the join's `in_long_pulse` column.

**The criterion is applied as written.**
- **What the criterion asks:** membership "computed here (claim table1-phenotype-spaces)" must agree with the join for at least 99% of cells.
- **Table1 holds under this reading too (cells 27 and 33).** The long-pulse space has 4,344 cells and 42 features. k80 is 10 against 11, within the tolerance of 1.1. The overlaps are within tolerance. So under this reading of (1a), table1 and join-link hold together.
- **The other link conditions are unchanged (cell 33, cell 34 text):**
  - all 4,430 join rows match a file by stem;
  - every matched file agrees with its row on session, subject and genotype;
  - ramp and brief-pulse membership agree for every cell (1.0000).

**Caveat (does not change the outcome).** join-link now rests on a different version of reading (1a) than the one every other claim uses. The analyses of the other claims keep the space built with the −100 pA minimum, which includes the 82 extra cells (1.9% of the long-pulse space). This is stated in cell 34 and the summary (cell 120). Only table1-phenotype-spaces, cohort-label-join and split-half-reliability were checked on the rebuilt space (cells 27, 33, 37 and 53), and their outcomes are unchanged. The record and README should keep saying that the downstream claims were not re-run on it.

I found no place where the claims file misreads the paper on this claim.
