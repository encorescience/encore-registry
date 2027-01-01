I've written `claims/moradi-2023.yaml`. It has 28 claims, and the checker reports 0 problems against the main text.

**Read**
- **Main text:** the PubMed Central full text (PMC10432721), including the STAR Methods.
- **Supplement:** the mmc1 PDF, with Figures S1–S6, Table S1 and Data S1–S2.
- **Code:** `Research-lab-KUMS/AD-project` at commit `6a903f1`, including its saved notebook outputs.
- I did not look at the dataset.

**Counts**

| | Claims |
|---|---|
| With a quote | 27 |
| Inferred (Figure S2, whose title is only in the supplement PDF) | 1 |
| With statistics | 6 (7 p-values) |
| With expected values | 13 |
| With a criterion | 28 |

**Details left open, and the readings named**
- **Van Rossum time constant (all van Rossum claims):** 0.05 s from Data S2, which prints no unit; 10 s, which the code effectively computes; or 10 ms, as the code labels it.
- **Recording used for the modulation index:** the whole session less its first and last 60 s, or the 15-minute snippet.
- **Theta phase (Figure 3B):** averaged over channels, or taken from the channel with the strongest coupling.
- **Overlap of distributions (Figure 1):** densities of equal area, or scaled by group size.
- **Feature importance:** trained on all 18 sessions, or on the code's 75% split.
- **Six-rat control:** day 1 for every rat, or the sessions closest to Figure S4. For k-NN, k = 1 or 3, because k = 5 on five training rats always votes for the wrong class.
- **ISI and event-synchronization similarity:** tested on pairs of units, or on unit means.
- **High-frequency accuracy:** mean over sessions, or over all units; the total may match either printed value.
- **Stacked model:** meta-model cross-validated, or scored on the sessions it was fitted to.
- **"Close to chance", "comparable", "similar on average":** the paper gives no margin. I used 10 percentage points and marked it as an assumption; chance is read as 50% or the majority-class share.
- **Figures 5 and 6:** judged by eye in the paper, so the criteria name simple measures for them.

**Problems in the paper, noted in the file**
- The high-frequency total accuracy is 80.23% in the text but 91.70% in Table 1.
- The unit counts for WT and TG are swapped in the Methods compared with Table S1.
- The modulation index p-value bound differs between the Results and the Figure 3 legend.
- PCA is fitted separately on each genotype, so genotype enters the features before cross-validation. The criteria follow the paper here, and a joint PCA is shown as a variant.
- The printed delta and theta p-values match an exact two-sided test. The code's notebook prints one-sided values, which would make delta significant (0.035).

**Missing**
- There is no PDF of the main article, so I did not see Figures 1–8. The bar heights in Figures 4 and 7 are not in the text.
- The repository has no code for the stacked model, the ISI distance or Figure 3B, and no spike trains or session power tables.
- The spike sorter's version and most of its settings are not given.
