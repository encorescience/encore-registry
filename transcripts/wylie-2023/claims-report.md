I wrote no claims. The paper's supplement is not in `paper/`, and its main results rest on it, so I stopped as step 1 of the Reader section says. `claims/wylie-2023.yaml` does not exist.

**Text read**
- **Paper:** `paper/10.1111-ejn.15899.txt`, the PubMed Central version (PMC9970048). It has the full main text, Methods, Table 1 and the legends of the main figures. There is no PDF, and `papers/manifest.yaml` records 0 supplements.
- **Code:** `koreywylie/Analyses_toolbox` at commit `af4231d`. It holds one file, `dCov_fns.R`, which computes the distance covariance statistic only. It has no permutation, clustering, network or composite score code.

**What is missing**
- **Tables S1 to S5 and S7:** the sizes and MNI coordinates of the significant connectivity clusters for all six cognitive domains. The main text names the regions but gives coordinates for one cluster only.
- **Table S6:** the clusters for the one positive gray matter result (visuospatial scores).
- **Figures S1 to S3:** the maps of the networks and noise components. They are needed to match a new ICA to the paper's named networks.
- **Figure S4:** the networks behind the visuospatial clusters.
- **Figure S5:** the global cognition clusters.

The one printed coordinate shows why this matters. The sentence names a left thalamus cluster and a right cerebellum cluster, then gives x = −18, y = −28, z = 14, k = 27 without saying which it describes. The position fits the thalamus, and Table S7 would settle it.

This was a judgement call. The main text alone could support the five "no gray matter association" findings and region-level versions of the others. I stopped because those criteria would be fixed without the paper's own results tables.

**Counts:** 0 claims, quotes, statistics and criteria.

**Details the paper leaves open**

No readings are fixed in a file. These are for the next reader to check against the supplement:
- **Censoring:** the motion threshold for dropping time points is not given.
- **Cognitive scores:** how results were pooled over the five imputations is not given, nor are the imputation settings.
- **Covariates:** age, sex and education were regressed out, but the text does not clearly say whether from connectivity, scores or both.
- **Permutation test:** the modification of the Nichols and Holmes test is described only briefly. Cluster adjacency and the gray matter mask are not defined.
- **ICA:** the random seed and any stability runs are not given, nor is the template matching cut-off.

**To unblock:** add the supplement (Figures S1 to S5, Tables S1 to S7) to the paper store and rerun the reader. The article PDF would also help, because the links between networks and clusters in Figures 2 to 5 are only partly in the text.
