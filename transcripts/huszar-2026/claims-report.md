I've written `claims/huszar-2026.yaml` with 57 claims. The quote checker finds 0 problems, and nothing is committed. **The supplement (Figures S1 to S8 and their legends) was not supplied.** I went ahead because the main findings rest on the main text and Methods, as earlier readers here have done. If you want the strict stop rule applied, the supplement has to come first.

## Text and code read
- **Paper:** the PubMed Central full text (PMC13573635) is stored as the version of record, but its own notice says it is the accepted, unedited manuscript. It includes the Methods and the legends of Figures 1 to 8.
- **Code:** I read `rhuszar/optotag_ca1ca3` at commit 4417252, which is identical to the Zenodo v1.0.0 archive, and the `gcPCA.m` function it calls. It covers contrastive PCA, decoding, attributions and demixed PCA. It has no figure or statistics scripts, and no code for the interneuron model, convergence, light-response, connection detection or behavior measures.

## Claims

| | Count |
|---|---|
| Claims | 57 |
| With a quote | 57 |
| With reported statistics | 8 |
| With expected values | 12 |
| With a criterion | 57 |
| Resting on supplementary panels | 24 |
| On other data (Zenodo 14248902, alternation task) | 2 |

## Details the paper leaves open
Each criterion names its readings. The main ones are:
- **Contrastive PCA significance:** the Methods use the 95th percentile of a shuffle. The code uses 2 SD plus other conditions.
- **Light-responsive cells:** light from the cell's own shank only, or from any source.
- **Attribution baseline:** the code uses each cell's minimum activity, which I followed. Numerical zero is a variant.
- **Interneuron model:** Learning bins only, or all three behavioral subsessions.
- **Same-birthdate input regressions:** all interneurons, or only the modulated ones.
- **Share of interneurons with same-birthdate input:** three possible denominators.
- **Connection detection:** with or without the light-pulse period.
- **ANOVA replicates:** the degrees of freedom imply 8 values per cell, probably mouse averages. The text does not say so.
- **No test or measure given:** the backward shift (4D) and the expanding coordination (6B). Their criteria rest on assumptions.
- **Smaller choices:** the heading angle's sign, the latency jitter measure, the unit of the retrieval slope and what "weaker" CA3 convergence on PV cells means.
- **Supplementary claims:** controls, thresholds or similarity measures are often unknown, most of all for the S1I-J, S3F-J, S4K, S5B and S6E-G panels.

## Missing from the paper
- **Supplement:** the tests and numbers for the 24 supplementary claims are unknown.
- **Main figure images:** there is no PDF, so effect sizes and significance marks printed only in panels could not be read.
- **23 extra Kilosort4 sessions:** the paper does not say where they are deposited. They affect the old-subspace claim (S2D) and possibly the previous-day memory claim (S2A-C).
- **PV/SST classifier:** the paper links no trained version.

The paper also disagrees with itself in three places, all noted in the file:
- It gives 1644 interneurons in the Results but 1630 in the Methods.
- It gives 607 light-responsive cells, but the two latency groups add up to 606.
- The Methods cite Figure S4A-C for a result the Results show in S2A-C.
