I've written `claims/jahfari-2019.yaml` with 35 claims, and the checker reports 0 problems. It isn't committed. I did not look at the dataset's files or data.

**Text read**
- **Paper:** the version of record from PubMed Central (PMC7175016), with main text, Methods and legends.
- **Supplement:** the PDF, Supplementary Figures 1 to 6.
- **Main figures:** the images were not supplied, so I read them in the authors' revised manuscript in their code repository.
- **Code:** `sarajahfari/Pearl3T` at b9570f9 and `tknapen/pearl_3T` at 1bf97ee. I did not open the processed data in the first one.

**Claims**

| Item | Claims |
|---|---|
| Quotes | 32 |
| `inferred` notes (stated only in the supplement) | 3 |
| Statistics | 4 |
| Expected values | 11 |
| Criteria | 35 |

All claims are `data: dataset`. ROI templates are treated as part of the method, to be listed as inputs.

**Left open, with the readings named**
- **O1, starting Q:** 0.5, 0, or the trial values in the event files if they are there.
- **O2, single-trial BOLD:** one GLM with a regressor per trial, or one GLM per trial. "Normalized" can mean percent signal change or a z or t value.
- **O3, voxel weights:** unweighted or probability-weighted templates. For OC and FFA, localizer values above 2.0 or all t-values.
- **O4, group GLM:** intercept only, or intercept with the model parameters as covariates.
- **O5, optimal choice:** by the feedback scheme, or by each participant's own Q.
- **O6, forest behind the rankings and Figure 6c:** one seed, or a summary over all forests.
- **O7, AUC:** validation set (figure) or out-of-bag votes (code).
- **Single claims:**
  - how omissions count for good learners
  - whether subject and Trial Sign stay in the isolated-region forests
  - the sign convention of Delta Value in Supplementary Figure 4
  - what the 0.5 and 0.3 point improvements refer to

Where the Methods and code disagree (3 or 4 Hz, one-third or 30% held out, pointwise or cluster test), the Methods are the main result and the code is a variant.

**Missing**
- **Jahfari et al. (2018):** the paper relies on it for single-trial preprocessing and full model-fit details. It is not supplied or open access, and bioRxiv refused the preprint (rate limit). This matters most for the random forest claims, through O2.
- **Code repository gaps:** the Stan model, the accumbens, vmPFC and M1 templates, and the isolated-region script are absent.
- **Figure 6c R² (0.38):** it comes only from the manuscript figure. Its asterisks are undefined, so I recorded no p-value.
- **No threshold in the paper:** I set the cut-offs for "not affected" (at most 1 point), "well matched" (at most 3 points, partial outcome only) and "no relationship" (within ±0.055). They come from the printed values, and the second reader should check them.
