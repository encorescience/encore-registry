The revision for `prentice-2016-01` is done, and nothing is committed or pushed. The final `entry.py all` run passed all seven notebooks, finishing at 14:40 UTC, and `check` gives 0 errors. The conclusions and the record match the new numbers.

## Outcomes
The totals are now 30 reproduced, 8 partially reproduced, 8 not reproduced and 1 blocked. The verifier had 29, 9, 8 and 1.

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig7f-spike-count-distribution` | partially | **not reproduced** | I agree with the verifier. The criterion's only test fails in the tail, at k = 22 and 23. |
| `fig9-ln-model-6-modes` | not reproduced | **partially reproduced** | I agree with the verifier. With a grid point at 25 modes, the best is 25 (full HMM) or 20 (mixture), against 60 for the real data. Two of four further seeds give 30, so it is marked seed-sensitive. |
| `fig9-checkerboard-50-modes` | reproduced | **reproduced (kept)** | The verifier says partially, and the disagreement is recorded. The paper describes this as a fit to the non-repeated data, where both likelihoods are best at 60 modes. Some other readings fall outside the range, and the notes say so. |

## Added
- **Figure 9 and Figure 2d:** I added finer and wider grids, folds of single bins, and folds that keep repeats together. Figure 2d and the whole-recording analysis are now in a new notebook 7.
- **Half the iterations:** these results are now in notebooks 2 to 5 and 7.
- **Receptive field radii:** the paper's error formula comes out 11 to 15 times too small on known fields. It still decides the outcomes, with a bootstrap shown beside it. The bootstrap would change two claims:
  - `figs4-independent-modes-match-cells` would go from blocked to reproduced.
  - `fig10-union-intersection-size` would go from partially to not reproduced.
- **Smaller checks:** these cover K-pairwise convergence, two more recordings for Figure S2, repeats aligned to their own onset, and the random partition mismatch.
- **Record:** all 47 claims have a round-1 verification entry. Two findings were extended, and one new one was added at the end.
- **Question for a reader:** `questions/prentice-2016.yaml` asks whether the dwell-time criterion should also list 20 ms × p/(1 − p).

## Corrected
- The Figure 6a note wrongly said a less converged K-pairwise fit would score lower.
- The note on the LN filter wrongly described which frames each bin uses.

## Not done
- **Figure S2 at full size:** I ran 5 sizes and 2 repetitions, not 13 and 10, to save time.
- **Whole checkerboard recording on all ten folds:** I ran one ordinary fold and four with repeats kept together. The best number of modes there is still not located: one is at the edge of the grid, the other is flat from 70 to 130.
- **White-noise efficiency:** 0.53 against the paper's 0.44 stays unexplained, because the deposited fit does not match the recording.
- **Main figures:** only their legends are available, so nothing was compared with the plots.

`tools/build_site.py` and two files in `tools/site_assets/` also show uncommitted changes. They are not part of this revision and I did not touch them, so check that the workflow should commit them.
