I wrote `claims/kim-2010.yaml` with 11 claims. It passes `tools/claims_check.py` with 0 problems. I did not commit it or open any data file.

**Text read**
- I read the PubMed Central version of the article (PMC2848315): main text, Methods, Results and legends. It mentions no supplement and links no code, and no PDF was supplied.
- **Tables 1 and 2 are missing from the stored text**, which has only their captions because the source carries both as images. I downloaded those images and Figures 1 to 3 from PubMed Central's image server. Their MD5 sums match the article's XML at Europe PMC.
- I read the table numbers by eye from small images, so the checker cannot confirm them. The second reader should check them against the images, and storing the images or a PDF under `paper/` would help.

**Claims**

| | Number of claims |
|---|---|
| With a quote | 7 |
| Marked `inferred` | 4 |
| With statistics | 4 (6 p-values) |
| With expected values | 5 (66 values, 54 of them Table 1 means) |
| With a criterion | 11 |

**Problems in the paper**
- **Table 1, men, 1 and 8 kHz:** the values are printed one row too high, so decades with no men carry means. Figure 2A supports moving them down one row, and the claims use the corrected rows. The rows as printed are a variant.
- **Table 2:** the heading says "Correlation coefficient (r)", but the values run from -6.654 to 1.093. I read them as model coefficients.
- **Ears:** the Abstract says "each ear", while the Methods average both ears. I followed the Methods; each ear alone is a variant.

**Details the paper leaves open**
- **Correlation type:** Pearson or Spearman.
- **Test comparing men's and women's slopes:** a sex by age interaction, or the slope difference over its combined separate standard errors.
- **Level behind "Not significant" in Table 2:** p < 0.05 or p < 0.001.
- **"Higher frequencies":** read as 4 and 8 kHz, from the same sentence's "above 2 kHz".
- **Sidedness and multiple-comparison correction:** not mentioned, so taken as two-sided and uncorrected.

The rules separating reproduced from partially reproduced are mine, and the file's opening comment says so for the counting rules.

**For the author run:** the archive page describes a larger collection (910 men and 3,174 women, to April 2010) with no test date column. The paper's 214 men and 902 women may not be separable from it. The larger sample could also make small differences significant in the two claims of no difference, so those criteria ask for effect sizes and confidence intervals as well.
