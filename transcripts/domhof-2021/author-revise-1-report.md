I've finished the round-1 revision. I re-ran the entry with `python tools/entry.py all entries/domhof-2021`: both notebooks pass, the check reports 0 errors, and the conclusions match the new numbers. Nothing is committed.

**Outcome changes**
- **fig4-granularity-residuals** went from `partially_reproduced` to `not_reproduced`, as the verifier proposed. Its criterion has no partial reading, and the FC modularity ratio (0.544) misses its 0.5 threshold. The notes now say the paper's own wording still holds (all four segregation ratios are below 1), and that the miss rests on a threshold the claims file set, which the paper does not give.
- No other outcome changed: 12 reproduced, 2 not reproduced, 15 blocked as `too_large`.

**Point by point**
1. **Modularity computed on the compressed matrix.** I ran the paper's own `modified_louvain` (commit 92db808) unchanged in a new notebook cell. It returns Q* of the last compressed matrix, as the helper does, with the same partitions and the same Q to 12 decimals. I also added the other reading, Q* of the same partition on the original FC, as a sensitivity analysis. It moves the group medians by at most 0.003 and changes no claim's outcome; for fig7d it gives 47.96% / 35.63% against 47.98% / 35.64%. This is recorded as a deviation.
2. **Gamma vs normal fit (gamma-better-than-gaussian).** I added the concatenated-FC reading: mean KS 0.0379 for gamma against 0.0522 for the normal, gamma better in 16 of 19 parcellations, but per subject in only 1.9% of fits. The outcome stays reproduced, and the notes say the FC result holds only when pooled, not subject by subject.
3. **Closeness of isolated nodes.** The paper's code drops isolated nodes, and the helper follows it. Isolated PL nodes occur in 5 of the 19 parcellations, in 9 to 61 subjects, at most 2 per subject. Recomputing with NetworkX closeness changes no claim's deciding number beyond the third decimal.
4. **Cost estimate.** The models take only SC and PL, so the estimate no longer counts each simulation once per session FC. It drops from about 1.14 million to about 229,000 CPU hours. Even if the paper's compiled code were 100 times faster than my numpy loop, it would still take 2,289 CPU hours, far beyond the 5-hour run.
5. **fig7b.** A new cell checks the part that doesn't depend on the sign of PC2, and it holds: the three shape loadings share a sign and PL efficiency has the other. The claim stays blocked, because the criterion fixes the sign by the goodness-of-fit, which needs the simulations.
6. **Residual ratio duplicating the R² values.** Recorded in the notes; nothing else to change.
7. **Null FC without z-scoring.** The null FC is now z-scored; the values don't change.

**Also added or corrected**
- The BOLD notebook now lists everything in every BOLD zip: only the BOLD series plus `Link.txt`, `Modifications.md` and `Modifications.sh` per parcellation, with no simulated output.
- The `verifications` block holds all 29 claims, with the verifier's reasons and my responses.
- I updated finding 1, the README, the notebook summary, the `inputs` entry and the runtimes (13 and 17 minutes).

**Not done**
- The verifier reported no place where the claims file misreads the paper, so I added no questions to `questions/domhof-2021.yaml`.
- No finding is rated `critical`, so there are no finding reviews to record.
- The new check cell downloads the paper's Louvain code from jugit.fz-juelich.de when it runs, so that notebook now needs that site to be reachable.
- The uncommitted changes to `tools/build_site.py` and `tools/site_assets/app.css` were already in the working tree before this run; I left them as they were.
