**Checker:** `claims/lecca-2020.yaml: 40 claims, 40 quotes, 60 statistical values, 0 problems` (after the edits).

I read the main text, Methods, legends and supplement, and looked at Figures 1 to 4 and S2 to S4. I also recomputed the chi-square tests, most of the t tests, the correlations, the ANOVA degrees of freedom and the decoding p-values. Expected values match the paper, every main finding has a claim, and nothing comes from another source.

**Changes**
- **`figs2l-gfp-no-transients`**: the ANOVA verdict now uses 0 to 7 s; it used -3 to 7 s. The printed degrees of freedom imply 71 time points, which 0 to 7 s gives in 0.1 s steps. The other window is shown as a variant. The area-under-curve test keeps the whole plotted curve, as the Methods say.
- **`figs2e-frontal-looming-no-response`**: the verdict now uses 0 to 0.5 s, for the same reason (51 points at 100 Hz). The evidence is weaker here, because 51 points also fit the wider window in 20 ms steps.
- **`fig4c-decoding-all-neurons`**: the printed p-values are twice those of a two-sample test with 494 degrees of freedom and do not follow from the printed 247. This supports the two-sample test already in the criterion, and is now noted there.
- **`figs4c-single-trial-reliability`**: "unreliably" was stronger than the paper's "variable", so I reworded the statement.
- **`fig3c-eight-clusters`**: the file called it open whether the silhouette score is taken on the component scores, but the Methods say it is. The affinities and the choice of their parameters are now named as assumptions.
- **Header**: added the ANOVA evidence, the Figure 4C finding, and a new inconsistency. Figure 3B shows 46 neurons from one mouse, which matches none of the per-mouse counts in Figure S4F.

**Still open (recorded under `checks`)**
- The ANOVA and area-under-curve windows and the sphericity correction are not stated in the paper.
- The spectral clustering affinity, its parameters and the range of cluster numbers are not stated. The paper cited for the procedure, Namboodiri et al. (2019), was not supplied. The cluster claims depend on this unless the dataset includes the paper's cluster labels.
- The paper gives no test for four qualitative cluster claims: clusters 1 to 5 following the bulk signal, 7 and 8 being weak, the pre-action difference in 3 and 6, and no locomotion response. Their criteria are the file's own choices and say so.
- The rostral/caudal line, the shadow zone borders, when the distance is taken, and how off-looming episodes were chosen are not given.

**Ready for an attempt:** yes (`ready: true`). Nothing was committed or pushed.
