I wrote `claims/manea-2024.yaml` with 33 claims. The quote and schema checker reports 0 problems.

**Text read**
- I read the version of record in full (PMC10925022, flattened XML), including the Methods and figure legends.
- **Not supplied:** Supplementary Information, the Source Data file, the peer review file and a PDF. I saw no figures.
- I went ahead because the main text and Methods carry every main result. Only `window-size-robust` rests on a supplementary figure.
- The paper links no analysis code. I read FOOOF v1.0.0 (commit e27e142), the toolbox it names, and it settles none of the open choices.
- From Dryad I read only the title and description.

**Counts**
- All 33 claims have a quote and a criterion.
- 19 have statistics and 8 have expected values.
- 2 need outside data (`with_inputs`): `lfp-faster-than-spiking` and `hierarchy-differs-from-earlier-work`.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| Area medians | all windows pooled; median of session medians |
| Regression of timescale on session time | medians over sessions; all session values pooled |
| Decrease in every session | in every area; in the median over areas |
| Decline in lever presses (no test given) | regression slope; last segment below first |
| Timescale and speed per 10 min segment | mean; median |
| Correlation tests against 0 | one-sided; two-sided |
| Standardized coefficients in the subsampling | within each subsample; over all observations |
| Bayesian model observations | every window; one median per session |
| Meaning of Bayesian b | average step between areas; whole change |
| Time points for hierarchy stability | 1190 windows; ten segments |
| Reference order around presses | task-free; session-wide |
| "Less than 40 cm" displacement | distance from start; start to end; path length |
| Average task-free length | mean of session means; all periods |
| Sessions without a press type | counted as zero; left out |
| Persistence of grouping after final presses | first window; all five windows |
| LFP against spiking ratio | per area; overall medians |
| Window size control (no test given) | same order; Spearman of at least 0.98 |

The Bayesian priors, likelihood, software and grouping are also not given. The criterion uses a Gaussian model with software defaults and no grouping. Most "partially reproduced" thresholds are my own, and the file says so.

**Missing information that claims needed**
- **Sessions per area:** this is the n of most tests, and it appears only in Supplementary Fig. 2.
- **Earlier spiking timescales:** the numbers behind Fig. 1A and 6A are not in the text.
- **Fig. 4 p-value tables:** without them I can't tell whether the paper's own test left isolated significant pairs after the first press. This affects `fig4b-undifferentiated-after-first`.
- **Window size control:** its result is in Supplementary Fig. 6, and the text doesn't name the 20 sessions used.

**Inconsistencies in the paper, recorded in the file**
- Sessions per monkey are 101 and 96 in the Results but 102 and 95 in the Methods.
- Timescales after the final press are said to "continue to increase", yet the regression slopes are significantly below 0. The claim uses the tested statement.
- ACC and DLPFC swap places between the session-wide and task-free orders.
