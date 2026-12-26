I wrote `claims/vazquez-millan-2026.yaml`, and the quote checker reports 0 problems. I did not commit anything or open any data file, neither the dataset's nor the processed tables stored beside the code.

## Text and code read
- **Paper:** version of record from Europe PMC (PMC13342024), main text with Methods, plus Supplemental Material 1 (30 pages, sections A to C).
- **Code (OSF tfhea):** the scripts for preprocessing, preregistered, exploratory and reanalysis steps, and the main MATLAB task script. File ids and md5 prefixes of the R scripts are in the opening comment.
- **Also on OSF:** the preregistration, and the authors' manuscript PDF for numbers printed only inside Figures 3 and 4.

## Claims
There are 38 claims: 37 findings and 1 link check on the sample (123 participants, 107 kept, 55 and 52 per group).

| | Claims |
|---|---|
| With a quote | 38 |
| With a criterion | 38 |
| With statistics | 28 |
| With expected values | 23 |

- **On this dataset:** 27 claims.
- **`with_inputs`:** 1 claim also needs the Pool et al. (2022) and Gera et al. (2023) data.
- **`elsewhere`:** 10 claims rest only on those two datasets.

## Open details and the readings named
- **"Comparable" cluster means (Discussion):** no margin or test is given. The readings are closer to the earlier sensitive mean than to the insensitive one, or within 1 SD of the sensitive mean. Neither comes from the paper.
- **Correlation of the stress factors, "r² = 0.61":** the readings are the factor correlation, Pearson's r of the factor scores, or its square.
- **"Validity coefficients":** the readings are multiple R², or the correlation of scores with factors.
- **"Very low" baseline and "mostly" above zero:** the paper gives no thresholds, so the criteria state the rule used.

## Where the paper and its code or supplement disagree
- **Devaluation efficacy index:** the code z-scores only the valued rating, and Figure 6A was plotted that way. The Methods' formula decides; the code's version is a variant.
- **Bayes factors for liking:** the code's ratio appears to be the inverse of what the text says. The text decides; the code's direction is a variant.
- **Mixture model:** the code includes training group, which the Methods omit. Table 2's parameter counts confirm the code.
- **Reanalysis correlations:** the text says Tukey, the code uses Holm. Holm is used.
- **Hunger interaction in Pool:** the sign differs between text and supplement. The supplement's sign is used.

## Missing from the paper
- The sample sizes of the two reanalyses.
- A commit for either GitHub repository.
- The seed for the Bayes factors.

None of these stopped a claim from being written.
