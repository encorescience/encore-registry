I wrote `claims/moerel-2022.yaml`. It passes the checker with 16 claims, 16 quotes and 0 problems. I did not commit it.

## Text and code read
- **Paper:** the PubMed Central text (PMC9050682), covering the main text, Methods and all figure legends. It cites no supplement. No PDF or figure image was supplied, so no claim relies on reading a curve.
- **Code:** the four MATLAB scripts in the paper's OSF project (5B8K6), pinned by SHA-256. I also read two functions they call, to get their defaults: the CoSMoMVPA classifier and the Bayes factor wrapper. The paper doesn't say which copy of the wrapper it used.
- **Not opened:** the OSF per-participant result files (listed only) and the dataset itself.

## Claims
- **Coverage:** 4 on behaviour, 5 on Figure 2, 3 on Figure 3 and 4 on Figure 4.
- **Fields:** all 16 have quotes and criteria, and 9 have expected values with 10% tolerances.
- **Statistics:** none have a `statistics` field. The paper reports Bayes factors only as thresholds, and the schema needs a p-value or a confidence interval.

## Settled by the code
- LDA regularisation is the toolbox default, 0.01.
- The Bayes factor intervals, and which of the two factors is returned.
- No baseline correction or artefact rejection appears in the text or the code, so none is applied.

## Details the paper leaves open

| Detail | Readings named |
|---|---|
| Where the onset search starts | from 0 ms, or from -100 ms |
| A press within 2000 ms of both a target and a foil | counts for both, or only for the later event |
| Denominator for non-target false alarms | the 104 analysed stimuli per sequence (fits the printed ranges), or all non-targets including padding |
| "Maintained" and "decreases" after 200 ms | number of time points with BF > 10, or change in mean accuracy |
| Evidence for a larger attention effect with varied ISI | BF > 10, or BF > 3 |

These rules are the registry's, not the paper's:
- "A few" time points means at least two and fewer than half.
- The rules for a partial result.

## Missing from the paper
- There is no code for behaviour, onset times or figures.
- There are no numeric Bayes factors, and no counts of the "few" or "most" time points.

One remark was left out because the paper gives no measure for it: that more sustained decoding of the uncued orientation likely explains the few points favouring constant ISI.
