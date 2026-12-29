I wrote `claims/heller-2024.yaml`. The quote checker passes with 0 problems, and nothing was committed.

**Text read**
- I read the eLife version of record from PubMed Central (PMC11341091): main text, Methods, and the legends of all figures and figure supplements, which are the whole supplement. No PDF was supplied.
- I viewed the images of Figures 1 to 5 and six supplements on eLife's public server, for counts, directions and significance marks only.
- I read the paper's code at commit `1e9dea8` and the authors' dDR package, which the paper doesn't pin to a version.
- I read the dataset's title and description only, and opened no data.

**Claims**

| | Number |
|---|---|
| Claims | 31 |
| With a quote | 30 |
| Marked `inferred` (read from the marks in Figure 5D) | 1 |
| With statistics | 11 (18 p-values) |
| With expected values | 4 |
| With a criterion | 31 |

**Details the paper leaves open, with the readings named**
- **Scaling before decoding:** the Methods say z-scored but not over which trials, and the code does not z-score. The readings are z-scored over both states together, or not scaled.
- **Trial minimum for single neurons:** none, or 5 trials per stimulus and state.
- **Decoding gain (A1, and dPEG target vs. catch), with no test given:** mean above its standard error, or a signed-rank test.
- **"Higher overall" without pupil correction:** larger in every category, or in their mean.
- **Pupil window, active against passive:** first 0.2 s, or first 4 s.
- **Behavioral d-prime at response rates of 0 or 1:** use deposited values first. Otherwise drop those sessions, or shift the rates by half a trial.
- **Choice against chance, with no test given:** above 0.5 by more than the standard error in every window, or a signed-rank test.
- **Discrimination axis in Figure 5B:** optimal linear axis, or difference of the means.
- **Covariability and the mean gain in A1:** means within one standard error, or a signed-rank test.
- **Gain alone reproducing choice information:** no difference in choice probability, or a model comparison as in Figure 5.

**Where the text and code disagree**

The Methods give the main result and the code's choice is a variant, except where noted.
- **Trials decoded:** the Results say correct trials only, but the code also includes misses. The main result includes misses.
- **Figure 5-S1, dPEG p-value:** p = 6.9e-5 is impossible with 12 session means (the exact minimum is 0.00049). It fits the code, which tests single stimuli.
- **Likely slips in the code, from reading it and not running it:**
  - Catch responses are left out of the pupil correction.
  - A missing comma affects the selection of active trials for pupil size.
  - The first factor is rescaled before the simulations.
  - The active state's axis is used for both states in Figure 5B.

**Missing from the paper**
- The claim that gain alone explains choice information has no figure, number or test, and the repository lacks the function that loads those simulations.
- The correlations in Figure 4 and the values in Figure 5 are only plotted, so they have no expected values.
- The reaction-time histograms (Figure 1-S1) have no claim of their own, because the text cites them only in support of Figure 1B.
