I read the full text and wrote `claims/jacobsen-2022-mobile.yaml` with 30 claims. The quote checker reports 0 problems. I did not commit anything or look at the dataset.

**Text read**
- I read the version of record from PubMed Central (PMC9582531), including the Methods, and the 10-page supplement PDF.
- I read the paper's three code repositories: the analysis, footprint and pipeline-comparison code.
- The analysis repository includes the authors' JASP statistics files. I read their printed group tables, not the participant data inside them.

**Counts**

| | Claims |
|---|---|
| Total | 30 |
| With a quote | 30 |
| With statistics | 8 |
| With expected values | 10 |
| With a criterion | 30 |

**Details left open, with the readings named**
- **Detected gait cycles:** either all intervals between right heel strikes, or only the plausible ones.
- **Amplitude threshold:** the Methods say 350 µV, while the code uses 300 with 1 s margins. For data without artifact attenuation, the readings are 350 or 600.
- **Cluster test settings:** the Methods omit them, so the criterion follows the code and the toolbox defaults.
- **Descriptive terms:** two readings each are named for:
  - modulation depth
  - "around the vertex"
  - parietal sites
  - "around 50 Hz"
  - the broadband reduction
  - a "negligible" reduction
  - the overall footprint decrease
  - motion-capture error
- **Assumptions of mine:** the paper gives no rule for these, and each is marked in its criterion:
  - the 10% limit for "negligible"
  - the brain atlas and lobe grouping
  - the source-activity comparisons
  - the scalp-median check for remaining neck power

**Where the paper and code disagree**
- **GPM interaction test:** the contrast in the code reduces to dual-task even against single-task uneven, which is not a true interaction. The claim is judged on the test as written, with the true interaction as a variant.
- **Terrain and task GPM tests:** the code uses 38 pairs, where the Methods imply 19. The Methods' version is the main result.
- **Stride order and line noise:** the code never enforces the order of gait events, and it does not store the line-noise-corrected data. Both are variants.
- **Misprinted F values:** 102.15.21, 4.68 and 1.31 are garbled or do not fit their own p-values. The JASP tables give 102.145, 16.205 and 2.152.

**Missing from the paper**
- There are no p-values for the GPM cluster tests, so those claims have no statistics entry.
- The main figures were not supplied, so no claim relies on a value shown only in a figure.
- The motion-capture validation is not described beyond its 2 ms error, and the paper does not say those data are shared.
- The supplement is only a PDF, so its two claims quote the main text.
