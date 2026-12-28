**Round 3 verifier report: gonzalez-2024-01**

The attempt record has 30 outcomes, and two of them carry a `proposed` change: fig7g and fig7h. I reviewed only those two. I worked from the printed outputs, `tma.py`, the claims file and the paper text, and re-ran nothing. `docs/protocol.md` is not among my materials. I therefore read "partially reproduced" as this record already uses it, for example for methods-lookahead-encoder-best: part of the criterion holds and part fails.

| claim | proposed outcome | agree | my outcome if different | reason |
|---|---|---|---|---|
| fig7g-hd-cluster-remaps-more | partially_reproduced | yes, as a weak partial | – | Cell 91. **Met:** cluster 0 has the most negative mean score for both cue (−0.717 against −0.624 and −0.626) and reward (−1.289 against −1.024 and −0.859), under all five seeds. **Not met:** the interaction has p = 0.057 (0.057 to 0.19 over the seeds). The reward intercept's CI reaches +0.093 and is above zero under every seed. The cue CI is NaN under the claim's seed, and below zero under the other four. |
| fig7h-hd-cluster-encoder-scores | partially_reproduced | yes | – | Cell 94. **Met:** cluster 0 has the highest mean score (0.178 against 0.086 and 0.063) and the highest for each of the four scores, in all six runs. **Not met:** the cluster LRT is 4.05, df 2, p = 0.13 (0.12 to 0.19 over the runs), against the paper's 13.89, p = 0.00096. |

**Checks common to both**

- **Numbers derive from the data.**
  - Cell 89 joins the paper's match table to the dandiset by unit name. All 274 rows found also match on uuid and session, which agrees with my own round-1 count.
  - After the session rule, 255 rows remain (185 matched units, 212 distinct Tree-Maze units, all isolated).
  - The scores are those already computed for fig2d and fig4d (cell 21) and for fig3d and fig5 (cell 8). They were not recomputed for these tests.
- **Choices were not made to reach the result.**
  - The claims file fixes the clusters, model formulas, random structure, seeds and the |R2| > 1 exclusion.
  - The five seeds and the 10-fold run are the ones used elsewhere in the notebook.
  - The 50-trial rule is the paper's inclusion rule and predates this analysis.
  - The failed tests are reported as failed, and no variant is used to claim a full reproduction.
- **Criteria are applied as written.** Neither outcome depends on the seed: the failing LRTs fail in every run.
- **Quoted numbers** in the `proposed` reasons, the record's notes and cells 92 and 95 match the printed outputs.

**Caveats that should go in the notes (neither changes an outcome)**

1. **fig7g, the direction is not consistent across subjects (cell 91, by-subject table, seed+4000).**
   - Li supplies 74 of cluster 0's 113 rows.
   - For reward, cluster 0 is most negative only in Li. In Cl and Ne it is the least negative cluster (−0.675 against −0.958 and −0.924; −1.288 against −1.478 and −2.229).
   - For cue, cluster 0 is most negative only in Cl. Some of the other clusters' cells are very small (2 to 8 rows).
   - The pooled ranking may therefore partly reflect which animal the units came from. "The effect is present in its direction" is true of the pooled means the criterion asks for, but not of the subjects. Cell 92 mentions only Al and Ca and should also say this.
2. **fig7g, the variants should not carry weight.**
   - The `proposed` reason cites intercepts under the fig7g random structure, and the notes add Wilcoxon tests. Neither is in the criterion, and the Wilcoxon test ignores subject and session.
   - The outcome stands on the cluster ranking alone. By the criterion, "reward remapping remains significant" is not met, and the cue part is undetermined under the claim's seed.
3. **fig7h, "about twice the mean encoder score" is a raw comparison.**
   - The mixed model's cluster coefficients are much smaller: −0.016 for cluster 1 and −0.045 for cluster 2, against raw differences of about −0.092 and −0.114 (cell 94).
   - Most of the raw gap is therefore absorbed by the model's subject, session and match terms. The sign still agrees with the claim. The notes should give these coefficients.
   - No by-subject table is printed for fig7h, so I could not check whether Li dominates here too.
4. **Sample size.**
   - The tests use 255 of the table's 306 rows (fig7g fits 253 rows, 184 units). Of the rest, 32 are absent from the dandiset and 19 are dropped by the session rules.
   - No variant restores any of the 19 rows, so I cannot say whether they would move p = 0.057 across 0.05. The deviations list the dropped rows but do not state this limit.

**On the claims file and the paper (reported, not corrected)**

- I found no misreading of the paper in the fig7g or fig7h entries. The quotes and statistics match the text.
- The fig7g interaction tests whether the cluster difference depends on remap type (cue or reward). It does not test directly whether cluster 0 remaps more overall. The cluster main effect does test that, and it is not significant in the paper (p = 0.47) or here (p = 0.85). The claims file follows the paper, but a significant interaction alone would not establish the stated claim.
- The match table has 98, 59 and 60 units in clusters 0, 1 and 2, while the paper gives n = 59 for cluster 2 (cell 89). The record already lists this as a finding. It does not affect cluster 0.

**Conclusion:** I agree with both proposed outcomes, partially_reproduced for fig7g and for fig7h. I recommend adding caveats 1 to 4 to the notes.
