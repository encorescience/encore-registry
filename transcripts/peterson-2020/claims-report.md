I wrote `claims/peterson-2020.yaml` with 16 claims; the checker finds no schema or quote problems.

**Text read**
- I read the version of record (PMC7056654) in full, including the Methods and figure legends. The paper has no supplement and no tables.
- No PDF was supplied, so I could not read the figures.

**Code read**
- **The paper's repository:** `vpeterson/MI-OpenBCI` at commit 57b4c04. It covers epoching, filtering and EMG screening, but has no code for classification, the maps or the KVIQ correlation. It also holds raw recordings: I saw their file names but opened none.
- **The RCSP toolbox:** this is the one the paper names for CSP.
- **The first author's GSDA code:** the paper does not link it, so its settings are recorded only as readings.

**Counts**

| Claims | Quotes | Criteria | Expected values | Statistics |
|---|---|---|---|---|
| 16 | 16 | 16 | 6 | 0 |

No claim has statistics because the only test results (R and p for the KVIQ correlation) are printed in Figure 11, not in the text.

**Details the paper leaves open, with the readings named**
- **Band filtering:** cut the window then filter, or filter then cut; zero-phase or forward only.
- **CSP filters:** "3 spatial filters" is read as 3 pairs, as in the toolbox. Three filters in total cannot be run, because the text does not say which three.
- **CSP feature:** variance (the text) or log variance (the toolbox).
- **CSP classifier:** not named, so the toolbox's LDA is assumed.
- **GSDA penalties:** the example's settings or the function's defaults.
- **Folds:** stratified or unstratified.
- **Meaning of "±" on the averages:** three candidates to report; the printed value serves as the tolerance.
- **EMG:** how the two muscle channels combine (either, both, or each alone).
- **50 Hz noise:** two readings each for the noise ratio and for "discarded".
- **Maps:** which feature is "most significant", and what counts as "around C3".

Some criteria rest on thresholds I chose, each marked as an assumption or as this file's reading or choice:
- the majority rules for Figures 8 and 10
- the bound for "comparable" to clinical-grade systems
- the bound for "no differences" between clean and noisy signals
- the 0.05 level for the KVIQ correlation

**Missing**
- **Reference [26]:** the paper follows its methodology for PTFBCSP. The repository copy needs a login, so I did not read it. If it can be supplied, its GSDA settings should replace the readings above.
- **Clinical-grade (Ant Neuro) dataset:** the paper gives no location for it.
- **KVIQ-10 scores:** the paper does not tabulate them.
- **Figure-only values:** per-subject accuracies, and R and p for the KVIQ correlation.
- **Cost claim:** the paper gives no prices.
- **EMG recordings:** the EMG claim is marked `elsewhere`, pointing to the paper's GitHub repository.
