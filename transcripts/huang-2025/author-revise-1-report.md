The round-1 revision of `huang-2025-01` is finished. All three notebooks ran without errors (26 min, 44 min and 5 s), the entry check gives 0 errors, and nothing is committed. The conclusions match the new outputs. The 46 claims now stand at 21 reproduced, 7 partially reproduced, 11 not reproduced and 7 blocked.

## Outcomes that changed

| Claim | Before | Now |
|---|---|---|
| fig2f, tCC (tetrachoric correlation) rises in L2/3 | not reproduced | partially |
| fig3a, single-cluster neurons decline | reproduced | partially |
| fig4c, more subnetworks at P15 | reproduced | not reproduced |
| fig4e, L4 tCC below L2/3 at P15 | reproduced | not reproduced |
| figs6c, CNO leaves subnetwork number unchanged | not reproduced | reproduced |
| figs7, method comparison | blocked | partially |
| figs7, silhouette rises in all methods | blocked | reproduced |
| figs7, subnetwork number stable | blocked | not reproduced |
| figs8, configuration in all methods | blocked | partially |

**Why the first five changed:** I corrected the k-means and the statistical tests, and revised one assumption. The paper's tables support the code's participation test, but not its 10 k-means runs over the Methods' 100. I now use 100 runs, and 13 outcomes are marked as assumed.

## Added or corrected
- **Clustering methods:** a new notebook, `clustering_methods.ipynb`, runs all six methods. The results agree closely with the paper's tables on average, least well for DBSCAN.
- **Tests:** they now use the paper's model selection and refit the full model in each bootstrap replicate. They match the F values the repository prints.
- **Outputs the verifier asked for:**
  - agreement with the paper's DREADD table
  - mutual information (MI) by number of bins
  - the 12 sex "U" files counted as male
  - variance components of each fit
  - the paper's own values on the same datasets
  - two more k-means seeds
  - a chance level
- **Chance level:** data with no structure also meet the claims about subnetworks at P11, tCC inside above outside, and rising silhouette. The conclusions now say so.
- **New findings:** about half of the paper's tables come from event data that differ from the deposited traces. The text and tables also disagree on the DBSCAN and k-means numbers.

## Still open for round 2
- **Disagreements:** 11 tested outcomes differ from the verifier's, and the record gives the reason for each. Most come from the participation test, because the verifier judged on the Methods' version.
- **Fragile outcomes:** fig3a, figs3e, fig5fgh and figs6efg change with the k-means seed. I kept the first seed's result. Results specific to DREADD males rest on two mice.

## Not done
- **MI claims:** all five stay blocked, because no number of bins gives the paper's values. I added a question for a reader about the 256 bins in `questions/huang-2025.yaml`.
- **Figure S5 claims:** both stay blocked because the counts are not public. The reason is recorded as `other`, not the verifier's `data_missing`, which the registry's check does not allow for data held elsewhere.
- **Model name in the record:** `provenance` still names the model from the first run; I did not update it for this revision.
