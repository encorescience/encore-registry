**Checker:** `claims/moradi-2023.yaml: 28 claims, 27 quotes, 7 statistical values, 0 problems`, both before and after my edits.

I checked every claim against the text, the supplement (figures included) and the authors' code at the cited commit. The file is **ready** for an attempt. All the main findings have a claim, no claim comes from outside this paper, and no ids changed.

**Changes, by claim**
- **Four `fig2` band-power claims and two `fig3c` modulation-index claims:** tolerances were 10%. They are now the paper's printed spreads, as the protocol asks. This tightens some a lot, such as delta in WT from 0.129 to 0.03. The printed spread for theta in TG (1.2) repeats the mean, so I used 0.18, from the authors' notebook.
- **`fig1-gamma-separates-groups`:** the quote now also covers delta and theta. The criterion says what happens if the two overlap readings disagree.
- **`fig3b-gamma-phase`:** "is attenuated" is now "seem to be attenuated", as in the paper. The criterion has a rule for when its readings disagree.
- **`fig3c` claims:** the code saves the absolute z-score, while the Methods' formula is signed. The signed value decides, and the absolute value is a variant.
- **`table1-stacked-perfect`:** now notes the printed precision and recall of 100.
- **Shared methods in the header:**
  - Leaving out a whole rat is a variant, because the Methods say "leave-one-subject-out" but define folds by session.
  - The code's van Rossum distance (square root) and event synchronization (a similarity) differ from Data S2, and are now variants.
  - The code reads its spikes from a sorting run that is not in the repository.
- **Contradictions in the paper, now listed in the header:**
  - The spike-based total of 91.70% in Table 1 is higher than both genotype accuracies.
  - The Figure 3 legend says SD where the Methods say SEM.

**Still open**
- The van Rossum time constant has no unit in Data S2 and a different value in the code, so three readings are kept.
- The sorter version, its settings and the spike trains are not available, so every spike-based claim rests on a new sorting.
- The paper gives two totals for the spike-based model, 80.23% and 91.70%. Either may be matched.
- The paper and code do not say how the stacked model was tested, or which sessions and k gave Figure S5.
- The margins for "close to chance", "similar" and "comparable", and the measures for findings judged by eye, are the file's own assumptions and are labelled so.
- No PDF of the main article was supplied, so Figures 1 to 8 were not checked by eye.
