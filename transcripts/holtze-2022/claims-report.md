I wrote `claims/holtze-2022.yaml` with 22 claims. It passes the checker with 0 problems and is not committed.

## Text read
- **Paper:** the published article from Europe PMC (PMC9111016), including the main text, Methods and figure legends.
- **Supplement:** `Data_Sheet_1.docx`, legends plus the images of Supplementary Figures 1 to 3. Figure 4 I read from its legend only.
- **Code:** the paper's v1.1 (commit 95debb0, Zenodo 6379903), and `mTRFattncrossval.m` and `mTRFpartition.m` from mTRF-Toolbox v2.1.
- **Dataset:** I did not look at its files.

## Counts
| Field | Claims |
|---|---|
| Quote | 22 |
| Statistics | 11 (12 tests) |
| Criterion | 21 |
| Expected values | 12 |

The claim without a criterion (33 of 36 participants) is settled by its expected value.

## Details left open, with the readings named
- **Delay correction (54 and 70 ms):** either already applied in the archived data, or still to be applied. The code applies none. This affects every envelope tracking claim.
- **Block selection, Jaeger participants:** described only as pseudo-random. The code reads the list from the dataset's `subj_info.mat`; without it the selection cannot be repeated.
- **Intersubject correlation (ISC) components above chance:** in the same condition, in both, or in at least one.
- **Similarity of spatial patterns:** component by component, or the same set of patterns in any order. The paper gives no measure or threshold.
- **Entropy and tracking within participants:** no values, correction or code given. It is judged uncorrected at 0.05, with Bonferroni as a variant.
- **Chance level for decoding:** the code's adjusted Wald limit (64.1%) or an exact binomial threshold (66.7%).
- **Nested cross-validation:** segments drawn separately per participant (Methods) or shared across participants (code).

## Where the paper disagrees with itself or its code
- **Participants with rising entropy:** the Results say 12 decreases, 5 increases and 19 unchanged. Supplementary Figure 3 shows 12, 3 and 21. Both are named as readings.
- **Figure 5, p = 0.04:** the code uses a one-sided test, which the paper does not say. The two-sided p for rho = 0.3 is about 0.075.
- **Power change after artifact correction:** the Results say 8 to 12 Hz; the Methods, supplement and code say 2 to 8 Hz, which I followed.
- **Entropy average:** the Methods exclude artifactual channels, but the code averages all 16. The Methods are followed, with the code as a variant.
- **Smaller differences, named as variants:** ISC filter order, the nested tie-break, Spearman or Pearson in the legends, and the hyperparameters used without artifact correction.

## Missing from the paper
- The mean accuracies under nested cross-validation are not in the text.
- The cap EEG counts and their data location are missing, so the cEEGrid versus cap comparison cannot be decided from this dataset alone (marked `with_inputs`).
- There was no PDF and no main-figure images, so I could not check values shown only in Figures 2 to 5.
