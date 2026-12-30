I've written `claims/bai-2025.yaml` with 30 claims, but two of its quotes fail the checker when it is given only the main text. Both come from the supplement PDF, which has no text file under `paper/`. They pass against my own copy of those two sentences, so a second reader should compare them with the PDF (`figs1-theta-cz-increase` and `figs2-theta-increase`).

**Text read**
- **Paper:** the published version from PubMed Central (PMC12025901), including Methods, Table 1 and figure legends.
- **Supplement:** File S1, two pages with Figures S1 and S2.
- **Code:** the paper links none of its own, only the MICROSTATELAB toolbox. I read its source as of 11 September 2023, the paper's access date, and parts of the current version.

**Counts**

| Claims | Quotes | Inferred (Table 1 only) | Statistics | Criteria | Expected values |
|---|---|---|---|---|---|
| 30 | 27 | 3 | 23 | 30 | 13 |

**Details the paper leaves open, with the readings named**
- **Maps used for backfitting:** the grand mean (best supported), each condition's mean, each recording's own maps, or a published template.
- **EEG cleaning:** the manual rejection can't be repeated from the text. The readings are the authors' cleaned data if deposited, or a rerun with a stated automatic rule, with the filter before or after ICA.
- **The six excluded participants:** they are not named. The readings are everyone with usable EEG, or 65 after dropping the six with the most artifacts.
- **Clustering and backfitting settings:** none are stated, so the toolbox defaults are used as an assumption.
- **FDR correction:** it appears only in the figure legends, with no family of tests. The readings are none, within each parameter, or over all 12 microstate tests, with a similar set for Figure 1.
- **Explained variance:** the readings are from clustering or from backfitting. No test is named for "no significant increase", so the limit on the increase is the registry's.
- **"Highly similar" maps:** no measure or threshold is given, so the matching rule is the registry's.
- **Theta t-test (t = -26.23):** the pairs could be participants or electrodes. The wording for Figure S1 is also ambiguous.
- **Smaller points:** whether PANAS means use all values or only pairs, and whether false starts count in the median reaction time.

**Missing from the paper**
- Means of the microstate parameters appear only in the Figure 2 image, which was not supplied. Those claims are judged on direction and significance.
- No sample sizes are given for the correlations. The printed values imply 31 to 35 pairs for the KSS result and 30 to 34 for the PVT result.
- No statistics are given for microstate D or for the mood-change correlations.
- The grand mean SET file and the reference list were not in the supplied text.
