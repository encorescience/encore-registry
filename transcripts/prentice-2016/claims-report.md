I stopped under step 1 of the Reader section and wrote no claims: the paper's supplement is missing, and the results rest on it. `claims/prentice-2016.yaml` does not exist, so there are no quotes, statistics or criteria to count, and I did not run the quote checker.

**Text read:** `paper/10.1371-journal.pcbi.1005148.txt`, the version of record (flattened JATS XML from PubMed Central, PMC5113862). The main text, figure legends and Methods are there. There is no PDF.

**Missing:** the "Supporting Information" PDF. The text has only its heading, "(PDF)" and "Click here for additional data file."

**What the paper leaves to that file:**

| Detail | What the main text says | Results that need it |
|---|---|---|
| Fitting the hidden Markov model (HMM) | "Full details are reported in the Supplement" (Methods, Model fitting) | Every claim that uses fitted modes: Figs 1 to 9, 10 and 11 |
| How the regularization parameter η enters the fit | Only its value (0.002), its range and "see Supporting Information File" | The same claims |
| Difference of Gaussian fit to mode receptive fields | Refers to the file; says the fitted parameters sort modes into intersection, union, dipole and independent, but gives no thresholds | Fig 10 and the counts of 24, 8, 3 and 14 modes |
| Receptive field radius, and the weighted average cell radius for each mode | Brief definitions, with details in the file | Median radii (165, 121, 138 and 143 μm), the 16% larger and 19% smaller comparisons, and their Wilcoxon test |
| Power-law shape of the word distribution | Refers to the file | That finding |
| Fall-off of correlation with tree distance | Refers to the file | That model property |

A few numbers need no model fit, such as the share of words that occur only once and single-cell information efficiency. I did not write a partial file for them, because the protocol says to write no claims in this case. I also did not name open details or alternative readings, since the supplement may settle them.

**Code:** the text I was given has no link to analysis code and no data or code availability statement. If the article page has either, please add it too.

**To continue:** add the Supporting Information PDF for doi:10.1371/journal.pcbi.1005148, ideally with a text extraction, to `paper/` and rerun the `claims` role. I did not look at the dataset or its archive page.
