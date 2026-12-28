Both answers amended the claims file, and three claims moved from partially reproduced to reproduced. The attempt now has 22 claims reproduced and 6 partially reproduced (it was 19 and 9), and no outcome rests on an assumption any more.

The entry is locked, its check gives 0 errors, and the notebook ran clean in 94 s. The handover package is in `executed/perrenoud-2022/handover/`. I did not verify my own work, and nothing is committed or pushed.

## Question 1: silhouette distance (`fig2abc-three-clusters`)
**Answer:** changed. Silhouettes use squared Euclidean distance, the default of the Matlab call in the paper's scripts. Euclidean distance is now a variant.

| Claim | Earlier outcome | Outcome now | What changed |
|---|---|---|---|
| `fig2abc-three-clusters` | partially reproduced | **reproduced** | The mean silhouette is 0.2936, not 0.172 (paper 0.294). None is negative, and one cell is reassigned. |
| `fig2e-scrambling` | partially reproduced | **reproduced**, seed sensitive | CCK is no longer an extra significant marker. The 10 electrophysiological parameters are the same as before. |
| `fig2f-parameter-subsets` | partially reproduced, on an assumption | **reproduced** | The silhouettes are 0.234 and 0.104, not 0.137 and 0.067, and match the paper. |

`fig2e-scrambling` is fragile. The claim's own seed gives the paper's exact marker set, but only two of the five seeds do. Two others add CCK, and one adds CCK and loses VGluT1.

## Question 2: k-means online phase (`fig2f-parameter-subsets`)
**Answer:** changed. Claims are judged on the batch phase only, Matlab's documented default. The online phase is now a variant.

This also applies to the three claims above; the reassignments in `fig2f-parameter-subsets` stay at 0, 14, 12, 15 and 5, as in the paper. The other nine claims that use the clusters keep their outcomes and measured values:

| Claim | Earlier outcome | Outcome now |
|---|---|---|
| `fig4c-projection` | partially reproduced, on an assumption | partially reproduced, no assumption |
| `fig2d-pca` | reproduced | reproduced |
| `fig3a-cluster1-mossy-like` | partially reproduced | partially reproduced |
| `fig3a-cluster2-som-npy` | partially reproduced | partially reproduced |
| `fig3a-cluster3-heterogeneous` | reproduced | reproduced |
| `figs6-cluster1-with-glutamatergic` | reproduced | reproduced |
| `s1table-no-marker-association` | reproduced | reproduced |
| `fig3e-correlational-structure` | reproduced | reproduced |
| `fig4ab-cortex-four-clusters` | partially reproduced | partially reproduced |

`fig4c-projection` still misses by a thin margin: PV cells differ on PC1 at p = 0.0465. With the online phase it would be p = 0.0504 and every part would hold.

## Still open for the paper's authors
The paper does not name its Matlab version, and the defaults were read from today's documentation. I reworded the existing finding on this to ask whether their version had the same defaults. With an online phase, the outcomes of `fig2abc-three-clusters`, `fig2e-scrambling`, `fig2f-parameter-subsets` and `fig4c-projection` would differ.

The notes of all 12 affected claims say what the answers changed. The helper module, notebook, README and attempt record are updated to match.
