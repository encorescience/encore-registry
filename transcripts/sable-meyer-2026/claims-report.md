I wrote `claims/sable-meyer-2026.yaml` with 54 claims. It passes `tools/claims_check.py` with 0 problems.

## Text read
- **Paper:** the full text as served by PubMed Central (PMC12795501), including the Methods, all legends, and Appendix 1 with its two tables. The four supplementary files are explainer-video transcripts; I read them but took no claims from them.
- **Figures:** no PDF was supplied, so I saw no figures. Numbers printed only inside figures, such as the r² values in Figure 3B, are not in the claims.
- **Code:** the linked GitHub repository at commit `133669b`.
- **Datasets:** only the titles and readmes on OpenNeuro. The paper cites version 1.0.1 of both.
- **Exposure to data:** while reading the code I printed the header and first two rows of one behavioral table stored in the repository. The file's opening comment says so.

## Claims

| | Count |
|---|---|
| Claims | 54 |
| With quotes | 52 (the other 2 are table-only, marked `inferred`) |
| With statistics | 43 |
| With expected values | 15 |
| With criteria | 54 |
| Resting on ds006010 (fMRI) | 32 |
| Resting on ds006012 (MEG) | 14 |
| `elsewhere` (online and post-MEG behavior, in the GitHub repository) | 8 |

26 claims are `with_inputs`. They need the earlier online error rates, the model matrices or the published math regions.

## Details left open, with the readings named
- **Group statistic:** t as the text says, or the z map the code uses.
- **Children in the intruder task:** every child with a usable run, or without sub-308 and sub-316.
- **High-variance confounds:** Nilearn's, as in the code, or fMRIPrep's CompCor components.
- **Crossnobis noise covariance:** none, as in the code, or estimated from residuals or trials.
- **Region values:** the top 10% of voxels, or the whole cluster.
- **Decoding predictor:** online error rates, or number of geometric features.
- **100 ms averaging:** applied to the signals, or to the decoding scores.
- **MEG epoch:** −150 to 1150 ms (Methods), or −100 to 1100 ms (code).
- **Source RSA:** average the signals first (Methods), or average the correlations (code).
- **Matching clusters to the paper's:** the cluster contains the printed peak, or its peak lies within 8 mm. The paper gives no rule, so both are my choices.
- **Single claims:** a few more readings are named in their own criteria, such as which shape contrast was tested in the number regions.

## Missing from the paper
- **ViT and ConvNeXT:** their matrices are not in the repository, and the paper does not name the exact models, layer or distance.
- **Tests not named:** the skeleton models against behavior, decoding against chance, and the "no difference" claims for the face and tool regions.
- **Coordinates:** none are given for the adults' left aIPS or the Figure 3C clusters.

The opening comment also lists places where the paper disagrees with itself. Examples are swapped face and word area coordinates, and a legend that contradicts the children's CNN cluster.
