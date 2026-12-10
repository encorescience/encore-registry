I checked `claims/arbabi-2023.yaml` against the paper and the authors' code (github.com/keon-arbabi/patch-seq-microglia at bb5c0e2), made 11 corrections and added the `checks` entry. The file is ready for an attempt.

**Checker result:** `claims/arbabi-2023.yaml: 28 claims, 28 quotes, 32 statistical values, 9 problems`. All 9 are p-values the checker could not match because the text prints them as "4.3 ∗ 10 −6". I read each one in the text and they match. All quotes passed.

**Changes, by claim:**
- **Header:** it said the per-cell IPFX feature tables are not in the code repository. Copies are committed under `data/processed_ephys/`.
- **fig1-umap-clustering-by-contamination:** the criterion called the gene filter open and took it from the plotting code. The clustering code itself sets the gene filter (^LOC, ^MT-, ^RP, ^BC, -PS) and the Seurat settings (normalization at 1e6, PCs 1 to 20, mouse resolution 0.5). The criterion now uses them.
- **fig1eh-mean-contamination-scores:** added the Scala SDs (0.14 and 0.14), which the paper prints next to the Berg and Gouwens SDs already expected.
- **fig2a-donor-differences-human:** removed an `n` under statistics that came from the code, not the paper. Noted that the code keeps only cells whose donor is in `pathology_scoring.csv`.
- **fig2c-break-in-time and figs2b-seal-resistance:** the paper gives R without naming the test. I removed "Pearson" from the statements; the statistics now say the test is not named, with Pearson from the code.
- **fig2f-human-variance-partition:** the criterion required IBA1 and GFAP each under 1%, which the text does not say; that condition is dropped. Added the Methods rule excluding t-types with fewer than 20 cells. The human code does not apply it, so the code's version is a variant.
- **fig2f-gouwens-variance-partition:** added the same 20-cell t-type rule.
- **figs5c-scala-ttype:** stated how the code groups Scala t-types, and that its Kruskal-Wallis test is commented out.
- **figs5d-gouwens-scala-matched-types:** the criterion called the per-type summary open. The code uses the median, which is now followed, with the mean as a variant.
- **fig3c-human-enrichment:** the criterion called the background gene set open. The code calls hypeR with its default background for these gene sets, which is now followed. Also added that the code keeps only Olah genes found in the Patch-seq differential expression table.
- **fig4def-mouse-pvalb-sema3e:** the paper says higher contamination goes with "greater failure" to sustain firing, not that one example cell fails and the other does not, so I reworded the statement. The firing measure in the criterion is not from the paper and is now marked as a standard choice.

**Still open:**
- Figures S4B, S4C and S2A have no claim. They are robustness checks in the supplement, which was not supplied.
- The Methods name both DESeq2 and Wilcoxon for the differential expression test.
- The Figure 2F legend says access resistance where the Results and Methods say seal resistance.

These last two remain variants in the criteria.

The file is not committed, as you asked.
