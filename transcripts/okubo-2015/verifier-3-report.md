# Verifier report, round 3: Okubo et al. 2015 on CRCNS am-3

The attempt record holds 42 outcomes for the 42 claims: 23 reproduced, 9 partially reproduced, 6 not reproduced and 4 blocked. One outcome, ed2qr-pairs-independent, carries a `proposed` change, so I reviewed only that one. I did not re-run the notebook. Cell numbers are 0-based indices, markdown cells included. `docs/protocol.md` is not among my materials, so I judged against the claims file alone.

| claim | proposed outcome | agree | my outcome if different | reason |
|---|---|---|---|---|
| ed2qr-pairs-independent | not_reproduced (now partially_reproduced) | **yes** | – | The criterion needs the pair count and both medians within tolerance, and it gives no partial condition. Only the count fits (10, against 11 ± 1.1). Median r² is 0.119 against 0.072 ± 0.0072, and median MI is 0.083 bits against 0.056 ± 0.0056 (cell 43). With 10 ms bins, all three quantities miss: 8 pairs, 0.139 and 0.098. |

## Checks on ed2qr-pairs-independent

**The numbers derive from the data (cell 43, `hvc.py`).**
- Pairs are neurons of the same bird and day that share sound files.
- The code follows the Methods: participation from 30 ms before onset to 10 ms after offset, squared Pearson r, and MI in bits from the 2 × 2 joint distribution.
- I recomputed both medians from the ten printed rows, and they match.

**The choices were not made to reach the result.**
- The proposed outcome rests on the criterion and on medians that were already in the notebook in round 1. The main numbers have not changed.
- Both rhythmicity bin readings miss both medians.
- From the printed rows, the miss does not depend on one pair or bird:
  - Leaving out any single pair gives r² of 0.118 to 0.121 and MI of 0.077 to 0.090.
  - Leaving out any one of the four birds gives r² of 0.111 to 0.141 and MI of 0.077 to 0.090. The paper has 3 birds.
  - Leaving out the one pair with an HVCp neuron gives 0.118 and 0.077.

**The criterion is applied as written.** Several other criteria in the claims file define a partial outcome, but this one does not. I found no misreading of the paper in this claim. The values, pair count, window and restriction to rhythmic pairs all match the Methods.

**The shuffle test (cell 43) is sound but supplementary.**
- It was added after round 2 and is neither in the criterion nor in the paper, so it should not carry the outcome. The outcome stands without it.
- The count is correct: 6 of 10 pairs have P < 0.05, uncorrected. The null medians are 0.004 for r² and 0.003 bits for MI.
- It shows that participation is not strictly independent in those pairs. It does not refute the paper's wording, "relatively independent", because the paper's own medians were not compared with a null.
- It shuffles across all protosyllables, so slow changes in firing or recording quality over the session could also produce dependence. The notebook does not state this limit.

## Wording to correct

None of these changes the outcome.

1. **Record, `proposed.reason`:** "as the verifier argued in both rounds" is not accurate for the pair count. Round 1 gave the outcome and the numbers only. The argument that the count says nothing about independence first appears in round 2.
2. **If the change is accepted**, these places still give the old outcome or call the change proposed:
   - the record's `outcome` and `notes`
   - cell 44
   - the summary table in cell 145
   - the README, where the claim moves from the "Partially reproduced (5)" row to the "Not reproduced (3)" row, making them 4 and 4
3. **Totals after the change:** 23 reproduced, 8 partially reproduced, 7 not reproduced and 4 blocked.
4. **What the text should keep:** the median r² is still low in absolute terms, at about 0.12. The failure is in matching the paper's values; it does not show strong coordination between neurons.
