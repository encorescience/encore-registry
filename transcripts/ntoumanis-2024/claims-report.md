I wrote `claims/ntoumanis-2024.yaml` with 33 claims. It is valid against the schema, and the checker finds every quote word for word.

## Text and code read
- **Main text:** the PubMed Central full text (PMC11513929), including the Methods.
- **Supplement:** the SI Appendix PDF (Figures S1 to S5, Tables S1 to S7). I extracted its text and opened the images of S1 to S3.
- **Code:** the linked repository `intoumanis/fMRI_persuasion` at commit `c7b0b80`, including the result tables printed in its notebook. I did not open its data files or anything from the dataset.

## Counts

| | Claims |
|---|---|
| Total | 33 |
| With a quote | 33 |
| With statistics | 23 |
| With a criterion | 33 |
| With expected values | 16 |

**Checker result:** given only the main text, the checker lists 18 statistical values as not found, because they are printed in the supplement. With the supplement's text added, two remain (P = 0.137 and 0.185). They are printed inside the image of Figure S1, where I read them.

## Problems in the paper and its code
- **Functional connectivity (ISFC):** the four t-values in the text are in the authors' notebook, but three of them belong to other cells than the pairs named. Only 3.772 is a pair the text lists, and the text gives it to a different one.
    - The same four pairs are significant in the notebook, so I judge the claim on significance and direction, not on the t-values.
    - The text's t(98) should be 48 by the code.
    - The code corrects with Holm, not Benjamini-Hochberg (BH). With BH, its own t-values also make vmPFC with ACC significant, against a claim of the paper.
- **Participant order:** the code sorts scans as text (sub-1, sub-10, ...) and pairs them by position with the change in willingness to pay (dWTP). If those rows are in numerical order, most participants got someone else's value. I could not check this without the data, so the claims on the group ISC contrast, its correlations with dWTP and the ISFC pairs run it as a variant.
- **Event labels:** the scripts give block 2 trials the product categories of block 1.
- **Similarity model (ISRSA):** the printed formula and the legend of Figure 4 point in opposite directions.

## Details left open, with the readings named
- **Narrative window:** 207, 208 or 204 volumes.
- **ISFC test:** each direction alone, both pooled, or averaged per participant.
- **ISRSA:** the legend's direction or the formula's, each with corrected or uncorrected dWTP.
- **Regression to the mean:** block 1 average taken overall or within condition.
- **Spatial ISC:**
    - pairwise or leave-one-out;
    - probabilistic or deterministic shared response model;
    - three correction families for the time-point test.
- **Activity per trial:**
    - one model with all trials, or one model per trial;
    - Pearson or Spearman;
    - for dWTP, block 2 minus block 1, or block 2 alone.
- **Region comparisons after the GLM:** within each group or pooled.
- **BMI with ISC:** five or 166 regions, Pearson or Spearman.
- **tSNR:** three candidate images.

## Missing
- There is no main-text PDF, so Figures 1 to 6 were read from their legends.
- There is no code for the ISRSA, spatial ISC, regression to the mean model, WTP and activity correlations, BMI correlation or tSNR.
- The paper does not give the number of permutations for the group ISC contrast (10,000 comes from the code) or the n of the WTP and activity correlations.
- The AAL3v1 atlas has to be pinned from outside. I kept those claims as `dataset`, because the atlas adds no measurements; the second reader may prefer `with_inputs`.
