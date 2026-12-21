I wrote `claims/perrenoud-2022.yaml` with 28 claims, and `tools/claims_check.py` passes it with 0 problems. Nothing is committed.

**Text read.** The version of record, from Europe PMC's open access text (PMC9269967): main text, Methods, figure legends and the legends of supplementary figures S1 to S9. S1 Table (the `.docx`) was read from its embedded worksheet. No PDF page was opened; S1 to S9 are images, so no number comes from them. The extracted text has no Data Availability statement.

**Code read.** Zenodo 10.5281/zenodo.6723946 (revision 2), which the Dryad record links: 6 analysis scripts in Matlab, a junction-potential script, and a folder of helper functions. It settles most method details: z-scoring, Ward clustering then k-means, the rule for the number of clusters, the scrambling and permutation tests, the PC1 cosine and Mahalanobis resampling, and the random seeds. No code is published for the histology counts.

**Counts.**
- 28 claims, all with quotes. 27 have criteria; one is settled by its expected values alone.
- 20 claims have expected values.
- 6 claims record statistics, 7 entries in all: Mann-Whitney tests between clusters (p = 0.035, 0.040, 0.040), the S8 rank-sum tests, and the resampling tests at p < 0.001.
- Every claim uses this dataset: the hilar and cortical input matrices and the histology counts.

**Details the paper leaves open, with the readings named:**
- **How histology fractions are pooled:** pooled counts, the mean of each mouse's fraction, or a ratio of summed densities.
- **SOM "deep hilus" bins 10–21:** the legends number bins two ways, 0 to 31 (S1) and 1 to 32 (Fig 1).
- **The "96 VGluT1" hilar cells:** the cells without GAD (as the code computes it) or the cells with VGluT1 = 1 (as the text says).
- **Fig 2F silhouettes:** computed on all parameters or on the subset's own parameters, and at the subset's own cluster count or at 3 clusters.
- **Fig 3E parameter set:** the 8 molecular parameters (main), the 6 classical markers, or all 24 parameters.
- **RMP and Csat in the cortex-vs-hilus tests:** excluded (main, from the Results) or included. The code runs both, and Fig 5's text says "all parameters".
- **Number of resampling iterations:** the Methods, Discussion and code say 10000; the Results and legends say 1000. 10000 is used, with 1000 as a variant.
- **k-means implementation:** with Matlab's online update phase or batch only.
- **"Very significant" (S8):** read as p < 0.05, p < 0.001, or RMP and Csat having the two smallest p-values.
- **"Close to zero" cosine (Fig 4D):** read as a cosine below 0.5.
- **Hilar scaling for the PC1 variance figures (23.8% and 22.1%):** to the cortical mean and SD (code) or the hilar sample's own z-scores.
- **Claims the paper judges by eye, measure fixed by me:** the NeuN and GAD depth gradient, the rostrocaudal densities, the cluster separation in Fig 2D, the Fig 4C projection, and the Fig 5B/C distributions. Each is marked as not taken from the paper.

**Inconsistencies in the paper, recorded in the file:**
- The Methods say 8 mice; the legends say 7 per marker.
- The Discussion gives 15 cells for the SOM-NPY cluster; the Results give 14, which sums to 51.
- Cortical cluster 3's first-spike delay is printed in seconds; I read it as ms.
- The code fixes the cortical cluster count at 4 and does not sort cortical clusters by size, so clusters are matched to the paper's numbering by marker profile.

**Missing from the paper:**
- The source of VIP "<4%" is "online data", not shown in the paper.
- There is no histology code.
- No sentence gives the Mahalanobis distance for the full GAD set, so it has no expected value.

The full text and the supplement the results rest on were both present.
