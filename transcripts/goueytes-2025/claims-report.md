I've written `claims/goueytes-2025.yaml` with 50 claims. It fits the schema, and all quotes check out when the checker is given the main text plus the supplement.

**If the checker gets only `paper/*.txt`, it reports 11 problems.** They come from 8 claims that quote the supplement, which is under `paper/` only as a PDF. I extracted its text to a temporary folder, which is not kept. The file's opening comment says to give the checker that text as a second file.

## What was read
- **Main text:** the version of record (PMC12311133), including Methods, legends and Table 1.
- **Supplement:** all 18 pages as text, and pages 1 to 7 (Figures S1 to S9) also as images. The second PDF holds only a "Please wait" page.
- **Code:** OSF 2KT97 links to GitLab `nfaivre/meta_rdk_public`, read at commit `4c3c988e`. I did not open the notebook outputs or its two tables of trial data.

## Counts
| | Claims |
|---|---|
| Total | 50 |
| With a quote | 49 (one is inferred from Table 1) |
| With statistics | 18 |
| With expected values | 24 |
| With a criterion | 50 |

One claim uses only the controls' data (`elsewhere`), and one compares patients with controls (`with_inputs`).

## Open details and contradictions, with the readings named
- **Responsive channels:** the Methods, Results and code each describe a different test and baseline. The Methods reading is the main one.
- **Accuracy effects on decision time and confidence:** the Methods give a gamma model, but the code fits a binomial model with the variables swapped.
- **Permutation tests:** it is unclear whether the fitting window is shuffled too, and which channels form the null.
- **Low-confidence trials:** the code drops every trial rated 50 or less, which the paper never mentions. I followed the code, with a variant that keeps them.
- **Regions showing changes of mind:** the text lists the parietal cortex, while the tables say no for it and yes for the dlPFC. Both lists are readings, and "similar pattern" has no threshold.
- **Late confidence peak:** "−134 ms after decision time" could mean before or after. Figure S3B favours before.
- **Also open:**
  - which trials and patients enter the behavioural averages, the AUROC and the change-of-mind rate
  - how confidence is split for the model
  - which correlation links readout time to AUROC
  - how accuracy-sensitive channels are selected
  - how the standardized coefficients are computed
  - how agreement on change-of-mind timing is judged

## Missing from the paper
- There is no method for the null results on motion direction or on a shared population code. Both claims are marked as not decidable as published.
- The repository has no code for the AUROC or the single-channel accuracy test.
- The printed model correlations for confidence (0.96 and 0.90) may be wrong: the code reprints the decision-time values there. They are not used as targets.
- No main-figure images were available, so values shown only in those figures are left out.
