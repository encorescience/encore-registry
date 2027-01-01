I wrote `claims/spisak-2020.yaml` with 27 claims, and every quote was found in the paper text. I did not look at the dataset's data.

**Text read**
- **Paper:** the version of record from PubMed Central (PMC6954277), including Methods and tables.
- **Supplement:** the Supplementary Information PDF (Tables 1–4, Figures 1–15, Notes 1 and 2). I only skimmed the peer review file and did not use it.
- **Code:** `spisakt/RPN-signature` at e000e38 and `spisakt/PUMI` at bea2969. The paper names no commit for either. The first repository also holds the authors' processed data, which I left unopened.
- **Dataset:** the archive title and readme say ds002608 is the paper's Study 1, the training sample.

**Claims**

| | Count |
|---|---|
| Claims | 27 |
| With quotes (all from the main text) | 26 |
| Inferred (counted from Supplementary Table 4) | 1 |
| With statistics | 15 |
| With a criterion | 27 |
| Testable on Study 1 alone | 14 |
| On Studies 2 and 3, held elsewhere | 6 |
| On the three studies pooled | 7 |

**Quote checker**
- **Main text only (the command you gave):** no quote or schema problems, but it exits non-zero. It lists 18 statistical values that are printed only in the supplement PDF.
- **With the extracted supplement text added:** 0 problems.

**Details left open, with the readings named**
- **Score scaling:** the mean and SD come from all Study 1 participants (as the code does) or from the 35 kept.
- **Explained variance:** the code prints two forms. For Studies 2 and 3 there is also a choice of which study's mean to use as baseline.
- **Study 3 error:** observed scores are used as the Methods define them, or centred on the Study 3 mean. The code centres them, and the paper does not mention it.
- **"Almost half of the variance":** joint R², squared correlation of the partial score, or share of absolute weights. The last gives 0.49 from Table 2.
- **Links per node:** the global signal counts as a node or does not.
- **dlPFC node:** parcel 58 or parcel 105.
- **Day of menses:** all women with a recorded day, or only those not using contraceptives.
- **Noise and drop-out tests:** applied to time series or regions (the text), or to connectivity features (the code).

**Choices worth checking**
- **Internal validation:** the hyperparameters were chosen on all 35 participants, so this is not nested cross-validation. The criterion follows that, with a nested search as a variant.
- **Permutation test:** the mlxtend function shuffles observed and predicted values together. The criterion keeps this as the paper's test, with paired shuffling as a variant.
- **Methods against code:** where they differ (6 or 5 CompCor components, hyperparameter grid, confounder p-values, pinprick runs used), the Methods are followed and the code's choice is a variant.

**Missing or inconsistent in the paper**
- The main article PDF and the Source Data file were not supplied, so I read the main figures from their legends and text. No claim was dropped for this.
- I found no public raw images for Study 3. Study 2 is on OpenNeuro as ds002609.
- The paper cites ds001900, which no longer exists; ds002608 replaces it.
- In Table 1, the depression and state-anxiety columns are identical in all three studies, so one may be a copying error. This and smaller inconsistencies are noted in the file's opening comment.
