**Checker result:** `claims/chang-2023.yaml: 49 claims, 49 quotes, 183 statistical values, 0 problems`

The file is **ready for an attempt** (`ready: true`). I read it against the full paper and the linked code at the cited commit. I did not open the dataset's data. Statements, quotes, sources, statistics, expected values and ids are unchanged; every fix is in a criterion or the header.

**Changes**
- **`disc-thit-tfa-similar`** and header: the file said the code for this test is not in the repository. It is the last section of `Figure_1/CM_zScore.m`. That code settles the bins, the 1000 shuffles, the one-tailed p and the correction, so the two readings are now one method. More permutations is a variant.
- **`fig3s1a-svm-rule-decoding`** and header: z-scoring was credited to the Methods, but only the code does it. The Methods' soft normalization is now the main result and the z-score a variant. This can change a support vector machine's result.
- **`fig5b-first-hit-near-cue`**: what the printed 88 and 91 switches count is open, so three readings are now named. The bars in Figure 5b add up to only 63 and 74 blocks. This suggests the printed totals include each session's first block.
- **Header, affecting the `fig4c`, `fig4e` and `fig4f` claims**: a PCA that removes the mean is now a variant, because only the code shows the uncentered version.
- **`fig6c-motor-prestim-tactile`**: the laser-only lick limit now separates the Methods' rule (not above the hit rate) from the code's (below it).
- A few other criteria were only re-wrapped.

**Coverage:** each main finding has a claim, and none comes from outside this paper. I added no claims.

**Still open** (recorded under `checks`)
- **`fig3s1a`:** which responses set the mean and range of the soft normalization for a decoder.
- **`fig5b`:** which blocks the 88 and 91 count, and what "immediately after" the cue means.
- **`fig5d`, `fig5e`, `fig5s1`:** the paper says fraction of trials classified, but the code ranks the mean posterior probability. The paper also does not say how the discriminant handles neurons duplicated by resampling.
- **`fig1g`, `fig1s1k`, `fig1s2b`:** the paper names no test, so these criteria rest on the figure's intervals or on a factor of 100 for "orders of magnitude".
- **Figure supplement legends:** they are not in the supplied text, so I checked panel letters only against the Results and the code's README files.
