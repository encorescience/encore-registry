I wrote `claims/abramson-2023.yaml` with 16 claims, and the quote checker reports 0 problems. The dataset and the results files in the code repository were not opened.

**Text read**
- I read the version of record (PMC10712950), with its Methods and all legends. The equations and the published author response came from eLife's own XML.
- eLife's only supplementary file is a checklist. The "supplementary Methods" the Results mention are, as far as I can tell, the "Additional metrics" part of the Methods.
- The linked code was read at `derdikman/Abramson_code`, commit 943dead.

**Counts**
- **Quotes:** 16 of 16 claims.
- **Statistics:** 7 claims, with 8 entries.
- **Expected values:** 4 claims.
- **Criteria:** 16 of 16 claims.

I recomputed χ² = 75.1 from the paper's own four counts, and it matches.

**Details left open, with the readings named in the criteria**
- **Cell selection:**
  - average peak rate, taken per run or from the tuning curve;
  - what counts as a peak during the treadmill run (three readings);
  - whether two filters found only in the code apply.
- **FIT metric:** whether outlier runs are removed before fitting.
- **Shuffle:** whether sessions or cells are shuffled, and whether significance is one- or two-sided. The paper gives no level, so 0.05 is used.
- **Bin sizes:** the paper does not say which were tested or what "similar" means. I set 50, 200 and 500 ms.
- **Average firing rate:** not defined in the paper. The main measure is the mean over runs, with two variants.
- **ROC optimum:** the paper gives no uncertainty for a threshold of 0. I used ±0.01, the points the code marks.

**Contradictions in the paper, and how I resolved them**
- **CellType:** Equation 3 multiplies by velocity, but only division matches units, and the code divides. Division decides.
- **FIT and p-value labels:** the printed time and distance labels are swapped relative to the paper's own reasoning. The code's assignment decides.
- **FIT threshold:** the paper prints 0.5, while the code's rule amounts to 0.75. The paper's value decides.
- **Firing-rate test:** the printed p-values match a Kolmogorov-Smirnov test on 10 histogram bar heights, as in the code. That test decides, and a test on the cells' own rates must be shown as a variant.
- **Code against text:** the code uses 0.2 s bins (the text says 100 ms), gives silent runs an onset of 0.1 s, and reads the wrong columns for maximum rate. The text's procedure is the main one, with the code as written shown as a variant.

**Missing from the text**
- There was no PDF or figure image, so numbers printed only in figures are not in the file. These are the FIT and p-value counts, the per-animal counts and the shuffle index values. The affected claims are judged on direction and significance.
- The example cells in Figure 2 are not identified by session or number.
