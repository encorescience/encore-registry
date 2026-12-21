I checked and corrected `claims/perrenoud-2022.yaml`, and it is ready for an attempt. Nothing is committed.

**Checker result:** `claims/perrenoud-2022.yaml: 28 claims, 28 quotes, 5 statistical values, 0 problems` (7 statistical values before I removed two entries).

I also downloaded the paper's Matlab code from Zenodo (10.5281/zenodo.6723946) and read it, because the criteria lean on it. The S1 Table worksheet matches what the file says: the only p below 0.05 is VGluT1 with CR (0.0098). Most code descriptions in the file are accurate. The exceptions are the changes below.

**Changes, by claim**
- **figs8-rmp-csat-bias:** removed the statistics entry (p < 0.05). The paper gives no p-value here, only "very significant", so the bound was made up.
- **figs8-twelve-differences:** removed the statistics entry (p < 0.05). That value is the threshold used to count the 12 parameters, which is a method, not a result.
- **fig3a-cluster1-mossy-like and fig3a-cluster2-som-npy:** Script2 computes the cluster means and Mann-Whitney tests by applying a 51-cell mask to the full 147-row matrix. Matlab then takes the first 51 rows, which are the GABAergic cells only if the matrix lists them first. I added two readings: the cluster's own cells (main) and the code's indexing (variant).
- **fig4ab-cortex-four-clusters:** the criterion forced 4 clusters, as the code does, so the claim could not fail on cluster count. The Results say the same method (Thorndike's) was repeated. The count is now judged by that method, with the values still computed at 4 clusters.
- **fig4c-projection:**
  - The criterion now follows Script6 (the GAD set, with the RMP/Csat open detail) instead of Script5. Script6 draws a figure with Fig 4C's layout, and the paper reports Fig 4C after RMP and Csat were dropped.
  - The Kruskal-Wallis test assumed each cell has one marker, but markers co-occur. I replaced it with one rank-sum test per marker (cells with against without it).
- **fig4d-pc1-misaligned:** the reference PC1 now comes from the cortical cells with GAD = 1, which is how Script6 selects them.
- **fig5-mahalanobis:** the paper disagrees with itself on the null draw size. The legend, Methods and code use the number of hilar cells with each marker; the Results say 51. I named the conflict and the criterion follows the legend and code.
- **fig3e-correlational-structure:** the statement covers cluster 1 but the quote did not. I added the legend sentence that does.
- **Header, RMP/Csat open detail:** the code drops column 9 as Csat, but in the paper's parameter order the 9th is msat and Csat is the 10th. The file now says to confirm column 9 from the column labels and to drop RMP and Csat by label.

**Still open**
- The paper's main conclusion (PV, NOS1 and CCK neurons lack distinct electrophysiology) has no claim of its own. Three existing claims cover it: fig2e-scrambling, fig4c-projection and fig5-mahalanobis.
- Several criteria use measures the paper never defines: the histology distribution claims, fig2d-pca, fig4c, fig5bc and the cosine bound in fig4d. Each criterion says so, and results on them rest on that choice.
- Hilar cluster 2 has 15 cells in the Discussion and 14 in the Results. The file uses 14, since 7 + 14 + 30 = 51.

All of this is recorded under `checks` with `ready: true`.
