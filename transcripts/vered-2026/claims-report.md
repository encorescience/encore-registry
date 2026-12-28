`claims/vered-2026.yaml` is written with 46 claims, and the quote checker finds 0 problems. I did not commit anything.

## Text and code read
- **Paper:** the version of record (open access, PMC13518290), including Methods, Table 1 and the figure legends. The supplement text was included, with the clustering methods and Tables S1 to S11.
- **Figures:** no PDF was supplied, so I did not see main Figures 1 to 4. Of the supplementary figures I viewed only S7.
- **Code:** both linked repositories, `EEG-based-PD-Subtyping` at `e8c6780` and `EEG-Preprocessing-Toolkit` at `ce58170`. The paper names no commit for either.
- **Data:** the first repository also holds the paper's feature table and cluster assignments. I read only the header lines of two of those files, no values.

## Counts

| | Claims |
|---|---|
| Total | 46 |
| With a quote | 42 |
| Marked `inferred` (GMM and DBSCAN tables S7, S8, S10, S11) | 4 |
| With statistics | 18 |
| With expected values | 21 |
| With a criterion | 46 |

## Details the paper leaves open
- **Cluster names:** there is no rule for finding PD-0, PD-1 and PD-2 again in a new fit. The readings are matching to the published cluster means, or to the published assignments.
- **UMAP:** the version is open, because the requirements file lists the wrong package. The code's seed 42 is the main result, with the spread over other seeds shown.
- **EEG group tests:** the paper does not say whether controls are a fourth group, or which features share a correction. Both readings are named for each.
- **Resting power profiles:** the text says absolute power but also cites a relative-power figure. Both are named.
- **Walking, absolute power:** no test is given. Linear power is the main result, with logarithmic shown.
- **"Global" scalp shifts:** the authors judged this by eye. I named two readings, and their thresholds are my assumption, marked as such.
- **Feature importance:** the number of trials is not given, so 100 is used as a standard choice. Three readings cover the regional SD, and two cover the walking order.
- **PD-0 against PD-1:** how many EEG features must differ is not stated. Two readings are named.
- **Table 1:** the paper does not say whether its p-values are raw or corrected. Both are computed.

## Problems in the paper
- The genetic difference is called significant at P = 0.055. Both readings are named: at or below the printed value, or below 0.05.
- The Methods appear to swap the software for the two complexity measures: EntropyHub 2.0, the version the code lists, has no Lempel-Ziv function. I followed the code.
- PD-0 and PD-1 are both described as low in alpha compared with the other clusters, so the two statements cannot both hold strictly.

## Missing
- The linked code has no script that runs the clinical, robustness or feature-importance analyses, only their functions.
- The text and legends do not name the tests behind the asterisks in Figures 4 and S8, so those are not recorded as statistics.
