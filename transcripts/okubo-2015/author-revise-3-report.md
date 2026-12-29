One outcome changed after round 3, and no proposals are left standing.

**Changed:** `ed2qr-pairs-independent` goes from partially reproduced to **not reproduced**. The verifier agreed with the change, and I removed `proposed`.
- **Criterion:** it asks for the pair count and both medians within tolerance, and has no partial condition.
- **Result:** only the pair count fits.

| Quantity | This attempt | Paper |
|---|---|---|
| Simultaneous rhythmic pairs | 10 | 11 ± 1.1 |
| Median r² | 0.119 | 0.072 ± 0.0072 |
| Median mutual information (bits) | 0.083 | 0.056 ± 0.0056 |

With 10 ms bins, all three quantities miss.

**Totals:** of the 42 claims, 23 are reproduced, 8 partially reproduced, 7 not reproduced and 4 blocked. This matches the verifier's count.

**Text updated:** the notebook's conclusion and summary table, the README and the attempt notes give the new outcome. Following the verifier's comments, the notebook conclusion and the attempt notes also say that:
- the median r² is still low in absolute terms, so the failure is in matching the paper's values and does not show strong coordination between neurons;
- the shuffle test is supplementary and uncorrected, and the outcome does not rest on it;
- slow changes over the session could also produce the dependence the shuffle test finds.

The inaccurate phrase "as the verifier argued in both rounds" went out with the proposal.

**Record:** round 3 is under `verifications`, with one result giving the verifier's agreement, outcome and reason, and my response.

**Checks:** `python tools/entry.py all entries/okubo-2015` passed with 0 errors, and the notebook ran in 1,143 s (about 19 minutes). Compared with the previous executed copy, the printed text output differs only in run times, download speed and blank lines. Nothing was committed or pushed.
