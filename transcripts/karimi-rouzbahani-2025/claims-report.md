I wrote `claims/karimi-rouzbahani-2025.yaml` with 35 claims. The checker finds every quote and reports 0 problems. Nothing is committed.

## Text read
- **Paper:** full text from PubMed Central (PMC12226147), including Methods and legends.
- **Supplement:** all of it (Table S1, Text S1, Figures S1 to S5). I read the numbers printed in the figures from page images.
- **Authors' code:** commit 0ffc3fb. It covers plotting, statistics and classification. The scripts that ran PySpi, drew the contacts and computed the node metrics are not in the repository.
- **Toolboxes:** I also read the public code of PySpi, the Brain Connectivity Toolbox and bayesFactor to see what they do by default.

## Claims

| | Count |
|---|---|
| With a quote | 34 |
| With an `inferred` note (Figure S5 medians, stated only in the supplement) | 1 |
| With a criterion | 35 |
| With expected values | 4 |
| With statistics | 1 |

Only the Figure 4A Pearson correlations have a `statistics` entry. The paper's other tests are Bayes factors, which the schema has no field for, so those are in the criteria.

## Details the paper leaves open
- **Direction of the spectral matrices (the most important):** PySpi releases before 3.0 returned DTF, DCOH, PDCOH and SGC transposed, and the paper does not say whether this was corrected. The readings are in and out strength as the Methods define them, or exchanged for those four measures.
- **Path lengths:** either 1/weight, or the matrix used unchanged.
- **First passage time per contact:** averaged over destinations or over starting contacts.
- **Patients with 30 or more SOZ contacts:** keep all of them, or a random 30.
- **Classifier:** the test against chance is paired or two-sample, and the AUC comes from predicted classes or class scores.
- **Ictal epoch comparisons (Figure S5B):** paired or two-sample.
- **Single claims:**
  - Figure 4B: sign of the median or of the mean r.
  - Figure 5B: how the counts are read.
  - Figure 6A: what "as much" localisation power and the range across patients refer to.
  - Separate-window gain: how it is compared with the pooled result.
  - Figure 6C: whether "other measures" means all or several.
  - Figure S1: what "similar" means.
- **Also named in the file:** the PySpi release is not given. The code's 0-1 rescaling and unpaired test are followed because the Methods are silent. Its 5 folds and 10 repeats contradict the Methods (10 and 1,000), so they are variants.

The cut-offs for "partially reproduced" are mine, as the paper gives none.

## Missing
- **Main article PDF:** it was not supplied, so these were not read:
  - the Bayes factors in Figures 3, 5 and 6
  - the r and P values in Figure 4
  - the median AUCs in Figure 6A
  - which measures make up the Figure 4A and ictal first-passage and clustering counts
- **Figure S4:** it prints the ictal region panel twice, so the ictal Bayes factor for pathology is not shown anywhere.

## For the second reader
Every claim is marked `with_labels`, because choosing grey-matter contacts needs a brain atlas unless the dataset carries tissue labels. Please check that choice.
