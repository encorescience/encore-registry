The one answered question changed a word in the claim but no outcome: `fig5b-adaptation` is still reproduced on an assumption. The final clean run passed in 20 minutes with 0 check errors. The lock is current and the handover is written. Nothing was committed or pushed, and I did not verify my own work.

## The question: `fig5b-adaptation`

**Asked:** should the readings of the adaptation measure include 1 minus the ratio of the last to the first bin? The three listed readings cannot give the paper's values.

**Answer:** the reader changed "adaptation" to "adaptation ratio" in the statement. The expected values, readings and criterion stay as they were. The paper leaves the formula open, so it is for this attempt to settle as an assumption.

| Claim | Earlier outcome | Outcome now |
|---|---|---|
| `fig5b-adaptation` | Reproduced, on an assumption | Reproduced, on an assumption |

- **Result:** with 1 minus the ratio, the medians are 0.775 and 0.68 for EXC (LPFC and V1; corrected p = 0.0080). For FSI they are 0.46 and 0.585 (p = 0.011). NFSI do not differ (p = 0.42).
- **What it rests on:** none of the three listed readings meets the criterion. The plain last-to-first ratio gives the opposite directions.
- **New check:** I compared each reading with the paper's own value for each cell. 1 minus the ratio agrees in 78.7% of 450 cells, and the listed readings agree in 0.4 to 12.2%.
- **Corrected wording:** the record had said the paper's measure "equals" 1 minus the ratio, which was too strong. The notes, deviation and finding now give the 78.7% and the passages on both sides. The finding asks the paper's authors to confirm the formula.

`fig5d-burst-adaptation-correlation` uses the same readings; it is still partially reproduced, with the same numbers.

## Two other changes to the entry

- **Classifier results depended on the processor.** My first re-run, on this runner's processor, moved `fig3d-ppv` across its limit with the same code and seeds. The share of true EXC among predicted NFSI went from 24.47% to 24.07%, against a limit of 24.09%.
    - `marmo.py` now fixes the instruction set, chosen before I saw its result. That gives the original numbers again.
    - `fig3d-ppv` stays partially reproduced and marked seed-sensitive, and its notes say how close it is. The verifier should look at this one.
- **Slow downloads.** Some connections to the archive slowed to a trickle; that first re-run took 49 minutes. The helper now drops a slow connection and resumes the download. Four files I checked match the archive's checksums.

All other printed results match the earlier run. The totals are unchanged: 17 reproduced, 15 partially reproduced, 3 not reproduced and 4 blocked.
