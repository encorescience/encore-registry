I've written `claims/fayat-2024.yaml` with 54 claims. The quote checker finds every quote and leaves one item to confirm by reading. It can't match p = 9e-5 (Fig 7D) because the paper prints "9.0×10–5"; I confirmed it in Results, on page 17. Nothing is committed.

**Text read**
- **Version:** the stored text is the version of record (PLoS Biol 23(10) e3003431, 2025), though its header says "preprint". It has a new title.
- **Coverage:** I read the main text, Methods, S1 Text, S1 to S6 Tables, and Figs 1 to 8 in the PDF.
- **Code:** DISSeCT v0.0.1, commit 0503c3f. It covers preprocessing, segmentation, features, outliers, PCA, the final mixture model and UMAP. It has nothing for the model-selection grids, sniffing score, hidden Markov model (HMM), Keypoint-MoSeq, mice or the figure statistics.
- **Not opened:** the release's `data_example` folder, which holds recordings and precomputed features, and the notebook outputs.

**Counts**

| Item | Claims |
|---|---|
| Findings, each with a quote | 53 |
| Registry link check (no quote) | 1 |
| With statistics | 8 (11 entries) |
| With expected values | 31 |
| With a criterion | 54 |

The link check ties cluster numbers and behavior names to the paper through the code release and S6 Table. Most rat claims depend on it.

**Details the paper leaves open, with the readings named**
- **Segmentation:** which recording set the scaling and kernel bandwidth. Readings are each recording in turn, or all pooled.
- **Model selection:** the `estim_ncp` options and the step of the grid over cluster numbers.
- **Outliers:** whether percentages count the neighbors of wet dog shakes, and maximum or mean signal norms.
- **Fixed-window comparison:** which cluster numbers were compared, whether outliers were removed, and what "significantly" means, since no test is named.
- **Rapid rotations:** heading angle or full rotation, and 18 or 16 clusters.
- **Speed:** how it was computed from the pose, and smoothing.
- **Sniffing score:** acceleration units, power or magnitude, how it is reduced over time, and seven or eight clusters.
- **Grooming correlation:** with or without the three sparse clusters.
- **HMM:** one sequence or one per recording.
- **Keypoint-MoSeq comparison:** which exclusions apply.
- **Mice:** number of principal components, minimum segment length, correction count, how turns are counted, and cluster use by segments or time.
- **No measure given in the paper:** shake isolation with the two kernels, and new embedding regions under L-DOPA. My substitutes are marked as assumptions.

**Inconsistencies in the paper, noted in the claims**
- The speed threshold is printed in degrees/s, but Fig 3A uses cm/s.
- Fig 7D prints r = -0.88 and p = 1.5e-4, against -0.89 and 9.0e-5 in the text.
- Fig 7E prints p = 9.9e-3, against 9.5e-3 in the text.
- The text says PD mice score slightly lower than sham mice before L-DOPA, but the Fig 7C box plot looks slightly higher.

**Missing**
- The images of S1 to S14 Figs (I read only their legends) and the S1 and S2 Data files were not supplied. I didn't stop for these, because the text and legends state the findings.
- The observer's snippet labels are not in the supplied text or tables. The claims on purity, category counts, grooming labels and category agreement with Keypoint-MoSeq need them or the videos.
- The archive describes only the rat recordings, and the paper names no other deposit for the mice (Figs 7 and 8).
